#!/usr/bin/env python3 -I
"""Azure docs ハブ（learn.microsoft.com/en-us/azure/）の製品ディレクトリを、公開ミラーの index.yml と
ライブページの Markdown 本文の両方から列挙して突き合わせる（Azure Phase 0 part A, item 4）。

index.yml は MicrosoftDocs/azure-docs（公開ミラー、CC-BY-4.0）の articles/index.yml。ライブのハブは
非公開リポジトリ azure-docs-pr から生成されるため、両者の差（ミラーの遅れ）をここで検出する。
カテゴリ（azureCategories）は index.yml にしか無い（ライブ Markdown ではフィルタ見出しが空の箇条書きになる）。

Usage: python3 -I a_hub_products.py <index.yml> <hub.md> <out.tsv>
out.tsv: title, url, categories(;区切り), summary, in_live_md(yes/no)
標準出力に件数と差分を出す。
"""
import re
import sys

import yaml


def norm(url):
    u = url.strip()
    u = re.sub(r"^https://learn\.microsoft\.com", "", u)
    u = re.sub(r"^/en-us", "", u)
    if not u.startswith("/"):
        u = "/azure/" + u  # ハブ本文の相対リンクは /en-us/azure/ 基準
    u = u.split("#")[0].split("?")[0]
    # index.yml はソースのファイル名（index.yml / *.md, ./ 始まり）、ライブはレンダリング後の URL
    u = u.replace("/./", "/")
    if u.endswith("/index.yml"):
        u = u[: -len("index.yml")]
    elif u.endswith(".md"):
        u = u[:-3]
    return u.rstrip("/").lower()


def main():
    yml, md, out = sys.argv[1:4]
    d = yaml.safe_load(open(yml, encoding="utf-8"))
    items = d["productDirectory"]["items"]
    text = open(md, encoding="utf-8").read()
    live = {}
    for m in re.finditer(r"!\[\]\([^)]*\)\[([^\]]+)\]\(([^)]+)\)", text):
        live.setdefault(norm(m.group(2)), m.group(1))
    rows = []
    seen = set()
    for it in items:
        u = norm(it["url"])
        cats = ";".join(it.get("azureCategories") or [])
        rows.append((it["title"], it["url"], cats, (it.get("summary") or "").replace("\t", " "),
                     "yes" if u in live else "no"))
        seen.add(u)
    with open(out, "w", encoding="utf-8") as f:
        f.write("title\turl\tcategories\tsummary\tin_live_md\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    only_yml = [r for r in rows if r[4] == "no"]
    only_live = [(t, u) for u, t in live.items() if u not in seen]
    cats = set()
    for r in rows:
        cats.update(c for c in r[2].split(";") if c)
    print(f"index.yml products={len(rows)} live_md_cards={len(live)} categories={len(cats)} "
          f"only_in_yml={len(only_yml)} only_in_live={len(only_live)}")
    for r in only_yml:
        print("ONLY_YML\t" + r[0] + "\t" + r[1])
    for t, u in only_live:
        print("ONLY_LIVE\t" + t + "\t" + u)


if __name__ == "__main__":
    main()
