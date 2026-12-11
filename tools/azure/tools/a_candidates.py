#!/usr/bin/env python3 -I
"""Azure サービス棚卸しの候補一覧を作る（Azure Phase 0 part A, item 4 の第 1 段）。

入力は 2 つの公開索引:
  - ハブの製品ディレクトリ（a_hub_products.py の出力 hub_products.tsv。MicrosoftDocs/azure-docs の articles/index.yml 由来）
  - パンくず TOC（https://learn.microsoft.com/en-us/azure/bread/toc.json。/azure/ 配下の docset の木）
各エントリの URL を「docs ディレクトリ」（toc.json を探す起点）に正規化し、重複をまとめて candidates.tsv に書く。
toc.json の実在確認とノード数の計測は a_toc_nodes.py（第 2 段）が行う。

Usage: python3 -I a_candidates.py <hub_products.tsv> <bread_toc.json> <out_candidates.tsv>
out: key(正規化した URL パス), titles(;区切り), sources(hub/bread), hub_categories, first_url
"""
import json
import re
import sys
from collections import OrderedDict


def card_key(url):
    """カード / リンクの URL をそのまま正規化したキー（親ディレクトリへ寄せない）。

    旧版は記事ページを指すカードを親ディレクトリへ寄せてから重複をまとめたため、同じディレクトリの別カード
    （storage/blobs の Azure Blob Storage と Data Lake Storage・Archive Storage、computer-vision の Vision と Face 等）が
    先着 1 件に吸収されて行が消えた。キーは URL 単位にし、同一 docset かどうかは toc.json の共有で表す。
    """
    u = url.strip()
    if u.startswith("http") and "learn.microsoft.com" not in u:
        return None
    u = re.sub(r"^https://learn\.microsoft\.com", "", u)
    u = re.sub(r"^/en-us", "", u)
    if not u.startswith("/"):
        u = "/azure/" + u
    u = u.split("#")[0].split("?")[0].replace("/./", "/")
    if u.endswith("/index.yml"):
        u = u[: -len("index.yml")]
    elif u.endswith(".md"):
        u = u[:-3]
    if not u.endswith("/") and "." not in u.rsplit("/", 1)[-1] and u.count("/") <= 2:
        u += "/"
    return u.lower()


def docs_dir(url):
    u = url.strip()
    if u.startswith("http") and "learn.microsoft.com" not in u:
        return None  # azure.microsoft.com 等の外部リンクは docs ではない
    u = re.sub(r"^https://learn\.microsoft\.com", "", u)
    u = re.sub(r"^/en-us", "", u)
    if not u.startswith("/"):
        u = "/azure/" + u
    u = u.split("#")[0].split("?")[0].replace("/./", "/")
    if u.endswith("/index.yml"):
        u = u[: -len("index.yml")]
    last = u.rstrip("/").rsplit("/", 1)[-1]
    if u.endswith(".md") or (not u.endswith("/") and ("-" in last and last.count("-") >= 1 and (
            "overview" in last or "introduction" in last or "storage-manage" in last))):
        u = u.rsplit("/", 1)[0] + "/"  # 記事ページを指すカードは親ディレクトリを docs ディレクトリとする
    if not u.endswith("/"):
        u += "/"
    return u.lower()


def main():
    hub_tsv, bread, out = sys.argv[1:4]
    c = OrderedDict()

    def add(d, title, src, cats, url):
        if d is None:
            return
        e = c.setdefault(d, {"titles": [], "src": set(), "cats": set(), "url": url})
        if title not in e["titles"]:
            e["titles"].append(title)
        e["src"].add(src)
        e["cats"].update(x for x in cats.split(";") if x)

    for i, ln in enumerate(open(hub_tsv, encoding="utf-8")):
        if i == 0:
            continue
        t, url, cats, _summ, _live = ln.rstrip("\n").split("\t")
        add(card_key(url), t, "hub", cats, url)
    d = json.load(open(bread, encoding="utf-8"))

    def walk(n, depth):
        for ch in n.get("children", []):
            href = ch.get("href") or ch.get("homepage") or ""
            if href and depth >= 1:
                add(card_key(href), ch.get("toc_title", ""), "bread", "", href)
            walk(ch, depth + 1)

    walk({"children": d["items"]}, 0)
    with open(out, "w", encoding="utf-8") as f:
        f.write("docs_dir\ttitles\tsources\thub_categories\tfirst_url\n")
        for k, e in c.items():
            f.write("\t".join([k, ";".join(e["titles"]), ",".join(sorted(e["src"])),
                               ";".join(sorted(e["cats"])), e["url"]]) + "\n")
    hub = sum(1 for e in c.values() if "hub" in e["src"])
    br = sum(1 for e in c.values() if "bread" in e["src"])
    both = sum(1 for e in c.values() if len(e["src"]) == 2)
    print(f"candidates={len(c)} from_hub={hub} from_bread={br} both={both}")


if __name__ == "__main__":
    main()
