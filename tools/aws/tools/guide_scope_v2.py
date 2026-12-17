#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイドの v2 の行を作る（ユーザー決定 guides 1〜4、2026-12-02、decisions-guides.md）。

v1（data/guides/<skill>.tsv と pages/_index.tsv、out/guides-units-v1/）はそのまま残し、v2 の入力を
data/guides/v2/ に書く。guide_units.py が --rows で読む。

決定の反映:
  1. 20 行以下でコードの無いページ（節の入口・リンク一覧）はページにしない（toc-merged。カテゴリ README の索引が
     その役を担う）。残るコードの無いページは借用（donor: 同じカテゴリ → 同じスキルで TOC の第 1 階層が同じ →
     同じガイド）。donor が無いページは merge（unit 内の関連ページに統合）。
  2. CLI: wait は gen_cli_waiters.py の機械生成。それ以外の CLI 固有コマンド（assign.tsv で OUT のサービスを除く）は
     aws-cli の手書きの行にする（カテゴリ cli-high-level-commands / cli-service-customizations）。
  3. CDK: L2 クラスのあるモジュール（jsii 2.278.0）の README を入力ファイルにし、aws-cdk の行にする（カテゴリ
     construct-library）。L1 は Cfn* ↔ CloudFormation の型の対応を data/guides/cdk/cdk-l1-map-2.278.0.tsv に出し、
     エージェントが Notes の文に使う。
  4. 言語タブ: JavaScript / TypeScript / Node.js、Python、Rust、AWS CLI / シェル と、言語でないタブ（Console、JSON、
     YAML 等）を残し、.NET / C#、Java、Go、Kotlin、PHP、Ruby、Swift、C++、SAP ABAP、AWS Tools for PowerShell
     （タブ名 "PowerShell"）を外す。"Windows PowerShell" / "Windows Command Prompt" はシェルのタブとして残す。
     外す範囲を除いた行数・バイト数（scope）で見積もり、外した言語を flags に dropped-lang=... で出す。
     言語だけのページ（v1 の option: language-out）は v2 で exclude。
