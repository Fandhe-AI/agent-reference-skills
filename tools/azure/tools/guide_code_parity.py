#!/usr/bin/env python3 -I
"""手書きガイドの入力全体で、Markdown のコードブロックの改行が HTML 版より失われている箇所を数える（試行の指摘 16 の計測）。
a_code_parity.py（part A）の md_blocks / html_blocks を使い、HTML を取得したページ（表のあるページ）だけを対象にする。
HTML の無いページの欠陥はこの方法では数えられない（下限）。
Usage: python3 -I guide_code_parity.py <raw_dir> <out.tsv>
out.tsv: url_path, lang, md_lines, html_lines（非空行の数が減ったブロック = 行が結合されたブロック）
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a_code_parity import html_blocks, md_blocks, squash  # noqa: E402


def main():
    raw, out = sys.argv[1:3]
    md_root, html_root = os.path.join(raw, "md"), os.path.join(raw, "html")
    rows, langs, pages = [], collections.Counter(), set()
    nblocks = 0
    for root, _, fs in os.walk(html_root):
        for f in fs:
            hp = os.path.join(root, f)
            mp = os.path.join(md_root, os.path.relpath(hp, html_root))[:-5] + ".md"
            if not os.path.exists(mp):
                continue
            mt = open(mp, encoding="utf-8", errors="replace").read()
            mb = md_blocks(mt)
            lang_of = [m.group(1).lower() for m in re.finditer(r"^\s*(?:```+|~~~+)\s*([A-Za-z0-9_+.-]*)\s*$", mt, re.M)][0::2]
            hb = html_blocks(open(hp, encoding="utf-8", errors="replace").read())
            hs = [squash(x) for x in hb]
            used = set()
            for k, m in enumerate(mb):
                nblocks += 1
                j = next((i for i, x in enumerate(hs) if i not in used and x == squash(m)), None)
                if j is None:
                    continue
                used.add(j)
                mn = sum(1 for x in m.split("\n") if x.strip())
                hn = sum(1 for x in hb[j].split("\n") if x.strip())
                if mn < hn:
                    lang = lang_of[k] if k < len(lang_of) else "?"
                    rows.append((os.path.relpath(mp, md_root), lang, mn, hn))
                    langs[lang] += 1
                    pages.add(mp)
    with open(out, "w", encoding="utf-8") as fo:
        fo.write("page\tlang\tmd_nonblank\thtml_nonblank\n")
        for r in rows:
            fo.write("\t".join(map(str, r)) + "\n")
    print(f"md_blocks_checked={nblocks} merged_blocks={len(rows)} pages={len(pages)} by_lang={dict(langs.most_common())}")


if __name__ == "__main__":
    main()
