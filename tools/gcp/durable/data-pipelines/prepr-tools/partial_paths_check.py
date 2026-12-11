#!/usr/bin/env python3
"""部分版 SKILL.md の本文で、バッククォート内のカテゴリ名・ページパス・glob（`airflow-*`）がブランチのツリーに実在するか、
実在しないものに「（後続 PR で投入）」が付いているかを調べる。使い方: partial_paths_check.py <SKILL.md> <branch skill dir> <full skill dir>"""
import fnmatch, os, re, sys
sk, tree, full = sys.argv[1:4]
refs = lambda d: sorted(os.listdir(os.path.join(d, 'references'))) if os.path.isdir(os.path.join(d, 'references')) else []
allcats = refs(full); have = set(refs(tree))
t = open(sk, encoding='utf-8').read()
body = t.split('\n---', 1)[1]
body = re.sub(r'^```.*?^```', '', body, flags=re.S | re.M)
bad = 0; n = 0
for m in re.finditer(r'`([^`\n]+)`', body):
    tok = m.group(1).strip().rstrip('/')
    if '<' in tok: continue  # `references/rest/<api>/README.md` のような書式の説明
    lstart = body.rfind('\n', 0, m.start()) + 1
    if body[lstart:].startswith('後続 PR で投入するカテゴリ'): continue  # 未投入カテゴリの一覧の行そのもの
    tok = re.sub(r'^references/', '', tok)
    first = tok.split('/')[0]
    if '*' in first:
        cats = [c for c in allcats if fnmatch.fnmatch(c, first)]
        if not cats: continue
        present = all(c in have for c in cats); partial = any(c in have for c in cats) and not present
    elif first in allcats:
        p = os.path.join(tree, 'references', tok)
        present = os.path.exists(p) or os.path.exists(p + '.md') if '/' in tok else first in have; partial = False
    else:
        continue
    n += 1
    after = body[m.end():m.end() + 14]
    marked = '後続 PR で投入' in after
    if (not present and not marked) or partial:
        bad += 1
        ln = body[:m.start()].count('\n') + 1
        print(f'  {"PARTIAL" if partial else "UNMARKED"} body-line {ln}: `{m.group(1)}` (present={present})')
print(f'checked {n} bad {bad}')
