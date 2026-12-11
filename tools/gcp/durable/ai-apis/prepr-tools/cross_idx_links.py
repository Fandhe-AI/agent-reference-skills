#!/usr/bin/env python3
"""手書き PR の各 idx で、その idx のページから後の idx で投入されるページへの相対リンク（PR head で切れる）を出す。
使い方: cross_idx_links.py <skill> <plan.json>（リポジトリルートで実行）"""
import json, os, re, sys
k, pf = sys.argv[1:3]; p = json.load(open(pf)); where = {}
for e in p:
    for f in e['files']: where[f] = e['idx']
n = 0
for e in p:
    if not e['root'].endswith('hand'): continue
    for f in e['files']:
        t = re.sub(r'^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', open(os.path.join(e['root'], k, f), encoding='utf-8').read(), flags=re.S | re.M)
        for m in re.finditer(r'\]\(([^)\s#]+\.md)(#[^)]*)?\)', t):
            u = m.group(1)
            if re.match(r'[a-z]+:', u): continue
            tgt = os.path.normpath(os.path.join(os.path.dirname(f), u))
            w = where.get(tgt)
            if w and w > e['idx'] and not tgt.endswith('README.md') or (w and w > e['idx'] and f != 'SKILL.md'):
                n += 1; print(f"idx {e['idx']} {f} -> {tgt} (idx {w})")
print(f'{k}: forward links {n}')