入力は信頼しないデータ（読むだけ）。
Usage: python3 -I guide_scope_v2.py <A> <jsii.gz>
"""
import collections
import csv
import gzip
import json
import os
import re
import subprocess
import sys

W1 = ["aws-iam", "aws-cli", "aws-sdk-js", "aws-sdk-python", "aws-sdk-rust", "aws-cloudformation", "aws-cdk",
      "aws-lambda", "aws-s3", "aws-dynamodb"]
RETRIEVED = "2026-12-02"
DROP_TAB = re.compile(r"^(\.NET|SDK for \.NET.*|C\\?#|Java|SDK for Java.*|Java .*|Go|SDK for Go.*|Kotlin|SDK for Kotlin.*|PHP|"
                      r"SDK for PHP.*|Ruby|SDK for Ruby.*|Swift|SDK for Swift.*|C\\?\+\\?\+|SDK for C\\?\+\\?\+.*|SAP ABAP|"
                      r"PowerShell|AWS Tools for PowerShell.*|Tools for PowerShell.*|Scala|Perl|"
                      # 2026-12-11（波 2 aws-cognito）: モバイル SDK のタブ（決定 4 の範囲外の言語）
                      r"Android|iOS.*|Objective-C|Unity|Xamarin.*)$", re.I)
DROP_FENCE = {"java", "javav2", "csharp", "cs", "c#", "go", "golang", "kotlin", "php", "ruby", "swift", "cpp", "c++",
              "sap-abap", "scala", "perl", "vb", "vbnet", "objectivec", "objective-c", "objc"}
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([A-Za-z0-9_+#.-]*)")
TOC_MAX_LINES = 20
COLS = ["skill", "status", "reason", "url", "html_url", "title", "desc", "guide", "guide_base", "category", "category_label",
        "toc1", "target_path", "input_path", "lines", "bytes", "scope_lines", "scope_bytes", "fences", "fences_kept",
        "fence_langs", "dropped_langs", "retrieved", "doc_history_date", "sections_index", "note"]


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def scope(text):
    """外す言語のタブ・fence を除いた (lines, bytes, kept_fences, dropped_label_set)。"""
    ls = text.split("\n")
    keep, dropped, fences_kept = [], set(), 0
    i, in_tab_drop, in_f, f_drop = 0, False, False, False
    while i < len(ls):
        ln = ls[i]
        m = FENCE.match(ln)
        if m and not in_f:
            in_f = True
            f_drop = in_tab_drop or m.group(2).lower() in DROP_FENCE
            if m.group(2).lower() in DROP_FENCE and not in_tab_drop:
                dropped.add(m.group(2).lower())
            if not f_drop:
                fences_kept += 1
                keep.append(ln)
            i += 1
            continue
        if m and in_f:
            in_f = False
            if not f_drop:
                keep.append(ln)
            i += 1
            continue
        if in_f:
            if not f_drop:
                keep.append(ln)
            i += 1
            continue
        if ln.strip() == "------":
            # 次の非空行が #### [ Label ] ならタブの開始、そうでなければタブ群の終わり
            j = i + 1
            while j < len(ls) and not ls[j].strip():
                j += 1
            t = re.match(r"^#{1,6} \[ (.*) \]$", ls[j]) if j < len(ls) else None
            if t:
                lab = t.group(1).strip()
                in_tab_drop = bool(DROP_TAB.match(lab))
                if in_tab_drop:
                    dropped.add(lab.replace("\\", ""))
                i = j + 1
                continue
            in_tab_drop = False
            i += 1
            continue
        if not in_tab_drop:
            keep.append(ln)
        i += 1
    t = "\n".join(keep)
    return t.count("\n"), len(t.encode("utf-8")), fences_kept, dropped


def guide_rows(A):
    G = os.path.join(A, "data", "guides")
    idx = {r["url"]: r for r in tsv(os.path.join(G, "pages", "_index.tsv"))}
    out = []
    for sk in W1:
        inv = tsv(os.path.join(G, f"{sk}.tsv"))
        for r in inv:
            if r["status"] == "option" and "language" in r["reason"]:
                st, rs = "exclude", "language decision 2026-12-02 (" + r["reason"] + ")"
            else:
                st, rs = r["status"], r["reason"]
            x = idx.get(r["url"])
            row = {c: "" for c in COLS}
            row.update(skill=sk, status=st, reason=rs, url=r["url"], html_url=r["html_url"], title=r["title"], desc=r["desc"],
                       guide=r["guide"], guide_base=r["guide_base"], category=r["category"],
                       category_label=r["category_label"], target_path=r["target_path"])
            if x and x["input_path"]:
                t = open(x["input_path"], encoding="utf-8").read()
                sl, sb, fk, dr = scope(t)
                row.update(input_path=x["input_path"], lines=x["lines"], bytes=x["bytes"], scope_lines=sl, scope_bytes=sb,
                           fences=x["fences"], fences_kept=fk if not x["input_path"].endswith(".rst.txt") else x["fences"],
                           fence_langs=x["fence_langs"], dropped_langs=",".join(sorted(dr)), retrieved=x["retrieved"],
                           doc_history_date=x["doc_history_date"], sections_index=x["sections_index"], note=x["note"])
                if st == "include" and int(x["fences"]) == 0 and int(x["lines"]) <= TOC_MAX_LINES:
                    # 20 行以下・コード無しの 463 件のうち、本文がリンク一覧（リンクだけの箇条書きが本文の過半）のものだけを
                    # ページにしない。短い本文のページ（手順・説明。例: gs-identities-mfa）は消さず、同じカテゴリの関連
                    # ページへ統合する（merge-short。決定の「drop/merge」の merge 側。2026-12-02 の確認で 463 件中 367 件が本文）
                    body = [ln for ln in t.split("\n")[1:] if ln.strip()]
                    links = [ln for ln in body if re.match(r"^\s*([-+*]|\d+\.)\s*\[.*\]\(.*\)\s*$", ln)]
                    prose = [ln for ln in body if ln not in links and not ln.startswith("#")]
                    if not prose or (links and len(links) >= len(prose)):
                        row.update(status="toc-merged", reason="decision 2026-12-02: short TOC page (link list, no code)")
                    else:
                        row.update(reason="short-prose: decision 2026-12-02, merge into a related page of the category")
            out.append(row)
    return out


def toc_top(A, rows):
    """TOC の第 1 階層（donor 探索の 2 段目）。"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from guide_inventory import toc_paths  # noqa: E402
    cache = {}
    for r in rows:
        b = r["guide_base"]
        if b not in cache:
            try:
                cache[b] = toc_paths(A, b)
            except Exception:  # noqa: BLE001
                cache[b] = {}
        fn = r["url"].rsplit("/", 1)[1]
        fn = re.sub(r"\.md$", ".html", fn)
        p = cache[b].get(fn) or []
        r["toc1"] = (p[0] if p else "")


