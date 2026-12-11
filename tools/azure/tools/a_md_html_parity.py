#!/usr/bin/env python3 -I
"""learn の Markdown 本文（Accept: text/markdown）と HTML 版で、構造要素の数を突き合わせる（Azure Phase 0 part A, item 1）。

Markdown 本文を一次取得単位にしてよいか（表・コード・タブ・Note 類・ピボット・moniker が落ちないか）を判定するための計測器。
HTML 側は learn の描画規約（<table>, <pre>, div.tabGroup, div.NOTE 等, data-pivot, data-moniker）で数え、
Markdown 側は learn が返す形（`| --- |` 区切り行、``` フェンス、`# [X](#tab/y)`、単独行の `Note` 等）で数える。
HTML の本文範囲は <main> 内に限る（ナビ・フッターを数えない）。

Usage: python3 -I a_md_html_parity.py <md_dir> <html_dir> <out.tsv>
両ディレクトリの同名ファイル（拡張子違い）を対にする。
"""
import os
import re
import sys

ALERTS = ["NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"]


def body_md(text):
    # 先頭の YAML フロントマターを除く
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def count_md(text):
    b = body_md(text)
    lines = b.split("\n")
    fences = 0
    in_f = False
    tables = 0
    tabs = 0
    alerts = {a: 0 for a in ALERTS}
    for ln in lines:
        s = ln.strip()
        if s.startswith("```") or s.startswith("~~~"):
            if not in_f:
                fences += 1
            in_f = not in_f
            continue
        if in_f:
            continue
        if re.match(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?$", s):
            tables += 1
        if re.match(r"^#{1,6} \[[^\]]+\]\(#tab/[^)]+\)", s):
            tabs += 1
        if s.upper() in ALERTS and s[:1].isupper():
            alerts[s.upper()] += 1
    h2 = sum(1 for ln in lines if ln.startswith("## "))
    moniker = len(re.findall(r"::: ?moniker", b))
    pivot = len(re.findall(r"::: ?zone", b))
    return dict(tables=tables, pre=fences, tabs=tabs, h2=h2, moniker=moniker, pivot=pivot, **{a.lower(): alerts[a] for a in ALERTS})


def count_html(text):
    m = re.search(r"<main[^>]*>(.*)</main>", text, re.S)
    b = m.group(1) if m else text
    tabs = len(re.findall(r'<a [^>]*data-tab="[^"]+"', b)) or len(re.findall(r"<section [^>]*data-tab=", b))
    return dict(
        tables=len(re.findall(r"<table[\s>]", b)),
        pre=len(re.findall(r"<pre[\s>]", b)),
        tabs=len(re.findall(r'<section [^>]*data-tab="', b)) or tabs,
        h2=len(re.findall(r"<h2[\s>]", b)),
        moniker=len(re.findall(r"data-moniker=", b)),
        pivot=len(re.findall(r'data-pivot="', b)),
        **{a.lower(): len(re.findall(r'<div class="%s"' % a, b)) for a in ALERTS},
    )


def main():
    md_dir, html_dir, out = sys.argv[1:4]
    keys = ["tables", "pre", "tabs", "h2", "note", "tip", "important", "warning", "caution", "pivot", "moniker"]
    rows = []
    for fn in sorted(os.listdir(md_dir)):
        if not fn.endswith(".md"):
            continue
        h = os.path.join(html_dir, fn[:-3] + ".html")
        if not os.path.exists(h):
            continue
        cm = count_md(open(os.path.join(md_dir, fn), encoding="utf-8").read())
        ch = count_html(open(h, encoding="utf-8").read())
        rows.append((fn[:-3], cm, ch))
    with open(out, "w", encoding="utf-8") as f:
        f.write("page\t" + "\t".join(f"{k}_md\t{k}_html" for k in keys) + "\n")
        for name, cm, ch in rows:
            f.write(name + "\t" + "\t".join(f"{cm[k]}\t{ch[k]}" for k in keys) + "\n")
    tot = {k: [sum(r[1][k] for r in rows), sum(r[2][k] for r in rows)] for k in keys}
    print(f"pages={len(rows)}")
    for k in keys:
        mism = [r[0] for r in rows if r[1][k] != r[2][k]]
        print(f"{k}\tmd={tot[k][0]}\thtml={tot[k][1]}\tmismatch_pages={len(mism)}")


if __name__ == "__main__":
    main()
