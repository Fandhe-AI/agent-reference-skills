#!/usr/bin/env python3
"""指定した生成ページの全 fence を、直前の非空行と一緒に短縮表示する（Task 1 のサンプル表示用、2026-12-01）。
使い方: python3 -I show_fences.py <root> <相対パス> [...]（各 fence は先頭 4 行、各行 140 字まで）"""
import sys, os, re
root = sys.argv[1]
for rel in sys.argv[2:]:
    L = open(os.path.join(root, rel), encoding='utf-8').read().split('\n')
    print(f'=== {rel}')
    i = 0
    while i < len(L):
        m = re.match(r'^(```+|~~~+)(\S*)\s*$', L[i])
        if not m:
            i += 1; continue
        j = i + 1
        while j < len(L) and L[j].strip() != m.group(1):
            j += 1
        prev = next((x for x in reversed(L[:i]) if x.strip()), '')
        print(f'  L{i+1} prev: {prev[:200]}')
        print(f'    {m.group(0)}')
        for l in L[i + 1:min(j, i + 5)]:
            print('    ' + l[:140])
        if j - i - 1 > 4:
            print(f'    ... ({j - i - 1} lines)')
        print('    ' + m.group(1))
        i = j + 1
