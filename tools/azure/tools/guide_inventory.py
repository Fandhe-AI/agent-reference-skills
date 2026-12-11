#!/usr/bin/env python3 -I
"""Azure 手書きガイドのページ棚卸し（brief-guides.md の task 1、2026-12-02）。

入力（$Z/data）: services.tsv / assign.tsv（part A）、toc/（toc.json 314 件）。
処理:
  1. 担当が OUT 以外・tier 1 / 3 のサービスの toc.json を歩き、href を en-us の絶対パスに解決する
     （`./` `../` 相対・`/azure/...` ルート相対・learn の絶対 URL。`?toc=` `?bc=` `?context=` `?pivots=` 等のクエリは落とし、
     `?view=` だけ残す。learn 以外のホストは数えて捨てる）。
  2. 各ページの担当は「ページ」単位で決める: 全 376 サービスの docs_path と toc のディレクトリを鍵にした最長前方一致。
     一致したサービスの担当が OUT なら除外、tier 2 / 不明なら除外（TOC の持ち主の tier を信用しない。例: storage/blobs の TOC は
     tier 2 の /azure/well-architected/... を指す）。一致なし（/powershell, /dotnet, /rest, /javascript/api 等）も除外。
  3. 機械生成の担当範囲（ARM テンプレートリファレンス /azure/templates、REST /rest/api、RBAC の built-in-roles / permissions /
     resource-provider-operations、az リファレンス /cli/azure/<az グループ>）と Go のページを除外する。
  4. 同じ URL は 1 回だけ（最初に現れた TOC の位置を toc_path に使う）。重複 0 を検査する。
  5. カテゴリ案: 1 スキル 1 サービスなら TOC の最上位節、複数サービスならサービスごと（ページ数の少ないものは統合）、
     1 スキル 22 カテゴリ以下。生成側の予約名（rest / cli / rbac / types / operations）は使わない。
出力: data/guides/<skill>.tsv（url, toc_title, toc_path, service, service_docs_path, toc_url, category, target_path, tier_svc）、
      data/guides/_excluded.tsv（除外理由付き）、data/guides/_summary.tsv、標準出力に件数。
Usage: python3 -I guide_inventory.py <Z_data_dir> <out_dir>
"""
import collections
import csv
import json
import os
import re
import sys
import urllib.parse

GENERATED_PREFIX = ("/azure/templates", "/rest/api", "/rest/", "/javascript/api", "/python/api", "/powershell/module",
                    "/dotnet/api", "/java/api")
RBAC_GEN = re.compile(r"^/azure/role-based-access-control/(built-in-roles(/.*)?|permissions/.*|resource-provider-operations)$")
RESERVED = {"rest", "cli", "rbac", "types", "operations", "rest-schemas", "iam", "docs-index"}  # layout.md §1・§9 の予約名
MAX_CAT = 22
VIEW_OVERRIDE = {"/azure/data-explorer": "azure-data-explorer", "/kusto": "azure-data-explorer"}
# 2026-12-02 ユーザー決定（decisions.md「ガイド棚卸し・機械生成の結果を受けて」）:
#   - サービス行の無い docset の担当: /kusto（KQL リファレンス）→ azure-monitor-insights、/stream-analytics-query → azure-analytics。
#     KQL の版は最も完全な azure-data-explorer を固定する（既定の moniker は Fabric 版）
#   - /azure/developer（索引スキルの担当だった 33 ページ）→ 言語の azure-sdk-*、それ以外は azure-developer-tools。
#     Java / Go の SDK ページは SDK 対象外の言語のため除外
#   - 自動生成に近い一覧ページ（security-controls-policy・release notes・version history）は転記しない
EXTRA_OWNER = {"/kusto": "azure-monitor-insights", "/stream-analytics-query": "azure-analytics"}
DEV_LANG = {"/azure/developer/javascript": "azure-sdk-js", "/azure/developer/python": "azure-sdk-python",
            "/azure/developer/rust": "azure-sdk-rust"}
