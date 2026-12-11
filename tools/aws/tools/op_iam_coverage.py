#!/usr/bin/env python3
"""モデルの各 operation に IAM action 列を付けられるか（SAR JSON の Operations[].AuthorizedActions で対応付くか）を数える。
使い方: python3 -I op_iam_coverage.py <api-models-aws dir> <botocore/data dir> <sar json dir>
対応付けのキー: (boto3 サービス名, operation 名)。boto3 名は botocore data の serviceId == sdkId で引く。"""
import sys, os, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import load, botocore_ids
mdir, bdir, sdir = sys.argv[1:4]
auth = {}
for f in glob.glob(os.path.join(sdir, '*.json')):
    for o in json.load(open(f, encoding='utf-8')).get('Operations', []):
        for s in o.get('SDK', []):
            auth.setdefault((s['Name'], o['Name']), []).extend(o.get('AuthorizedActions', []))
bc = botocore_ids(bdir)
c = collections.Counter(); nosvc = []
for r in load(mdir):
    names = bc.get(r['sdkId'], [])
    for op in r['ops']:
        n = op.split('#')[1]
        hit = [auth.get((b, n)) for b in names if (b, n) in auth]
        if not hit: c['no_entry'] += 1
        elif not any(hit): c['entry_without_actions'] += 1
        else: c['mapped'] += 1
    if not any((b, op.split('#')[1]) in auth for b in names for op in r['ops']): nosvc.append(r['id'])
print(dict(c), 'total', sum(c.values())); print('services with 0 mapped ops', len(nosvc), nosvc)