def cli_rows(A):
    """CLI 固有コマンドの手書きの行（wait 以外、OUT を除く）。clean_twin.py で pages/aws-cli/<category>/ に置く。"""
    G = os.path.join(A, "data", "guides")
    C = os.path.join(G, "cli")
    rows = []
    for r in tsv(os.path.join(C, "cli-measure.tsv")):
        if r["kind"] == "wait" or r["model_skill"] == "OUT" or r["role"] == "missing":
            continue
        cat = "cli-high-level-commands" if r["kind"] in ("model-less-namespace", "namespace-index") else "cli-service-customizations"
        u = r["page"]
        rel = u.split("/cli/latest/reference/", 1)[1][:-3]
        name = rel.replace("/index", "").replace("/", "-")
        raw = os.path.join(C, "raw", u.split("://", 1)[1].replace("/", "__"))
        d = os.path.join(G, "pages", "aws-cli", cat)
        os.makedirs(d, exist_ok=True)
        dst = os.path.join(d, name + ".md")
        subprocess.run([sys.executable, "-I", os.path.join(A, "tools", "clean_twin.py"), raw, dst, "--base-url", u],
                       capture_output=True, text=True, check=True)
        t = open(dst, encoding="utf-8").read()
        # Global Options 節と共通オプションの説明は省く（gen_cli_waiters.py と同じ扱い）
        body = re.split(r"\n## Global Options\n", t)[0]
        nx = re.search(r"\n## Global Options\n.*?(\n## (?!Global).*)", t, re.S)
        if nx:
            body += nx.group(1)
        sl, sb = body.count("\n"), len(body.encode())
        desc = ""
        m = re.search(r"## Description\n\n(.+)", t)
        if m:
            desc = re.split(r"(?<=\.)\s", m.group(1).strip(), 1)[0]
        h1 = re.search(r"^# (.+)$", t, re.M)
        row = {c: "" for c in COLS}
        row.update(skill="aws-cli", status="include", reason=f"CLI-specific command ({r['kind']}, {r['role']})", url=u,
                   html_url=u[:-3] + ".html", title=f"aws {rel.replace('/index', '').replace('/', ' ')}", desc=desc,
                   guide="cli-reference", guide_base="https://docs.aws.amazon.com/cli/latest/reference/", category=cat,
                   category_label=("AWS CLI high-level and no-model commands" if cat.startswith("cli-high")
                                   else "AWS CLI service customization commands"),
                   target_path=f"skills/aws-cli/references/{cat}/{name}.md", input_path=dst, lines=t.count("\n"),
                   bytes=len(t.encode()), scope_lines=sl, scope_bytes=sb,
                   fences=len(re.findall(r"^```", t, re.M)) // 2, fences_kept=len(re.findall(r"^```", body, re.M)) // 2,
                   retrieved=RETRIEVED, note="cli-reference; h1=" + (h1.group(1) if h1 else ""))
        rows.append(row)
    return rows


