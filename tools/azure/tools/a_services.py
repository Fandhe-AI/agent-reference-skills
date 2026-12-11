#!/usr/bin/env python3 -I
"""Azure サービス一覧（services.tsv）を組み立てる（Azure Phase 0 part A, item 4 の第 3 段）。

入力（すべて $Z/data にある計測結果）:
  candidates.tsv      a_candidates.py の出力（ハブ製品ディレクトリ + パンくず TOC の和集合）
  landing_fetch.tsv   着地ページ取得ログ（a_fetch.py, mode=md）。saved_path は base_dir からの相対
  landing_meta.tsv    a_landing_meta.py の出力（final_url / title / layout / ms.service / toc_url）
  toc_nodes.tsv       a_toc_nodes.py の出力
  public_repos.tsv    part B の MicrosoftDocs 公開リポジトリ一覧（name, license, archived, pushed_at）

サービスの単位（キー）は「リダイレクト後の着地パス」（/en-us と ?view= 等のクエリを除き小文字化）。
これにより openai / ai-foundry / ai-services → /azure/foundry、cdn → frontdoor のような重複が 1 行にまとまる。
パンくず由来だけの行で、着地先が別キーの配下の記事（layout が Hub / Landing 以外）なら親キーへ統合し、旧名として記録する。

status（判定規則。上から順に最初に当たったもの）:
  dead-link    着地 404（パンくずに残った古いリンク。退役の証拠ではない）
  retired      final_url が /previous-versions/ 配下 / learn 以外（azure.microsoft.com 等）へ転送 / /azure/ ルートへ転送
  preview      ハブのカードかページタイトルに "(Preview)" / "preview" を含む
  GA           上記の印が無い（「GA の明記がある」ではなく「preview・退役の印が無い」ことによる判定）
retiring（退役予定）は本スクリプトでは判定せず、item 6 で公式の退役文を引用して retirements.tsv に記録し、assign 側で反映する。

content_repo / license_tier: 着地ページの original_content_git_url のリポジトリ名。末尾 -pr を除いた名前が公開リポジトリ一覧に
あれば tier 1（その license）、無ければ tier 2（公開ミラー無し。part B の判定に従う）。

Usage: python3 -I a_services.py <candidates.tsv> <landing_fetch.tsv> <base_dir> <landing_meta.tsv> <toc_nodes.tsv>
                                 <public_repos.tsv> <out_services.tsv> <out_aliases.tsv> [toc_override.tsv]
toc_override.tsv: landing_url, toc_url, basis — 着地ページの「ディレクトリ + toc.json」が 404 だった docset の代替 TOC
b_doc_sources.tsv（11 番目、任意）: part B の doc_sources.tsv。source_repo → tier（1 / 2 / 3）を B の判定で上書きする
  （entra-docs は LICENSE と README が食い違うため B は tier 3。A の「公開ミラーがあれば tier 1」より B を優先する）
"""
import os
import re
import sys
from collections import OrderedDict, defaultdict


def landing_url(u):
    v = re.sub(r"^https://learn\.microsoft\.com", "", u)
    v = re.sub(r"^/en-us", "", v)
    if not v.startswith("/"):
        v = "/azure/" + v
    v = v.replace("/./", "/")
    if v.endswith("/index.yml"):
        v = v[:-9]
    elif v.endswith(".md"):
        v = v[:-3]
    return "https://learn.microsoft.com/en-us" + v


def key_of(url):
    if not url.startswith("https://learn.microsoft.com/"):
        return url
    p = re.sub(r"^https://learn\.microsoft\.com(/en-us)?", "", url).split("?")[0].split("#")[0]
    return p.rstrip("/").lower() or "/"


def read_fm(path):
    try:
        t = open(path, encoding="utf-8", errors="replace").read(20000)
    except OSError:
        return {}
    if not t.startswith("---\n"):
        return {}
    e = t.find("\n---\n", 4)
    fm = {}
    for ln in t[4:e].split("\n"):
        m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", ln)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm


