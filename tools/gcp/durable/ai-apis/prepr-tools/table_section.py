#!/usr/bin/env python3
"""手書きページの表がどの H2 の下にあるかを調べ、## Options / Props 以外の H2 の下（### を含む）にある表を数える。
ロール・権限の表（見出し行に Role / Permission を含む）は別に出す（#1370 の Bugbot「IAM roles table not under Options」の型）。
使い方: table_section.py <hand skill dir>"""
import os, re, sys
root = sys.argv[1]; tot = 0; iam = []
for d, _, fs in os.walk(os.path.join(root, 'references')):
    for f in sorted(fs):
        if not f.endswith('.md') or f == 'README.md': continue
        p = os.path.join(d, f); h2 = None; inf = False; prev = ''
        for i, l in enumerate(open(p, encoding='utf-8'), 1):
            if re.match(r'^\s*(`{3,}|~{3,})', l): inf = not inf; continue
            if inf: continue
            m = re.match(r'^## (.+?)\s*$', l)
            if m: h2 = m.group(1)
            if l.startswith('|') and not prev.startswith('|'):
                if h2 != 'Options / Props':
                    tot += 1
                    if re.search(r'role|permission', l, re.I): iam.append(f'{os.path.relpath(p, root)}:{i} [{h2}] {l.strip()[:100]}')
            prev = l
print('tables outside Options / Props:', tot, 'role/permission tables there:', len(iam))
for x in iam: print('  ', x)
