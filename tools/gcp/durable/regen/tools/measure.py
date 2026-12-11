#!/usr/bin/env python3
"""再生成ツリーと main の clone の機械生成ディレクトリを比較し、スキル別・ディレクトリ別に変更ファイル数 / +行 / −行 / 差分 KB を出す。
使い方: measure.py <regen root> <clone skills dir> <out json>"""
import sys, os, json, difflib
gen, main, outp = sys.argv[1:4]
CATS = ('gcloud', 'commands', 'rest', 'rest-schemas', 'iam')
res = {}
for sk in sorted(os.listdir(gen)):
    if not sk.startswith('gcp-'): continue
    for cat in CATS:
        a = os.path.join(main, sk, 'references', cat); b = os.path.join(gen, sk, 'references', cat)
        if not (os.path.isdir(a) or os.path.isdir(b)): continue
        files = set()
        for root in (a, b):
            if os.path.isdir(root):
                for r, _, fs in os.walk(root):
                    for f in fs: files.add(os.path.relpath(os.path.join(r, f), root))
        for f in sorted(files):
            pa, pb = os.path.join(a, f), os.path.join(b, f)
            la = open(pa, encoding='utf-8').read().splitlines(keepends=True) if os.path.exists(pa) else []
            lb = open(pb, encoding='utf-8').read().splitlines(keepends=True) if os.path.exists(pb) else []
            if la == lb: continue
            d = list(difflib.unified_diff(la, lb, f'a/{sk}/{cat}/{f}', f'b/{sk}/{cat}/{f}', n=3))
            add = sum(1 for l in d if l.startswith('+') and not l.startswith('+++'))
            rem = sum(1 for l in d if l.startswith('-') and not l.startswith('---'))
            st = 'A' if not la else 'D' if not lb else 'M'
            res.setdefault(sk, []).append({'cat': cat, 'file': f, 'st': st, 'add': add, 'rem': rem,
                'dbytes': len(''.join(d).encode()), 'fbytes': os.path.getsize(pb) if lb else 0, 'flines': len(lb)})
json.dump(res, open(outp, 'w'), indent=1)
tot = [0, 0, 0, 0, 0]
print('| skill | files | +lines | -lines | diff KB | (gcloud / rest / rest-schemas / iam files) |')
for sk, L in res.items():
    c = {k: sum(1 for x in L if x['cat'] == k) for k in CATS}
    r = [len(L), sum(x['add'] for x in L), sum(x['rem'] for x in L), sum(x['dbytes'] for x in L)]
    print(f"| {sk} | {r[0]} | {r[1]} | {r[2]} | {r[3]/1024:.0f} | {c['gcloud']+c['commands']} / {c['rest']} / {c['rest-schemas']} / {c['iam']} |")
    for i in range(4): tot[i] += r[i]
print(f'| total | {tot[0]} | {tot[1]} | {tot[2]} | {tot[3]/1024:.0f} | |')
