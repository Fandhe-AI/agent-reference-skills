#!/usr/bin/env python3 -I
"""GCP の手書きページと、その出典の Markdown twin（clean_twin.py で整形済み）の大きさの比（brief-guides.md task 3）。
Azure の整形済み入力から出力（転記ページ）の行数・バイトを見積もる係数にする。
Usage: python3 -I guide_ratio.py <hand.md> <twin_clean.md> [<hand.md> <twin_clean.md> ...]
標準出力: ページごとの行・バイトと比、合計の比（行・バイト）。
"""
import sys


def size(p):
    t = open(p, encoding="utf-8").read()
    return t.count("\n") + (0 if t.endswith("\n") else 1), len(t.encode("utf-8"))


a = sys.argv[1:]
tl = tb = sl = sb = 0
for h, w in zip(a[0::2], a[1::2]):
    hl, hb = size(h)
    wl, wb = size(w)
    tl, tb, sl, sb = tl + hl, tb + hb, sl + wl, sb + wb
    print(f"{h}\thand {hl} lines {hb} B\ttwin {wl} lines {wb} B\tratio lines {hl / wl:.3f} bytes {hb / wb:.3f}")
print(f"TOTAL hand {tl} lines {tb} B / twin {sl} lines {sb} B -> ratio lines {tl / sl:.3f} bytes {tb / sb:.3f}")
