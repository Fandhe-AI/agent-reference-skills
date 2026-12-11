#!/usr/bin/env python3 -I
"""入力ページの Markdown 表（| で始まる連続行）を列挙する読み取り専用の調査（guide_units.py の表分割の設計用）。
Usage: python3 -I table_probe.py <file> [start end]"""
import sys
p = sys.argv[1]
ls = open(p, encoding="utf-8").read().split("\n")
s, e = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, len(ls))
i = s
while i <= e:
    if ls[i - 1].lstrip().startswith("|"):
        j = i
        while j + 1 <= e and ls[j].lstrip().startswith("|"):
            j += 1
        b = sum(len(x.encode()) + 1 for x in ls[i - 1:j])
        print(f"table {i}-{j} rows={j - i + 1} bytes={b} maxrow={max(len(x.encode()) for x in ls[i - 1:j])} sep_ok={set(ls[i].replace('|','').strip()) <= set('-: ')}")
        i = j + 1
    else:
        i += 1
print("lines", len(ls), "bytes", sum(len(x.encode()) + 1 for x in ls))