LIST_PAGE = re.compile(r"(security-controls-policy|release-notes|version-history)")
# コーディネーター決定（guides-units-v7 の未決点、decisions.md）: 自動生成に近い一覧ページの除外を広げる。
# /policy-reference（組み込みポリシー定義の一覧、33 ページ）、guest-configuration-baseline*、azure-sdk-library-package-index
LIST_PAGE_V8 = re.compile(r"(/policy-reference$|/guest-configuration-baseline[^/]*$|/azure-sdk-library-package-index$)")
# 担当の決め直し（同じ決定）: Agent Grid はページ自身が "a network security capability" と書き、TOC も Foundry の外
# （/azure/agent-grid/）、ms.service は汎用の azure。assign.tsv の azure-foundry-agents ではなく azure-networking にする
OWNER_OVERRIDE = {"/azure/agent-grid": "azure-networking"}


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def fname(url):
    s = url.split("://", 1)[1]
    s = re.sub(r"[^A-Za-z0-9._-]+", "__", s)
    return s[:200]


def norm_dir(p):
    p = p.split("?")[0].split("#")[0].rstrip("/")
    return p.lower()


def slug(s, limit=48):
    # 長い名前は語の境界で切る（語の途中で切った `...-overvi` のようなファイル名を作らない）
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.lower()).strip("-")
    if len(s) > limit:
        cut = s[:limit + 1].rsplit("-", 1)[0]
        s = cut if len(cut) >= limit // 2 else s[:limit]
    return s.strip("-") or "x"


def resolve(toc_url, href):
    """href を (path_without_en-us, view) に。learn 以外は None。"""
    u = urllib.parse.urljoin(toc_url, href)
    pu = urllib.parse.urlparse(u)
    if pu.netloc not in ("learn.microsoft.com", "docs.microsoft.com"):
        return None
    path = pu.path
    if path.startswith("/en-us/"):
        path = path[len("/en-us"):]
    elif re.match(r"^/[a-z]{2}-[a-z]{2,4}/", path):
        return None  # 他ロケールは使わない
    q = urllib.parse.parse_qs(pu.query)
    view = (q.get("view") or [""])[0]
    # 版付き docset で既定の moniker が別製品のもの: href に ?view= が無くても対象製品の版を明示する（decisions.md「版が混ざる
    # ページは ?view= を必ず指定」）。Data Explorer の Kusto ページは既定が microsoft-fabric（Fabric 版）を返すため
    if not view:
        for pre, v in VIEW_OVERRIDE.items():
            if path.startswith("/en-us" + pre + "/") or path.startswith(pre + "/"):
                view = v
    path = re.sub(r"/index$", "/", path)
    if path.endswith(".md"):
        path = path[:-3]
    return path, view


def az_groups(d):
    g = set()
    p = os.path.join(d, "az_commands.tsv")
    if os.path.exists(p):
        for r in rows(p):
            c = (r.get("command") or "").strip()
            if c.startswith("az "):
                parts = c[3:].split()
                for k in range(1, len(parts) + 1):
                    g.add("/cli/azure/" + "/".join(parts[:k]))
    return g


