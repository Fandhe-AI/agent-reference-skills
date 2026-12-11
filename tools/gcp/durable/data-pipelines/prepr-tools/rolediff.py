#!/usr/bin/env python3
"""old/new の差分の各行が ROLE_ID の誤置換の復元だけかを調べる。old 側で ROLE_ID を含む行・Role ID の注記・Adapted 行の ROLE_ID 句、
new 側でその行の ROLE_ID を実在ロールに戻した行だけなら OK。使い方: rolediff.py <old dir> <new dir>"""
import difflib, os, re, sys
a, b = sys.argv[1:3]; bad = ok = files = 0
for d, _, fs in os.walk(a):
    for f in fs:
        pa = os.path.join(d, f); pb = os.path.join(b, os.path.relpath(pa, a))
        x, y = open(pa).read().split('\n'), open(pb).read().split('\n')
        if x == y: continue
        files += 1
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op == 'equal': continue
            old, new = x[i1:i2], y[j1:j2]
            good = all(('ROLE_ID' in l or l.startswith('- Role ID:')) for l in old) and \
                   all(re.sub(r'roles/[A-Za-z0-9_.]+', 'ROLE_ID', l) in [re.sub(r'roles/[A-Za-z0-9_.]+', 'ROLE_ID', o) for o in old] or l.startswith('Adapted (not in the official docs)') for l in new)
            if good: ok += 1
            else:
                bad += 1; print('UNEXPECTED', os.path.relpath(pa, a), old[:2], new[:2])
print('files', files, 'hunks ok', ok, 'unexpected', bad)