def main():
    cand, flog, base, meta_p, toc_p, repos_p, out_s, out_a = sys.argv[1:9]
    btier = {}
    if len(sys.argv) > 10:
        for i, ln in enumerate(open(sys.argv[10], encoding="utf-8")):
            if i:
                q = ln.rstrip("\n").split("\t")
                if len(q) >= 6 and q[2] and q[5] in ("1", "2", "3"):
                    btier[q[2]] = (q[5], q[4], q[3])
    override = {}
    if len(sys.argv) > 9:
        for i, ln in enumerate(open(sys.argv[9], encoding="utf-8")):
            if i:
                p = ln.rstrip("\n").split("\t")
                override[p[0]] = p[1]
    saved = {}
    for ln in open(flog, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) >= 9:
            saved[p[0]] = os.path.join(base, p[7]) if p[7] else ""
    meta = {}
    for i, ln in enumerate(open(meta_p, encoding="utf-8")):
        if i:
            p = ln.rstrip("\n").split("\t")
            meta[p[0]] = p
    tocn = {}
    for i, ln in enumerate(open(toc_p, encoding="utf-8")):
        if i:
            p = ln.rstrip("\n").split("\t")
            tocn[p[0]] = p
    public = {}
    for ln in open(repos_p, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        public[p[0].lower()] = p[1]

    rows = OrderedDict()
    for i, ln in enumerate(open(cand, encoding="utf-8")):
        if i == 0:
            continue
        d, titles, srcs, cats, first = ln.rstrip("\n").split("\t")
        if first.startswith("http") and "learn.microsoft.com" not in first:
            continue
        lu = landing_url(first)
        m = meta.get(lu)
        if not m:
            continue
        status_code, final, title, layout, svc, toc = m[1], m[2], m[3], m[4], m[5], m[6]
        toc = override.get(lu, toc)
        fm = read_fm(saved.get(lu, "")) if status_code == "200" else {}
        k = key_of(final or lu) if status_code == "200" else key_of(lu)
        if status_code != "200":
            # 404 はパンくず TOC 等に残った古いリンク（Bing の旧 API やパス変更前の URL）で、退役の証拠ではない
            st = "dead-link"
            why = f"landing {status_code} (stale link; not evidence of retirement)"
        elif not (final or lu).startswith("https://learn.microsoft.com/"):
            st, why = "retired", "redirect off learn: " + final
        elif "/previous-versions/" in final:
            st, why = "retired", "redirect to /previous-versions/"
        elif k in ("/azure", "/"):
            st, why = "retired", "redirect to /azure/ root"
        elif re.search(r"\(preview\)", titles, re.I) or re.search(r"\bpreview\b", title, re.I):
            st, why = "preview", "(Preview) in hub card or page title"
        else:
            st, why = "GA", "no preview/retirement marker"
        repo = ""
        ocu = fm.get("original_content_git_url", "")
        mm = re.match(r"https://github\.com/([^/]+)/([^/]+)/", ocu)
        if mm:
            repo = mm.group(2)
        pub = repo[:-3] if repo.endswith("-pr") else repo
        if repo in btier and btier[repo][0] == "3":
            tier = "3:license-conflict(part B):" + btier[repo][2]
        elif not repo:
            tier = ""
        elif pub.lower() in public:
            tier = "1:" + public[pub.lower()] + ":" + pub
        else:
            tier = "2:no-public-mirror"
        e = rows.get(k)
        if e is None:
            e = rows[k] = {"titles": [], "src": set(), "cats": set(), "urls": [], "status": st, "why": why,
                           "final": final or lu, "layout": layout, "svc": svc, "toc": toc, "repo": repo, "tier": tier,
                           "commit": fm.get("git_commit_id", ""), "page_title": title}
        for t in titles.split(";"):
            if t and t not in e["titles"]:
                e["titles"].append(t)
        e["src"].update(srcs.split(","))
        e["cats"].update(x for x in cats.split(";") if x)
        e["urls"].append(lu)

    # パンくずだけが出典の記事ページは、配下にある親キーへ統合する（ハブのカードは製品として残す）
    aliases = []
    keys = list(rows)
    for k in keys:
        e = rows[k]
        if e["src"] != {"bread"} or e["layout"] in ("Hub", "Landing", "LandingPage") or e["status"] == "retired":
            continue
        # ルート（/azure, /）は docset ではないので親にしない（Bing 等の古いリンクを /azure に吸わせない）
        parents = [p for p in keys if p != k and p not in ("/azure", "/") and k.startswith(p + "/") and p in rows]
        if parents:
            par = max(parents, key=len)
            aliases.append((k, ";".join(e["titles"]), par, "merged: bread-only article under parent docset"))
            for t in e["titles"]:
                if t not in rows[par]["titles"]:
                    rows[par]["titles"].append(t)
            del rows[k]
    # 同じ toc.json を使うキー（共有 TOC）を数える
    toc_users = defaultdict(list)
    for k, e in rows.items():
        if e["toc"]:
            toc_users[e["toc"]].append(k)
    with open(out_s, "w", encoding="utf-8") as f:
        f.write("service\tdocs_path\ttoc_url\ttoc_nodes\ttoc_local_pages\ttoc_shared_with\tstatus\tstatus_basis\t"
                "sources\thub_categories\tms_service\tcontent_repo\tlicense_tier\tgit_commit_id\tall_titles\tlanding_urls\n")
        for k, e in rows.items():
            tn = tocn.get(e["toc"])
            nodes = tn[1] if tn else ("404" if e["toc"] else "")
            local = tn[3] if tn else ""
            shared = ";".join(x for x in toc_users.get(e["toc"], []) if x != k)
            # 転送で複数カードが 1 行にまとまった場合（Azure OpenAI Service / Microsoft Foundry → /azure/foundry）は
            # 着地ページのタイトルに含まれるカード名を表示名にする（無ければ先着）
            pt = e["page_title"].lower()
            name = next((t for t in e["titles"] if t and t.lower() in pt), e["titles"][0])
            f.write("\t".join([name, k, e["toc"], nodes, local, shared, e["status"], e["why"],
                               ",".join(sorted(e["src"])), ";".join(sorted(e["cats"])), e["svc"], e["repo"],
                               e["tier"], e["commit"], ";".join(e["titles"]), ";".join(e["urls"])]) + "\n")
    with open(out_a, "w", encoding="utf-8") as f:
        f.write("merged_key\ttitles\tinto_key\treason\n")
        for a in aliases:
            f.write("\t".join(a) + "\n")
    from collections import Counter
    c = Counter(e["status"] for e in rows.values())
    print(f"services={len(rows)} merged_children={len(aliases)} status={dict(c)} "
          f"toc_404={sum(1 for e in rows.values() if e['toc'] and e['toc'] not in tocn)} "
          f"shared_toc_keys={sum(1 for k,e in rows.items() if len(toc_users.get(e['toc'],[]))>1)}")


if __name__ == "__main__":
    main()
