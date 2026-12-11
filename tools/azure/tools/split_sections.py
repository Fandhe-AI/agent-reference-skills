#!/usr/bin/env python3 -I
"""長いページ（REST の Storage Accounts - Create 412KB、az storage account 149KB 等）を見出し単位の行範囲索引にする
（Azure Phase 0 part A, item 3）。

reference-researcher は Bash を持たないため、main がこの索引（TSV）を作って渡し、researcher は Read の offset / limit で
節ごとに読む。ファイルは分割コピーしない（索引だけ）。--write-dir を渡したときだけ節ごとのファイルを書く（上書きのみ、削除なし）。

見出しの判定はフェンス外の `## ` / `### ` / `#### ` のみ。learn の Markdown のタブ見出し `# [HTTP](#tab/HTTP)` と
コード内の `# PREREQUISITES` は見出しにしない。

Usage: python3 -I split_sections.py <page.md> <out_index.tsv> [--max-level 3] [--write-dir DIR]
out: level, heading, start_line(1 始まり), end_line, lines, bytes, max_line_chars
標準出力: 総行数・総バイト・最長行・最大節
"""
import argparse
import os
import re

FENCE = re.compile(r"^\s*(```|~~~)")
HEAD = re.compile(r"^(#{2,6}) (.+?)\s*$")
TAB = re.compile(r"^#{1,6} \[[^\]]+\]\(#tab/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("out")
    ap.add_argument("--max-level", type=int, default=3)
    ap.add_argument("--write-dir")
    a = ap.parse_args()
    lines = open(a.page, encoding="utf-8").read().split("\n")
    heads = []
    in_f = False
    for i, ln in enumerate(lines):
        if FENCE.match(ln):
            in_f = not in_f
            continue
        if in_f or TAB.match(ln):
            continue
        m = HEAD.match(ln)
        if m and len(m.group(1)) <= a.max_level:
            heads.append((len(m.group(1)), m.group(2), i))
    rows = []
    starts = [(0, "(preamble)", 0)] + heads
    for k, (lv, h, s) in enumerate(starts):
        e = starts[k + 1][2] if k + 1 < len(starts) else len(lines)
        seg = lines[s:e]
        rows.append((lv, h, s + 1, e, e - s, len("\n".join(seg).encode("utf-8")), max((len(x) for x in seg), default=0)))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("level\theading\tstart_line\tend_line\tlines\tbytes\tmax_line_chars\n")
        for r in rows:
            f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")
    if a.write_dir:
        os.makedirs(a.write_dir, exist_ok=True)
        for n, r in enumerate(rows):
            slug = re.sub(r"[^A-Za-z0-9]+", "-", r[1]).strip("-")[:60] or "section"
            with open(os.path.join(a.write_dir, f"{n:03d}-{slug}.md"), "w", encoding="utf-8") as f:
                f.write("\n".join(lines[r[2] - 1:r[3]]) + "\n")
    big = max(rows, key=lambda r: r[5])
    longest = max(rows, key=lambda r: r[6])
    print(f"lines={len(lines)} bytes={sum(r[5] for r in rows)} sections={len(rows)} "
          f"max_section='{big[1][:50]}' {big[5]}B {big[4]}lines max_line_chars={longest[6]} (in '{longest[1][:40]}')")


if __name__ == "__main__":
    main()
