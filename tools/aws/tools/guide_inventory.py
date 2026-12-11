#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイドのページ棚卸し（brief-guides.md task 1、2026-12-02）。

Azure の guide_inventory.py（TOC 方式）に倣い、AWS は各ガイドの llms.txt（$A/data/guides/llms/ に取得済み）を歩く。

入力:
  $A/guides.tsv（Phase 0 のガイド一覧）、$A/assign.tsv / services.tsv（モデル → スキル。product == model title の結合で
  ガイドの持ち主を機械的に決める。gen_index.py と同じ結合）、$A/data/guides/llms/*.txt、
  $A/data/guides/boto3/listing-1.44.15.tsv（boto3 は llms.txt が無い。GitHub の rst の一覧）、
  $A/data/guides/boto3/titles.tsv（任意。rst の 1 行目の見出し。guide_fetch.py の後に作る）。
処理:
  1. GUIDES の各行（結合で決まるもの + 計画が名指すもの + ユーザー判断が要る候補）について llms.txt の
     `[title](https://...md)` を見出しの階層（## / ###）付きで列挙する。ガイドの base の外のリンク・full.md は捨てる。
  2. ページの状態: include / option（ユーザー判断待ち。unit に入れない）/ exclude（決定済みの除外）。理由を付ける。
  3. カテゴリ: スキルごとに、主ガイドは ## 節、副ガイドはガイド 1 つで 1 カテゴリ（大きいものは ## 節）から始め、
     22 未満なら大きい節を ### 子に分け、22 を超えたら小さい隣接節を統合する。予約名（api, iam-actions）は使わない。
出力: $A/data/guides/<skill>.tsv、_guides.tsv（ガイド単位の集計と llms の件数照合）、_excluded.tsv、_summary.tsv。
Usage: python3 -I guide_inventory.py <A>
"""
import collections
import csv
import os
import re
import sys

W1 = ["aws-iam", "aws-cli", "aws-sdk-js", "aws-sdk-python", "aws-sdk-rust", "aws-cloudformation", "aws-cdk",
      "aws-lambda", "aws-s3", "aws-dynamodb"]
D = "https://docs.aws.amazon.com/"
# (llms の base, skill, 状態, 理由, 短い名前, 主ガイドか)
GUIDES = [
    ("IAM/latest/UserGuide/", "aws-iam", "include", "join: model iam (title match)", "iam", True),
    ("singlesignon/latest/userguide/", "aws-iam", "include", "plan: aws-iam covers Identity Center (sso-admin model)", "identity-center", False),
    ("singlesignon/latest/developerguide/", "aws-iam", "include", "plan: Identity Center SCIM (identitystore model)", "identity-center-scim", False),
    ("singlesignon/latest/app-setup/", "aws-iam", "option", "option: per-application setup catalog for third-party apps (334 pages)", "identity-center-apps", False),
    ("rolesanywhere/latest/userguide/", "aws-iam", "include", "join: model rolesanywhere (title match)", "roles-anywhere", False),
    ("signin/latest/userguide/", "aws-iam", "include", "plan: model signin assigned to aws-iam", "sign-in", False),
    ("organizations/latest/userguide/", "aws-iam", "subset", "plan: aws-iam covers Organizations SCP / RCP (model organizations is aws-governance-ops)", "organizations-policies", False),
    ("cli/latest/userguide/", "aws-cli", "include", "plan: aws-cli (AWS CLI v2 User Guide)", "cli", True),
    ("sdkref/latest/guide/", "aws-cli", "option", "option: SDKs and Tools Reference Guide needs one owner among aws-cli / aws-sdk-js / aws-sdk-python / aws-sdk-rust", "sdkref", False),
    ("sdk-for-javascript/v3/developer-guide/", "aws-sdk-js", "include", "plan: aws-sdk-js (SDK v3 Developer Guide)", "js", True),
    ("sdk-for-rust/latest/dg/", "aws-sdk-rust", "include", "plan: aws-sdk-rust (Rust Developer Guide)", "rust", True),
    ("AWSCloudFormation/latest/UserGuide/", "aws-cloudformation", "include", "join: model cloudformation (title match)", "cfn", True),
    ("AWSCloudFormation/latest/TemplateReference/", "aws-cloudformation", "templateref", "decision 3-3: resource-type pages are not transcribed; non-resource pages counted as an option", "template-reference", False),
    ("cloudcontrolapi/latest/userguide/", "aws-cloudformation", "include", "plan: model cloudcontrol assigned to aws-cloudformation", "cloud-control", False),
    ("cloudformation-cli/latest/hooks-userguide/", "aws-cloudformation", "include", "CloudFormation Hooks User Guide (CloudFormation feature)", "hooks", False),
    ("cloudformation-cli/latest/userguide/", "aws-cloudformation", "include", "CloudFormation CLI User Guide (extension development)", "extensions", False),
    ("cfn-guard/latest/ug/", "aws-cloudformation", "option", "option: CloudFormation Guard (separate open-source policy tool, not named in the plan)", "guard", False),
    ("cdk/v2/guide/", "aws-cdk", "include", "plan: aws-cdk (CDK v2 Developer Guide)", "cdk", True),
    ("cdk/blocks/devguide/", "aws-cdk", "option", "option: AWS CDK Blocks (new product, not named in the plan)", "cdk-blocks", False),
    ("lambda/latest/dg/", "aws-lambda", "include", "join: model lambda (title match)", "lambda", True),
    ("AmazonCloudFront/latest/DeveloperGuide/", "aws-lambda", "subset", "plan: Lambda@Edge is aws-lambda (CloudFront DG pages only; model cloudfront is aws-networking)", "lambda-edge", False),
    ("AmazonS3/latest/userguide/", "aws-s3", "include", "join: model s3 (title match)", "s3", True),
    ("AmazonS3/latest/developerguide/", "aws-s3", "include", "join: model s3 (title match)", "s3-developer", False),
    ("amazon-s3-encryption-client/latest/developerguide/", "aws-s3", "option", "option: Amazon S3 Encryption Client (client-side library, not named in the plan)", "encryption-client", False),
    ("amazondynamodb/latest/developerguide/", "aws-dynamodb", "include", "join: model dynamodb (title match)", "dynamodb", True),
]
# 決定済みで取得しないガイド（棚卸しの表に理由だけ残す）
EXCLUDED_GUIDES = [
    ("cli/v1/userguide/", "aws-cli", "superseded major version: AWS CLI v1 (plan and Phase 0 pin AWS CLI v2 2.42.7)"),
    ("sdk-for-javascript/v2/developer-guide/", "aws-sdk-js", "superseded major version: JS SDK v2 (plan pins SDK v3)"),
    ("sdk-for-python/v4/guide/", "aws-sdk-python", "decision 3-2: SDK for Python v4 Developer Preview is out of scope"),
    ("cdk/v1/guide/", "aws-cdk", "superseded major version: CDK v1 (plan pins aws-cdk v2.278.0)"),
    ("AmazonS3/latest/s3-outposts/", "aws-s3", "plan: Outposts is out of scope"),
]
# Organizations UG のうち aws-iam が持つ節（### の見出し）
ORG_SECTIONS = {"Authorization policies", "Service control policies", "Resource control policies",
                "Understanding policy inheritance"}
EDGE_URL = re.compile(r"/(lambda-at-the-edge|lambda-edge[-\w]*|lambda-cloudfront-trigger-events|lambda-how-to-choose-event|"
                      r"lambda-event-structure|lambda-generating-http-responses|lambda-examples|lambda-at-edge-function-restrictions|"
                      r"edge-functions-choosing)\.md$")
HIST = re.compile(r"^(Document history|Release history|Release notes|What's new|AWS Glossary|Glossary)\b", re.I)
HIST_URL = re.compile(r"/(doc-history|DocHistory|DocumentHistory|document-history|WhatsNew|glossary|lambda-releases|"
                      r"[A-Za-z]*DocumentHistory|[A-Za-z]*-release-notes)\.md$")
CODE_EX = re.compile(r"^(Code examples|Code examples using SDK|.*code examples)$", re.I)
LANG_OUT = re.compile(r"(\bJava\b(?!Script)|\.NET\b|\bC#|\bRuby\b|\bPowerShell\b|\bPHP\b|\bPerl\b|\bKotlin\b|\bC\+\+|\bSwift\b|"
                      r"\b(with|in|for|using) Go\b|\bGo (code|SDK|handler|runtime)s?\b|\(Go\))")
RESERVED = {"api", "iam-actions", "references", "samples", "scripts"}
MAX_CAT = 22
LINK = re.compile(r"\[([^\]]*)\]\((https://docs\.aws\.amazon\.com/[^)\s]+?\.md)\)")


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def slug(s, limit=40):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.lower()).strip("-")
    if len(s) > limit:
        cut = s[:limit + 1].rsplit("-", 1)[0]
        s = cut if len(cut) >= limit // 2 else s[:limit]
    return s.strip("-") or "x"


def llms_file(A, base):
    return os.path.join(A, "data", "guides", "llms", (D + base + "llms.txt").split("://", 1)[1].replace("/", "__"))


def parse_llms(path, base):
    """[(title, url, desc, h2, h3, heading_line)]。h2 / h3 はそのページが属する見出しの文字列（リンク付き見出しはその title）。"""
    out, seen = [], set()
    h2 = h3 = ""
    h3n = 0
    for ln in open(path, encoding="utf-8"):
        ln = ln.rstrip("\n")
        m = re.match(r"^(#{2,6})\s+(.*)$", ln)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            lm = LINK.search(txt)
            title = lm.group(1) if lm else txt.strip()
            if lvl == 2:
                h2, h3 = title, ""
            elif lvl == 3:
                h3 = title
                h3n += 1
            if lvl == 2:
                h3n += 1
            if lm:
                u = lm.group(2)
                if u.startswith(D + base) and not u.endswith("/full.md") and u not in seen:
                    seen.add(u)
                    out.append((title, u, "", h2, (h3 if lvl >= 3 else ""), True, h3n))
            continue
        for lm in LINK.finditer(ln):
            u = lm.group(2)
            if not u.startswith(D + base) or u.endswith("/full.md") or u in seen:
                continue
            seen.add(u)
            desc = ln[lm.end():].lstrip(":").strip() if ln.lstrip().startswith("- [") else ""
            out.append((lm.group(1), u, desc, h2, h3, False, h3n))
    return out


def page_status(gstat, greason, base, title, url, h2, h3):
    if HIST.match(title) or HIST_URL.search(url):
        return "exclude", "document history / release notes / glossary list page"
    if h2 == "Full content":
        return "exclude", "full.md link section"
    if gstat == "templateref":
        if re.search(r"/(aws|AWS|Alexa)-[a-z]", url) or re.search(r"/aws-(resource|properties)-", url) or "/AWS_" in url:
            return "exclude", "decision 3-3: resource-type page (generated from the resource specification)"
        return "option", "option: TemplateReference non-resource page (intrinsic functions, pseudo parameters, helper scripts, ...)"
    if gstat == "subset":
        if base.startswith("organizations/"):
            if h3 in ORG_SECTIONS or title in ORG_SECTIONS:
                return "include", greason
            return "exclude", "outside the aws-iam subset (model organizations is aws-governance-ops)"
        if base.startswith("AmazonCloudFront/"):
            if EDGE_URL.search(url):
                return "include", greason
            return "exclude", "outside the Lambda@Edge subset (model cloudfront is aws-networking)"
    if CODE_EX.match(h2) or CODE_EX.match(h3) or "/service_code_examples" in url or re.search(r"_code_examples\.md$", url):
        return "option", "option: SDK code-example pages (copies of the AWS SDK Code Examples library)"
    if LANG_OUT.search(title) or LANG_OUT.search(h3):
        return "option", "option: page specific to a language outside the plan's SDK languages (JS/TS, Python, Rust)"
    if gstat == "option":
        return "option", greason
    return "include", greason


def toc_paths(A, guide_base):
    """toc-contents.json（ガイドの左ナビの実の階層）から href(.html) → 祖先の title の列。無ければ空。"""
    import json
    p = os.path.join(A, "data", "guides", "toc", (guide_base + "toc-contents.json").split("://", 1)[1].replace("/", "__"))
    out = {}
    if not os.path.exists(p):
        return out

    def walk(n, path):
        for c in n.get("contents") or []:
            pp = path + [c.get("title", "")]
            h = (c.get("href") or "").split("#")[0]
            if h and h not in out:
                out[h] = pp
            walk(c, pp)
    walk(json.load(open(p, encoding="utf-8")), [])
    return out


def assign_categories(groups):
    """groups: [(name, [pages], children)]。children は第 2 階層の部分木 [(name, [pages])]。22 以下のカテゴリに分ける。
    統合は隣接する同じガイドのグループどうしだけ（別ガイドの節を 1 カテゴリに混ぜない）。"""
    cats = [[n, p, ch, [n], (p[0]["guide"] if p else "")] for n, p, ch in groups if p]
    total = sum(len(c[1]) for c in cats)
    while len(cats) < MAX_CAT:
        i = max(range(len(cats)), key=lambda k: len(cats[k][1]))
        n, p, ch, lab, g = cats[i]
        kids = [c for c in ch if c[1]]
        if len(kids) < 2 or len(p) <= max(12, total // 10) or len(kids) > 80:
            break
        inkid = {id(x) for c in kids for x in c[1]}
        own = [x for x in p if id(x) not in inkid]
        new = []
        if own:
            new.append([n, own, [], [n], g])
        new += [[c[0], c[1], [], [c[0]], g] for c in kids]
        cats[i:i + 1] = new
    while len(cats) > MAX_CAT:
        best = None
        for i in range(len(cats)):
            for j in (i - 1, i + 1):
                if 0 <= j < len(cats) and cats[j][4] == cats[i][4]:
                    key = (len(cats[i][1]) + len(cats[j][1]), i)
                    if best is None or key < best[0]:
                        best = (key, i, j)
        if best is None:
            break
        _, i, j = best
        a, b = sorted((i, j))
        keep = cats[a] if len(cats[a][1]) >= len(cats[b][1]) else cats[b]
        cats[a] = [keep[0], cats[a][1] + cats[b][1], [], cats[a][3] + cats[b][3], cats[a][4]]
        del cats[b]
    return [(c[0], c[1], c[3]) for c in cats]


def main():
    A = sys.argv[1]
    G = os.path.join(A, "data", "guides")
    gl = {r["llms_url"]: r for r in tsv(os.path.join(A, "guides.tsv"))}
    per_skill = collections.defaultdict(list)
    guide_rows, excl = [], []
    for base, sk, gstat, why, short, primary in GUIDES:
        url = D + base + "llms.txt"
        pages = parse_llms(llms_file(A, base), base)
        listed = gl.get(url, {}).get("pages_listed", "")
        cnt = collections.Counter()
        for i, (title, u, desc, h2, h3, is_head, h3n) in enumerate(pages):
            st, rs = page_status(gstat, why, base, title, u, h2, h3)
            cnt[st] += 1
            rec = dict(skill=sk, status=st, reason=rs, guide=short, guide_base=D + base, url=u,
                       html_url=u[:-3] + ".html", title=title, desc=desc, h2=h2, h3=h3, h3id=h3n, order=i)
            if st == "exclude":
                excl.append(rec)
            per_skill[sk].append(rec)
        guide_rows.append(dict(guide_base=D + base, skill=sk, guide_status=gstat, reason=why, short=short,
                               pages_in_llms_now=len(pages), pages_listed_phase0=listed,
                               include=cnt["include"], option=cnt["option"], exclude=cnt["exclude"]))
    for base, sk, why in EXCLUDED_GUIDES:
        r = gl.get(D + base + "llms.txt", {})
        guide_rows.append(dict(guide_base=D + base, skill=sk, guide_status="excluded-guide", reason=why, short="",
                               pages_in_llms_now="", pages_listed_phase0=r.get("pages_listed", ""),
                               include=0, option=0, exclude=r.get("pages_listed", "")))
    # boto3（llms.txt が無い。GitHub の rst 一覧。公開 URL は docs.aws.amazon.com/boto3/latest/guide/<name>.html）
    titles = {}
    tp = os.path.join(G, "boto3", "titles.tsv")
    if os.path.exists(tp):
        titles = {r["name"]: r["title"] for r in tsv(tp)}
    W1SVC = ("s3", "dynamodb", "iam")
    bc = collections.Counter()
    for i, r in enumerate(tsv(os.path.join(G, "boto3", "listing-1.44.15.tsv")) if False else
                          [dict(zip(("name", "size", "sha"), l.rstrip("\n").split("\t")))
                           for l in open(os.path.join(G, "boto3", "listing-1.44.15.tsv"), encoding="utf-8")]):
        name = r["name"]
        if not name.endswith(".rst"):
            continue
        stem = name[:-4]
        svc = re.match(r"^(cw|ec2|iam|kms|s3|ses|sqs|secrets-manager|dynamodb)(-|$|\.)", stem)
        if stem == "index":
            st, rs = "exclude", "toctree index only"
        elif svc and svc.group(1) not in W1SVC:
            st, rs = "option", "option: boto3 example page for a service outside wave 1"
        elif stem == "cloud9":
            st, rs = "option", "option: AWS Cloud9 tool page (Cloud9 model is a legacy candidate)"
        else:
            st, rs = "include", "plan: aws-sdk-python (boto3 1.44.15 developer guide, rst source)"
        bc[st] += 1
        rec = dict(skill="aws-sdk-python", status=st, reason=rs, guide="boto3",
                   guide_base="https://docs.aws.amazon.com/boto3/latest/guide/",
                   url=f"https://raw.githubusercontent.com/boto/boto3/1.44.15/docs/source/guide/{name}",
                   html_url=f"https://docs.aws.amazon.com/boto3/latest/guide/{stem}.html",
                   title=titles.get(stem, stem), desc="", h2=("Examples" if svc or stem.endswith("examples") else "Developer guide"),
                   h3=(svc.group(1) if svc else ""), order=i)
        per_skill["aws-sdk-python"].append(rec)
        if st == "exclude":
            excl.append(rec)
    guide_rows.append(dict(guide_base="https://docs.aws.amazon.com/boto3/latest/guide/ (rst: boto/boto3 tag 1.44.15)",
                           skill="aws-sdk-python", guide_status="include", reason="plan: aws-sdk-python (boto3)", short="boto3",
                           pages_in_llms_now=sum(bc.values()), pages_listed_phase0="(no llms.txt)",
                           include=bc["include"], option=bc["option"], exclude=bc["exclude"]))
    # カテゴリ
    summ = []
    for sk in W1:
        recs = per_skill.get(sk, [])
        inc = [r for r in recs if r["status"] == "include"]
        groups = []
        order_guides = []
        for r in inc:
            if r["guide"] not in order_guides:
                order_guides.append(r["guide"])
        prim = [g for g in order_guides if any(x[4] == g and x[5] for x in GUIDES)] or order_guides[:1]
        for g in order_guides:
            rs = [r for r in inc if r["guide"] == g]
            tocp = toc_paths(A, rs[0]["guide_base"])
            for r in rs:
                fn = r["url"].rsplit("/", 1)[1][:-3] + ".html" if r["url"].endswith(".md") else ""
                r["toc"] = tocp.get(fn) or []
            if g in prim:
                # 第 1 階層ごとにグループ、子は第 2 階層の部分木（toc-contents.json の実の階層）
                by1 = collections.OrderedDict()
                for r in rs:
                    k1 = r["toc"][0] if r["toc"] else (r["h2"] or "Overview")
                    if len(r["toc"]) <= 1 and not r["toc"]:
                        k1 = r["h2"] or "Overview"
                    by1.setdefault(k1 if len(r["toc"]) > 1 else ("Overview" if len(r["toc"]) == 1 else k1), []).append(r)
                for k1, lst in by1.items():
                    by2 = collections.OrderedDict()
                    for r in lst:
                        if len(r["toc"]) > 2:
                            by2.setdefault(r["toc"][1], []).append(r)
                        elif len(r["toc"]) == 2:
                            by2.setdefault(r["toc"][1], []).append(r)
                    groups.append((k1, lst, list(by2.items())))
            else:
                by1 = collections.OrderedDict()
                for r in rs:
                    by1.setdefault(r["toc"][0] if r["toc"] else "", []).append(r)
                kids = [(k, v) for k, v in by1.items() if k]
                groups.append((g, rs, kids if len(rs) > 60 else []))
        cats = assign_categories(groups)
        used = set()
        for n, lst, labels in cats:
            base = slug(n.split(" / ")[-1] if " / " in n else n)
            g0 = lst[0]["guide"]
            prim0 = any(x[4] == g0 and x[5] for x in GUIDES)
            cands = [base]
            if not prim0 and not base.startswith(slug(g0)):
                cands = [slug(f"{g0} {base}")]
            par = (lst[0].get("toc") or [""])[0]
            cands += [slug(f"{g0} {base}"), slug(f"{par} {base}")]
            base = next((c for c in cands if c not in RESERVED and c not in used), cands[0])
            k = 2
            name = base
            while name in RESERVED or name in used:
                name = f"{base}-{k}"
                k += 1
            used.add(name)
            for r in lst:
                r["category"] = name
                r["category_label"] = "; ".join(x.split(" / ")[-1] for x in labels)
        fn_used = collections.Counter()
        for r in recs:
            if r["status"] != "include":
                r["category"] = r.get("category", "")
                r["target_path"] = ""
                continue
            stem = r["url"].rsplit("/", 1)[1]
            stem = re.sub(r"\.(md|rst)$", "", stem)
            # 長い名前は 100 字まで残す（60 字で切ると別ページが同名になり "-2" が付き、分割ページ <name>-<k>.md と紛れた。
            # パイロット 2026-12-02）。それでも衝突したら "-x<k>"（数字だけの接尾辞は分割ページ用に空けておく）
            f = slug(stem, 100)
            key = (r["category"], f)
            fn_used[key] += 1
            if fn_used[key] > 1:
                f = f"{f}-x{fn_used[key]}"
            r["target_path"] = f"skills/{sk}/references/{r['category']}/{f}.md"
        with open(os.path.join(G, f"{sk}.tsv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", lineterminator="\n")
            cols = ["seq", "skill", "status", "reason", "guide", "guide_base", "url", "html_url", "title", "desc", "h2", "h3",
                    "category", "category_label", "target_path"]
            w.writerow(cols)
            for i, r in enumerate(recs, 1):
                w.writerow([i] + [str(r.get(c, "")).replace("\t", " ") for c in cols[1:]])
        c = collections.Counter(r["status"] for r in recs)
        summ.append((sk, len(recs), c["include"], c["option"], c["exclude"], len({r["category"] for r in inc})))
        print(f"{sk}: pages {len(recs)} include {c['include']} option {c['option']} exclude {c['exclude']} categories {len({r['category'] for r in inc})}")
    with open(os.path.join(G, "_guides.tsv"), "w", encoding="utf-8", newline="") as fh:
        cols = list(guide_rows[0].keys())
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in guide_rows:
            w.writerow([r[c] for c in cols])
    with open(os.path.join(G, "_summary.tsv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["skill", "pages", "include", "option", "exclude", "categories"])
        for row in summ:
            w.writerow(row)
    with open(os.path.join(G, "_excluded.tsv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["skill", "guide", "url", "title", "reason"])
        for r in excl:
            w.writerow([r["skill"], r["guide"], r["url"], r["title"], r["reason"]])
    tot = collections.Counter()
    for s in summ:
        tot["pages"] += s[1]; tot["include"] += s[2]; tot["option"] += s[3]; tot["exclude"] += s[4]
    print("TOTAL", dict(tot))


if __name__ == "__main__":
    main()
