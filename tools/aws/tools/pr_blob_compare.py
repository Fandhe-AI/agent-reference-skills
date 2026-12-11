#!/usr/bin/env python3
"""試行ツリーの各ファイルを、PR の diff の index 行の blob（新しい側の短縮 SHA）と比べる（2026-12-02、Task 7）。
git hash-object と同じ計算（'blob <len>\\0' + 中身の sha1）で、ファイルが PR の版と同じかどうかだけを出す。
使い方: python3 -I pr_blob_compare.py <pr diff> <tree root（<out>/<pr>）>"""
import sys, os, re, hashlib
diff, root = sys.argv[1:3]
L = open(diff, encoding='utf-8').read().split('\n')
same = differ = 0
for i, l in enumerate(L):
    m = re.match(r'^diff --git a/(\S+) b/(\S+)$', l)
    if not m:
        continue
    path = m.group(2)
    idx = next((x for x in L[i + 1:i + 4] if x.startswith('index ')), None)
    new = idx.split()[1].split('..')[1] if idx else None
    p = os.path.join(root, path)
    if not os.path.exists(p):
        print('MISSING', path); continue
    b = open(p, 'rb').read()
    h = hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
    ok = bool(new) and h.startswith(new)
    same += ok; differ += not ok
    print('SAME ' if ok else 'DIFF ', path, new, h[:len(new or '')])
print('same', same, 'differ', differ)
