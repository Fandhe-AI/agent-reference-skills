#!/usr/bin/env python3
"""ページ構造検査: H2 がテンプレート順の部分列か、Adapted 行のあるページに Notes の Corrected/Adapted 行があるか、
カテゴリ README の索引が実在ページと一致するか、H1 が 1 つか。使い方: struct_check.py <skill dir>"""
import os, re, sys
ORDER = ['Signature / Usage', 'Options / Props', 'Notes', 'Related']
root = sys.argv[1]; bad = 0; pages = 0; readmes = 0
def strip_fences(t): return re.sub(r'^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', t, flags=re.S | re.M)
for d, _, fs in os.walk(os.path.join(root, 'references')):
    mds = sorted(f for f in fs if f.endswith('.md'))
    for f in mds:
        p = os.path.join(d, f); t = open(p, encoding='utf-8').read(); b = strip_fences(t); rel = os.path.relpath(p, root)
        if f == 'README.md':
            readmes += 1
            listed = set(re.findall(r'\]\(\./([^)#]+)\)', b))
            here = {x for x in mds if x != 'README.md'} | {x + '/README.md' for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))}
            if listed != here:
                bad += 1; print('README', rel, 'unlisted', sorted(here - listed)[:5], 'nofile', sorted(listed - here)[:5])
            continue
        pages += 1
        h1 = re.findall(r'^# ', b, re.M); h2 = re.findall(r'^## (.+?)\s*$', b, re.M)
        if len(h1) != 1: bad += 1; print('H1', rel, len(h1))
        if any(h not in ORDER for h in h2) or [ORDER.index(h) for h in h2] != sorted(ORDER.index(h) for h in h2) or len(set(h2)) != len(h2):
            bad += 1; print('H2', rel, h2)
        if re.search(r'^Adapted \(not in the official docs\)', b, re.M) and not re.search(r'^- ((Corrected|Adapted) from the (official docs|Discovery document)|Removed from the official examples)', b, re.M):
            bad += 1; print('ADAPTED-NOTES', rel)
print('pages', pages, 'readmes', readmes, 'bad', bad)
