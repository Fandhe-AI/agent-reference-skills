#!/usr/bin/env python3 -I
"""learn の toc.json のノード数を数える（Azure Phase 0 part A, item 4）。

toc.json は {items:[{toc_title, href, children:[...]}]} の木。ノード数は他 docset へのリンク（http で始まる・別ディレクトリ）を
含むためページ数ではない。そこで 3 つの数を出す:
  nodes      全ノード数（見出しだけのノードも含む）
  hrefs      href を持つノード数
  local      href が相対パス（同じ docset 内の記事）で、かつ toc.json 内で重複しないもの = 収録候補ページ数の近似

Usage: python3 -I a_toc_nodes.py <fetch_log.tsv> <base_dir> <out.tsv>
fetch_log.tsv は a_fetch.py のログ。status 200 の行だけ読む。
out: toc_url, nodes, hrefs, local_unique, depth_max, top_titles(先頭 8 件)
"""
import json
import os
import sys


def walk(items, depth, acc):
    for it in items:
        acc["nodes"] += 1
        acc["depth"] = max(acc["depth"], depth)
        h = it.get("href")
        if h:
            acc["hrefs"] += 1
            if not h.startswith("http") and not h.startswith("/"):
                acc["local"].add(h.split("#")[0].split("?")[0])
        walk(it.get("children") or [], depth + 1, acc)


def main():
    log, base, out = sys.argv[1:4]
    rows = {}
    for ln in open(log, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) >= 8 and p[2] == "200" and p[7]:
            rows[p[0]] = os.path.join(base, p[7])
    with open(out, "w", encoding="utf-8") as f:
        f.write("toc_url\tnodes\threfs\tlocal_unique\tdepth_max\ttop_titles\n")
        tot = 0
        for url, path in rows.items():
            try:
                d = json.load(open(path, encoding="utf-8"))
            except Exception as e:
                f.write(f"{url}\tERR\t\t\t\t{type(e).__name__}\n")
                continue
            acc = {"nodes": 0, "hrefs": 0, "local": set(), "depth": 0}
            walk(d.get("items", []), 1, acc)
            tops = ";".join((it.get("toc_title") or "").replace("\t", " ") for it in d.get("items", [])[:8])
            f.write(f"{url}\t{acc['nodes']}\t{acc['hrefs']}\t{len(acc['local'])}\t{acc['depth']}\t{tops}\n")
            tot += acc["nodes"]
    print(f"tocs={len(rows)} nodes_total={tot}")


if __name__ == "__main__":
    main()
