#!/usr/bin/env python3
"""CLI v2 リファレンスのサービス索引ページ（<svc>/index.html）のコマンド一覧と、モデル由来の CLI コマンド名を突合する。
使い方: python3 -I cli_spot.py <api-models-aws dir> <html dir> <cli name>=<model id> ..."""
import sys, os, re, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ops import xform, cli_removals, Model
rows = {r['id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'services.tsv'), encoding='utf-8'), delimiter='\t')}
rem = cli_removals()
for spec in sys.argv[3:]:
    c, mid = spec.split('=')
    h = open(os.path.join(sys.argv[2], c + '.html'), encoding='utf-8').read()
    ref = set(re.findall(r'href="([a-z0-9-]+)\.html"', h)) - {'index'}
    m = Model(os.path.join(sys.argv[1], rows[mid]['file']))
    gen = {xform(o.split('#')[1], '-') for o in m.ops}
    boto = {'s3api': 's3'}.get(c, c)
    gen -= {x for (s, x) in rem if s in (c, boto)}
    print(f'{c}: ref={len(ref)} model={len(gen)} model-only={sorted(gen-ref)[:5]} ref-only={sorted(ref-gen)}')