def cdk_rows(A, jsii):
    G = os.path.join(A, "data", "guides")
    d = json.load(gzip.open(jsii, "rt", encoding="utf-8"))
    per = collections.defaultdict(lambda: collections.Counter())
    l1 = []
    for fqn, t in d.get("types", {}).items():
        parts = fqn.split(".")
        sub = parts[1] if len(parts) >= 3 and re.match(r"^[a-z]", parts[1]) else "(root)"
        name = parts[-1]
        if t.get("kind") == "class":
            if name.startswith("Cfn"):
                per[sub]["l1"] += 1
                cfn = ""
                for p in t.get("properties", []) or []:
                    if p.get("name") == "CFN_RESOURCE_TYPE_NAME":
                        cfn = (p.get("const") and (p.get("docs") or {}).get("summary", "")) or ""
                m = re.search(r"AWS::[A-Za-z0-9]+::[A-Za-z0-9]+", json.dumps(t.get("docs", {})))
                l1.append((sub, name, m.group(0) if m else ""))
            else:
                per[sub]["l2"] += 1
    with open(os.path.join(G, "cdk", "cdk-l1-map-2.278.0.tsv"), "w", encoding="utf-8") as f:
        f.write("module\tcfn_class\tcloudformation_type\n")
        for x in sorted(l1):
            f.write("\t".join(x) + "\n")
    out = []
    D = os.path.join(G, "pages", "aws-cdk", "construct-library")
    os.makedirs(D, exist_ok=True)
    subs = {k.split(".", 1)[1] if "." in k else k: v for k, v in d.get("submodules", {}).items()}
    for sub in sorted(per):
        if per[sub]["l2"] == 0:
            continue
        md = ((d.get("readme") if sub == "(root)" else (subs.get(sub) or {}).get("readme")) or {}).get("markdown", "")
        if not md.strip():
            continue
        fn = "aws-cdk-lib" if sub == "(root)" else sub.replace("_", "-")
        p = os.path.join(D, fn + ".md")
        open(p, "w", encoding="utf-8").write(md.rstrip("\n") + "\n")
        html = ("https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html" if sub == "(root)"
                else f"https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.{sub}-readme.html")
        secs = []
        in_f = False
        ls = md.split("\n")
        for i, ln in enumerate(ls, 1):
            if FENCE.match(ln):
                in_f = not in_f
                continue
            m = re.match(r"^(#{1,6})\s+(.*)$", ln)
            if m and not in_f:
                secs.append([m.group(2).strip(), len(m.group(1)), i, None])
        for k in range(len(secs)):
            secs[k][3] = (secs[k + 1][2] - 1) if k + 1 < len(secs) else len(ls)
        sp = ""
        if len(ls) > 400:
            sp = p[:-3] + ".sections.tsv"
            with open(sp, "w", encoding="utf-8") as f:
                f.write("heading\tlevel\tstart\tend\n")
                for h, lv, s, e in secs:
                    f.write(f"{h}\t{lv}\t{s}\t{e}\n")
        h1 = re.search(r"^# (.+)$", md, re.M)
        sl, sb, fk, dr = scope(md)
        row = {c: "" for c in COLS}
        row.update(skill="aws-cdk", status="include", reason=f"L2 module README (aws-cdk-lib 2.278.0 jsii; L2 classes {per[sub]['l2']}, L1 {per[sub]['l1']})",
                   url=html, html_url=html, title=h1.group(1) if h1 else fn, desc="", guide="cdk-api-v2",
                   guide_base="https://docs.aws.amazon.com/cdk/api/v2/", category="construct-library",
                   category_label="AWS Construct Library module READMEs (L2 / L3)",
                   target_path=f"skills/aws-cdk/references/construct-library/{fn}.md", input_path=p,
                   lines=md.count("\n"), bytes=len(md.encode()), scope_lines=sl, scope_bytes=sb,
                   fences=len(re.findall(r"^\s*```", md, re.M)) // 2, fences_kept=fk, dropped_langs=",".join(sorted(dr)),
                   retrieved=RETRIEVED, sections_index=sp, note=f"cdk-readme module={sub} l1={per[sub]['l1']}")
        out.append(row)
    return out


def main():
    A, jsii = sys.argv[1], sys.argv[2]
    V = os.path.join(A, "data", "guides", "v2")
    os.makedirs(V, exist_ok=True)
    rows = guide_rows(A)
    toc_top(A, rows)
    rows += cli_rows(A) + cdk_rows(A, jsii)
    with open(os.path.join(V, "_rows.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        for r in rows:
            w.writerow([str(r.get(c, "")).replace("\t", " ").replace("\n", " ") for c in COLS])
    c = collections.Counter((r["skill"], r["status"]) for r in rows)
    for k in sorted(c):
        print(k, c[k])


if __name__ == "__main__":
    main()
