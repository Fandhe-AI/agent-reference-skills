#!/usr/bin/env python3
"""SAR JSON の Annotations.Properties から Access level を導けるかを、full.md の Access level と全件突合して確かめる。
使い方: python3 -I access_check.py <full.md> <sar json dir>"""
import sys, os, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sar_md import parse
def level(p):
    out = []
    if p.get('IsPermissionManagement'): out.append('Permissions management')
    if p.get('IsTaggingOnly'): out.append('Tagging')
    if p.get('IsWrite'): out.append('Write')
    if p.get('IsList'): out.append('List')
    return out or ['Read']
md = parse(open(sys.argv[1], encoding='utf-8').read())
c = collections.Counter(); ex = []
for f in glob.glob(os.path.join(sys.argv[2], '*.json')):
    j = json.load(open(f, encoding='utf-8'))
    for a in j['Actions']:
        m = md.get(j['Name'], {}).get('actions', {}).get(a['Name']) if j['Name'] in md else None
        if not m: c['json_only'] += 1; continue
        mine = sorted(level(a['Annotations']['Properties'])); theirs = sorted(x.strip() for x in m['access'].split(','))
        if mine == theirs: c['match'] += 1
        else: c['mismatch'] += 1; ex.append((j['Name'], a['Name'], mine, theirs))
print(dict(c)); [print(e) for e in ex[:10]]
