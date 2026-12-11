"""Usage: python3 -I ctx.py <regex> <file or dir>... -> 一致した行（前後 1 行）を「ファイル名:行番号: 本文」で出す（大文字小文字を区別しない）"""
import os, re, sys
rx = re.compile(sys.argv[1], re.I); fs = []
for a in sys.argv[2:]:
    fs += [os.path.join(a, x) for x in sorted(os.listdir(a))] if os.path.isdir(a) else [a]
for f in fs:
    if not os.path.isfile(f): continue
    L = open(f, encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(L):
        if rx.search(l): print(f"{os.path.basename(f)}:{i+1}: {l.strip()[:400]}")
