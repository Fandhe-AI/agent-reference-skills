#!/usr/bin/env python3 -I
"""ルート llms.txt から得たガイド一覧（guides-raw.tsv）と、DL 済みのガイド別 llms.txt・full.md の HEAD 結果を突き合わせ、
Phase 0-1 の成果物 guides.tsv を作る。

ガイド種別は機械判定（タイトル末尾の語 → URL パス → "Other" の順）で、索引スキル作成時の分類の初期値にすぎない。
サービス／製品名はタイトルから種別語を除いたもので、part B のサービス ID（api-models-aws）との対応付けは part B 側で行う。

Usage: python3 -I a_build_guides_tsv.py <guides-raw.tsv> <fetch-log.tsv> <fullmd-head.tsv> <out guides.tsv> [override.tsv]
  fetch-log.tsv: a_fetch_urls.py のログ（url, status, ..., saved_path）
  override.tsv: url<TAB>local_path（macOS の大文字小文字非区別で衝突したファイルの差し替え）
"""
import re
import sys
from urllib.parse import urlsplit

raw, log, head, out = sys.argv[1:5]
override = {}
if len(sys.argv) > 5:
    for line in open(sys.argv[5], encoding="utf-8"):
        u, p = line.rstrip("\n").split("\t")
        override[u] = p

saved = {}
for line in open(log, encoding="utf-8"):
    c = line.rstrip("\n").split("\t")
    if len(c) >= 7:
        saved[c[0]] = (c[1], c[6])

fullmd = {}
for line in open(head, encoding="utf-8"):
    c = line.rstrip("\n").split("\t")
    # full.md が無いガイドも 200 + text/html（サイトの 404 相当ページ）を返すため、Content-Type で有無を判定する
    exists = "yes" if c[1] == "200" and c[2].startswith("text/markdown") else f"no ({c[1]} {c[2].split(';')[0]})"
    fullmd[c[0]] = (exists, c[3] if exists == "yes" else "-")

SUFFIXES = [
    "API Reference Guide", "API Reference", "API reference", "Command Line Reference", "CLI Reference",
    "Template Reference", "Reference Guide", "User Guide", "Developer Guide", "Administration Guide",
    "Administrator Guide", "Getting Started Guide", "Best Practices Guide", "Release Notes", "Exam Guide",
    "Tutorial", "Reference", "Guide", "Welcome",
]
TYPE_NORM = {"API reference": "API Reference", "API Reference Guide": "API Reference", "Welcome": "API Reference"}
SPECIAL = {"prescriptive-guidance", "whitepapers", "solutions", "wellarchitected", "architecture-diagrams", "ai"}


def classify(title, llms_url):
    for s in SUFFIXES:
        m = re.search(r"^(.*?)\s*\b" + re.escape(s) + r"(\s*\(.*\))?(\s+for\s+.*)?$", title)
        if m and m.group(1):
            t = TYPE_NORM.get(s, s)
            if s == "Exam Guide":
                t = "Certification Exam Guide"
            return m.group(1).strip(), t, "title"
    path = urlsplit(llms_url).path.lower()
    if "/apireference/" in path or "/api/" in path:
        return title, "API Reference", "url"
    if "/userguide/" in path or "/ug/" in path:
        return title, "User Guide", "url"
    if "/devguide/" in path or "/developerguide/" in path:
        return title, "Developer Guide", "url"
    return title, "Other", "-"


rows = []
for i, line in enumerate(open(raw, encoding="utf-8")):
    if i == 0:
        continue
    title, landing, llms = line.rstrip("\n").split("\t")
    product, gtype, how = classify(title, llms)
    seg = urlsplit(llms).path.strip("/").split("/")[0]
    if seg in SPECIAL:
        gtype, how = "Hub (" + seg + ")", "hub"
    st, path = saved.get(llms, ("-", ""))
    path = override.get(llms, path)
    pages = chars = sub_llms = "-"
    if st == "200" and path:
        text = open(path, encoding="utf-8", errors="replace").read()
        links = set(re.findall(r"\]\((https://[^)\s]+?\.md)\)", text))
        links = {u for u in links if not u.endswith("/full.md")}
        pages = str(len(links))
        chars = str(len(text))
        sub_llms = str(len(set(re.findall(r"\]\((https://[^)\s]+?/llms\.txt)\)", text))))
    fm_url = re.sub(r"llms\.txt$", "full.md", llms)
    fst, flen = fullmd.get(fm_url, ("not-checked", "-"))
    rows.append((llms, product, gtype, how, title, st, pages, sub_llms, chars, fst, flen))

with open(out, "w", encoding="utf-8") as f:
    f.write("llms_url\tproduct\tguide_type\ttype_by\ttitle\tllms_status\tpages_listed\tsub_llms_listed\t"
            "llms_chars\tfull_md_status\tfull_md_bytes\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print(f"rows={len(rows)}")
