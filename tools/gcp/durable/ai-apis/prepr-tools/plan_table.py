#!/usr/bin/env python3
"""plan-all の各 idx の行数・バイト数・root・カテゴリを表にする。手書きカテゴリが PR をまたいでいないかも調べる。
使い方: plan_table.py <skill> <plan.json>（リポジトリルートで実行）"""
import json, os, sys, collections
k, pf = sys.argv[1], sys.argv[2]; p = json.load(open(pf))
nh = sum(1 for e in p if e['root'].endswith('hand'))
catidx = collections.defaultdict(set)
print(f'## {k}: {len(p)} PRs (NHAND={nh})')
print('| idx | 種別 | 行数 | バイト | ファイル | カテゴリ |'); print('|---|---|---|---|---|---|')
for e in p:
    b = sum(os.path.getsize(os.path.join(e['root'], k, f)) for f in e['files'])
    ln = sum(sum(1 for _ in open(os.path.join(e['root'], k, f), encoding='utf-8')) for f in e['files'])
    cats = []
    for f in e['files']:
        s = f.split('/'); c = s[1] if s[0] == 'references' and len(s) > 2 else s[0]
        if s[0] == 'references' and s[1] in ('gcloud', 'rest', 'rest-schemas') and len(s) > 3: c = f'{s[1]}/{s[2]}'
        if c not in cats: cats.append(c)
        if e['root'].endswith('hand'): catidx[c].add(e['idx'])
    kind = '手書き' if e['root'].endswith('hand') else '機械生成'
    flag = ' **超過**' if ln > 4500 or b > 300000 else ''
    print(f"| {e['idx']} | {kind} | {ln}{flag} | {b:,} | {len(e['files'])} | {', '.join(cats[:8])}{' ほか' + str(len(cats)-8) if len(cats) > 8 else ''} |")
split = {c: sorted(v) for c, v in catidx.items() if len(v) > 1 and c != 'SKILL.md'}
print(f'\n手書きカテゴリの PR またぎ: {split or "なし"}')
