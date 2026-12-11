#!/usr/bin/env python3
"""gen_ops.xform（botocore xform_name の再実装）を SAR JSON の SDK Method（boto3 のメソッド名）と全件突合する。
使い方: python3 -I xform_check.py <sar json dir>"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ops import xform
ok = ng = 0; bad = []
for f in glob.glob(os.path.join(sys.argv[1], '*.json')):
    for o in json.load(open(f, encoding='utf-8')).get('Operations', []):
        for s in o.get('SDK', []):
            if xform(o['Name'], '_') == s['Method']: ok += 1
            else: ng += 1; bad.append((s['Name'], o['Name'], s['Method'], xform(o['Name'], '_')))
print('match', ok, 'mismatch', ng); [print(b) for b in bad[:15]]