def main():
    D, OUT = sys.argv[1:3]
    os.makedirs(OUT, exist_ok=True)
    sv = {r["service"]: r for r in rows(os.path.join(D, "services.tsv"))}
    asg = {r["service"]: r for r in rows(os.path.join(D, "assign.tsv"))}
    azg = az_groups(D)
    # 前方一致の鍵: docs_path と toc のディレクトリ
    keys = collections.defaultdict(set)
    for name, s in sv.items():
        a = asg.get(name)
        if not a:
            continue
        cands = {norm_dir(s["docs_path"])}
        if s.get("toc_url"):
            tp = urllib.parse.urlparse(s["toc_url"]).path
            tp = tp[len("/en-us"):] if tp.startswith("/en-us/") else tp
            cands.add(norm_dir(os.path.dirname(tp)))
        for k in cands:
            if k:
                keys[k].add(name)

    def owner(path, toc_service):
        p = norm_dir(path)
        best = None
        for k, names in keys.items():
            if p == k or p.startswith(k + "/"):
                if best is None or len(k) > len(best[0]):
                    best = (k, names)
        if not best:
            return None, None
        names = best[1]
        # 同じ鍵（共有 TOC のディレクトリ）を複数サービスが持つ: docs_path がその鍵そのものの行（例 /azure/virtual-machines）を
        # 優先し、次に TOC の持ち主、最後に名前順。Dedicated Host のような子ページ由来の行に docset 全体を寄せないため
        exact = sorted(n for n in names if norm_dir(sv[n]["docs_path"]) == best[0])
        if exact:
            return (toc_service if toc_service in exact else exact[0]), best[0]
        if toc_service in names:
            return toc_service, best[0]
        return sorted(names)[0], best[0]

    def tier_of(name):
        return ((sv[name].get("license_tier") or "?")[:1]) if name in sv else "?"

    # 1) TOC ごとに 1 回だけ歩き、URL → 出現位置の一覧を作る（同じ TOC を共有するサービスが複数あるため）
    toc_services = collections.OrderedDict()  # toc_url -> [service names]
    for name, a in asg.items():
        s = sv[name]
        if a["skill"] == "OUT" or tier_of(name) not in ("1", "3") or not s.get("toc_url"):
            continue
        if any(s["docs_path"].rstrip("/").endswith(g) for g in ("/azure/templates", "/rest/api/azure")):
            continue
        toc_services.setdefault(s["toc_url"], []).append(name)
    occ = collections.OrderedDict()  # url -> list of (toc_url, toc_title, path list, view)
    excluded = []
    stats = collections.Counter()
    for toc_url, names in toc_services.items():
        tf = os.path.join(D, "toc", fname(toc_url) + ".json")
        if not os.path.exists(tf):
            stats["toc_file_missing"] += 1
            excluded.append(("", ";".join(names), toc_url, "", "toc file missing (hub page without toc)"))
            continue
        d = json.load(open(tf, encoding="utf-8"))
        stats["tocs_walked"] += 1

        def walk(items, path):
            for it in items:
                ti = (it.get("toc_title") or "").strip()
                pp = path + [ti]
                h = it.get("href")
                if h:
                    stats["hrefs"] += 1
                    r = resolve(toc_url, h)
                    if r is None:
                        stats["non_learn"] += 1
                    else:
                        url = "https://learn.microsoft.com/en-us" + r[0] + (f"?view={r[1]}" if r[1] else "")
                        occ.setdefault(url, []).append((toc_url, ti, pp[:-1], r[0]))
                walk(it.get("children") or [], pp)
        walk(d.get("items", []), [])

    def toc_slug(toc_url):
        tp = urllib.parse.urlparse(toc_url).path
        parts = [x for x in tp.split("/") if x and x not in ("en-us", "toc.json")]
        if not parts:
            return "toc"
        # /cli/azure → cli-azure、/azure/durable-task/common → durable-task-common のように汎用語だけの名前を避ける
        if parts[-1] in ("azure", "common", "general", "fundamentals") and len(parts) >= 2:
            return slug(parts[-2] + "-" + parts[-1])
        return slug(parts[-1])

    # 2) ページごとに担当を決める（最長前方一致）。出現位置は「担当サービスの TOC」>「同じスキルの TOC」>「最初」
    pages = collections.OrderedDict()
    for url, os_ in occ.items():
        toc_url0, title0, path0, pth = os_[0]
        stats["urls"] += 1
        stats["dup_href"] += len(os_) - 1
        reason = None
        pl = pth.lower()
        if pl.startswith(GENERATED_PREFIX):
            reason = "generated reference (templates / rest / sdk api / powershell)"
        elif RBAC_GEN.match(pl.rstrip("/")):
            reason = "generated (RBAC built-in roles / permissions)"
        elif pl.rstrip("/") in azg or re.match(r"^/cli/azure/(azure-cli-reference-for-|service-page/|reference-docs-index)", pl):
            # az リファレンスそのものと、その索引ページ（グループ一覧）は機械生成の cli/ が担当
            reason = "generated (az reference)"
        elif re.search(r"(^|[/-])go($|[/-])", pl.rstrip("/").rsplit("/", 1)[-1]) and re.search(r"\bGo\b", title0):
            reason = "Go (SDK out of scope)"
        own = key = None
        sk_override = None
        if not reason and LIST_PAGE.search(pl):
            reason = "near-generated list page (security-controls-policy / release notes / version history)"
        if not reason and LIST_PAGE_V8.search(pl.rstrip("/")):
            reason = "near-generated list page (policy-reference / guest configuration baseline / SDK package index)"
        if not reason:
            for pre, skx in EXTRA_OWNER.items():
                if pl == pre or pl.startswith(pre + "/"):
                    own, key, sk_override = "EXTRA:" + pre, pre, skx
            if pl.startswith("/azure/developer/") and not sk_override:
                if re.match(r"^/azure/developer/(java|go)(/|$)", pl):
                    reason = "Java / Go SDK page (outside the azure-* SDK scope)"
                else:
                    for pre, skx in DEV_LANG.items():
                        if pl.startswith(pre + "/") or pl == pre:
                            sk_override = skx
        if not reason and sk_override and own:
            pass
        elif not reason:
            own, key = owner(pth, toc_services[toc_url0][0])
            if own is None:
                reason = "no owning service (outside inventory)"
            elif asg[own]["skill"] == "OUT":
                reason = f"owner OUT ({own}; {sv[own]['status']})"
            elif tier_of(own) not in ("1", "3"):
                reason = f"owner tier {tier_of(own)} ({own})"
            elif asg[own]["skill"] == "azure-services-index":
                if pl.startswith("/azure/developer/"):
                    sk_override = sk_override or "azure-developer-tools"
                else:
                    reason = f"index skill has no hand guides ({own})"
        if reason:
            excluded.append((url, ";".join(toc_services[toc_url0]), " > ".join(path0 + [title0]), own or "", reason))
            stats["excluded:" + reason.split(" (")[0]] += 1
            continue
        sk = sk_override or asg[own]["skill"]
        for pre, skx in OWNER_OVERRIDE.items():
            if pl.rstrip("/") == pre or pl.startswith(pre + "/"):
                sk = skx
        best = None
        for o in os_:
            names = toc_services[o[0]]
            rank = 0 if own in names else (1 if any(asg[n]["skill"] == sk for n in names) else 2)
            if best is None or rank < best[0]:
                best = (rank, o)
        rank, (toc_url, title, path, _) = best
        grp = toc_slug(toc_url) if rank < 2 else (toc_slug("https://x" + key + "/toc.json") if key else "related")
        if rank == 2:
            stats["only_in_foreign_toc"] += 1
        if own.startswith("EXTRA:") or (sk_override and sk != asg[own]["skill"]):
            # 決定で担当を付けたページ: カテゴリは担当側の docset 名（kusto / stream-analytics-query / developer 配下の名前）
            grp = slug(pth.strip("/").split("/")[0 if own.startswith("EXTRA:") else 2])
        pages[url] = {"url": url, "toc_title": title, "toc_path": " > ".join(path), "service": own,
                      "toc_url": toc_url, "group": grp, "skill": sk, "tier_svc": "1" if own.startswith("EXTRA:") else tier_of(own), "toc_refs": len(os_),
                      "path": pth, "toc_rank": rank}

    # 3) カテゴリ案
    by_skill = collections.defaultdict(list)
    for p in pages.values():
        by_skill[p["skill"]].append(p)
    summary = []
    MIN_SEC = 15
    for sk, ps in sorted(by_skill.items()):
        svcs = collections.Counter(p["service"] for p in ps)
        # 1 スキル MAX_CAT 以下。最初は TOC（docset）ごとに 1 カテゴリ。TOC が 1 つのスキルは根を必ず割る。
        # 予算が残る間、80 ページ以上で最上位節が 2 つ以上あるカテゴリを最上位節ごとに割る。MIN_SEC 未満の節と予算に入らない
        # 節は <group>-other にまとめる。TOC 数が予算を超えるスキルは小さい TOC を other-services にまとめる。
        def sec(p, depth):
            parts = p["toc_path"].split(" > ") if p["toc_path"] else []
            return slug(parts[depth]) if len(parts) > depth else "overview"
        groups = collections.OrderedDict()
        for p in ps:
            groups.setdefault(p["group"], []).append(p)
        single = len(groups) == 1
        if single:
            groups = collections.OrderedDict([("", groups[next(iter(groups))])])
        small = [c for c in groups if len(groups[c]) < 5]
        if len(groups) > MAX_CAT or (small and len(groups) > 1):
            order = sorted(groups, key=lambda c: -len(groups[c]))
            keep = [c for c in order if len(groups[c]) >= 5][:MAX_CAT - 1]
            merged = collections.OrderedDict((c, groups[c]) for c in keep)
            rest = [p for c in order if c not in keep for p in groups[c]]
            if rest:
                merged["other-services"] = rest
            groups = merged
        depth = {c: 0 for c in groups}
        split_done = {"other-services"}

        def minsec(c):
            return 3 if c == "" else MIN_SEC

        def big_secs(c):
            return [x for x, n in collections.Counter(sec(p, depth[c]) for p in groups[c]).items() if n >= minsec(c)]
        while True:
            # 全ページが同じ節の下にある（TOC の根が 1 節だけ等）カテゴリは、節が分かれる深さまで下げる
            for c in groups:
                while c not in split_done and depth[c] < 4 and len(big_secs(c)) < 2 \
                        and any(len(p["toc_path"].split(" > ")) > depth[c] + 1 for p in groups[c]):
                    depth[c] += 1
            # 80 ページ以上のカテゴリ（と 1 TOC スキルの根）を、その深さの TOC 節で割る。割った後も大きければ次の深さで割る
            cands = [c for c in groups if c not in split_done and (len(groups[c]) >= 80 or c == "") and len(big_secs(c)) >= 2]
            if not cands:
                break
            c = max(cands, key=lambda k: len(groups[k]))
            budget = MAX_CAT - (len(groups) - 1)
            if budget < 2:
                break
            dep = depth[c]
            secs = collections.Counter(sec(p, dep) for p in groups[c])
            order = [x for x, n in secs.most_common() if n >= minsec(c)]
            others = len(order) < len(secs)
            room = budget - (1 if others else 0)
            if len(order) > room:
                order, others = order[:max(budget - 1, 1)], True
            keep = set(order)
            new = collections.OrderedDict()
            for p in groups[c]:
                sname = sec(p, dep) if sec(p, dep) in keep else "other"
                if not c:
                    k = sname
                elif sname == c or sname.startswith(c + "-"):
                    k = sname
                elif c.endswith("-" + sname):
                    k = c
                else:
                    k = c + "-" + sname
                new.setdefault(k[:60].strip("-"), []).append(p)
            if len(new) < 2:
                split_done.add(c)
                continue
            del groups[c]
            for k, v in new.items():
                if k in groups:
                    groups[k].extend(v)
                else:
                    groups[k] = v
                    depth[k] = dep + 1
                if k.endswith("other"):
                    split_done.add(k)
            split_done.add(c)
        for c, v in groups.items():
            for p in v:
                p["category"] = (c or "overview")
        used = collections.defaultdict(set)
        for p in ps:
            c = p["category"]
            if c in RESERVED:
                c = c + "-guides"
            p["category"] = c
            leaf = p["path"].rstrip("/").rsplit("/", 1)[-1] or "index"
            if p["path"].endswith("/"):
                leaf = (p["path"].rstrip("/").rsplit("/", 1)[-1] or "index") + "-overview"
            base = slug(leaf, 80)
            name = base
            if name in used[c]:
                parent = p["path"].rstrip("/").rsplit("/", 2)[-2] if p["path"].count("/") >= 2 else "x"
                name = slug(parent + "-" + leaf, 80)
                n = 2
                while name in used[c]:
                    name = f"{slug(parent + '-' + leaf, 80)}-{n}"
                    n += 1
            used[c].add(name)
            p["target_path"] = f"skills/{sk}/references/{c}/{name}.md"
        with open(os.path.join(OUT, f"{sk}.tsv"), "w", encoding="utf-8") as f:
            cols = ["url", "toc_title", "toc_path", "service", "toc_url", "toc_rank", "category", "target_path", "tier_svc", "toc_refs"]
            f.write("\t".join(cols) + "\n")
            for p in ps:
                f.write("\t".join(str(p[c]).replace("\t", " ") for c in cols) + "\n")
        summary.append((sk, len(ps), len(svcs), len(set(p["category"] for p in ps))))
    with open(os.path.join(OUT, "_excluded.tsv"), "w", encoding="utf-8") as f:
        f.write("url\ttoc_service\ttoc_path\towner_service\treason\n")
        for e in excluded:
            f.write("\t".join(str(x).replace("\t", " ") for x in e) + "\n")
    with open(os.path.join(OUT, "_summary.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\tpages\tservices\tcategories\n")
        for r in summary:
            f.write("\t".join(map(str, r)) + "\n")
    tp = collections.Counter(p["target_path"] for p in pages.values())
    dup_t = [k for k, v in tp.items() if v > 1]
    print(f"pages={len(pages)} excluded={len(excluded)} dup_target={len(dup_t)} "
          f"max_categories={max((r[3] for r in summary), default=0)}")
    for k, v in sorted(stats.items()):
        print(f"  {k}={v}")
    for r in summary:
        print("  " + "\t".join(map(str, r)))
    return 1 if dup_t else 0


if __name__ == "__main__":
    sys.exit(main())
