#!/usr/bin/env python3
"""手書きファイル（SKILL.md を含む）の相対リンクを、合わせたツリーで解決する。使い方: hand2mach.py <hand skill dir> <assembled skill dir>
機械生成カテゴリへのリンクとそれ以外を分けて数え、解決しないもの（ファイル・アンカー）を出す。アンカーは linkcheck_md.py の slugs を使う。"""
import os, re, sys, importlib.util
hand, asm = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('lc', '<SCRATCH>/bin/linkcheck_md.py')
src = open(spec.origin).read(); ns = {}
exec(compile(src.split('\nroot = sys.argv[1]')[0] + '\n' + 'def slugs' + src.split('def slugs', 1)[1].split('\n\n\n')[0], 'lc', 'exec'), ns)
slugs = ns['slugs']
MC = ('gcloud', 'iam', 'rest', 'rest-schemas')
nm = no = bad = 0
for d, _, fs in os.walk(hand):
    for f in fs:
        if not f.endswith('.md'): continue
        rel = os.path.relpath(os.path.join(d, f), hand)
        t = re.sub(r'^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', open(os.path.join(d, f), encoding='utf-8').read(), flags=re.S | re.M)
        for m in re.finditer(r'\]\(([^)\s]+)\)', t):
            u = m.group(1)
            if re.match(r'[a-z]+:', u) or u.startswith('#'): continue
            path, _, anc = u.partition('#')
            tgt = os.path.normpath(os.path.join(os.path.dirname(os.path.join(asm, rel)), path))
            parts = os.path.relpath(tgt, asm).split(os.sep)
            ismach = len(parts) > 1 and parts[0] == 'references' and parts[1] in MC
            if ismach: nm += 1
            else: no += 1
            ok = os.path.exists(tgt) and (not anc or anc in slugs(tgt))
            if not ok: bad += 1; print('BAD', rel, u)
print(f'machine-links {nm} other-links {no} bad {bad}')
