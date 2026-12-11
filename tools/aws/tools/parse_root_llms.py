#!/usr/bin/env python3 -I
"""docs.aws.amazon.com のルート llms.txt をガイド単位の TSV（guides-raw.tsv）に分解する。Phase 0-1 のガイド一覧の起点。

後段の a_fetch_urls.py がこの llms_url 列でガイド別 llms.txt を取り、a_build_guides_tsv.py が guides.tsv にまとめる。
llms_url が重複する項目は最初の 1 件だけを残す。
Usage: python3 -I parse_root_llms.py <root-llms.txt> <out.tsv>
列: title, landing_md_url, llms_url
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
text = open(src, encoding="utf-8").read()
# 項目は "- [Title](landing): desc [llms.txt](url)" または "- [Title](url/llms.txt): desc" の 2 形式。
# ファイル末尾付近に、最後のガイド項目と後続の項目が 1 行に連結された行がある（2026-12-01 実測）ため、行ではなく "- [" で分割する。
items = re.split(r"(?:^|\n|(?<=\)))- \[", text)
rows = []
seen = set()
for it in items:
    m = re.match(r"(?P<title>[^\]]+)\]\((?P<landing>[^)]+)\)", it)
    if not m:
        continue
    title, landing = m.group("title"), m.group("landing")
    lm = re.search(r"\[llms\.txt\]\((?P<u>[^)]+)\)", it)
    if lm:
        llms = lm.group("u")
    elif landing.endswith("/llms.txt"):
        llms = landing
    else:
        continue
    if llms in seen:
        continue
    seen.add(llms)
    rows.append((title.strip(), landing.strip(), llms.strip()))
with open(out, "w", encoding="utf-8") as f:
    f.write("title\tlanding\tllms_url\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print(f"rows={len(rows)}")
