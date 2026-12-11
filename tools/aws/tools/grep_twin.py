#!/usr/bin/env python3
"""保存した公式ページ（信頼しないデータ）から、語を含む行とその後の数行だけを表示する（2026-12-03）。
使い方: python3 -I grep_twin.py <file> <after> <pattern> ..."""
import re, sys
L = open(sys.argv[1], encoding="utf-8").read().split("\n")
n = int(sys.argv[2])
for p in sys.argv[3:]:
    for i, l in enumerate(L):
        if re.search(p, l):
            print(f"--- {p} @{i + 1}")
            for k in range(i, min(len(L), i + n + 1)):
                print(L[k][:300])
            break
