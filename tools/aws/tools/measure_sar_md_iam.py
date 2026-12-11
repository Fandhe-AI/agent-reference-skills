#!/usr/bin/env python3
"""iam-actions ページの中身を SAR の Markdown（full.md）だけで作れるかを、JSON と比べて測る（追加計測 2026-12-01）。
使い方: python3 -I measure_sar_md_iam.py <sar json dir> <sar full.md>
比べるもの（JSON はローカルの照合用）: prefix の有無、action 名、access level、action ごとのリソース型と condition key、
リソース型の ARN と condition key、condition key の型。md の値は sar_md.parse の解析結果（gen_iam.py と同じ）。"""
import sys, os, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sar_md import parse
from gen_iam import level
sar_dir, full = sys.argv[1:3]
md = parse(open(full, encoding='utf-8').read())
c = collections.Counter(); ex = collections.defaultdict(list)
def note(k, v):
    c[k] += 1
    if len(ex[k]) < 3:
        ex[k].append(v)
for f in sorted(glob.glob(os.path.join(sar_dir, '*.json'))):
    j = json.load(open(f, encoding='utf-8')); p = j['Name']
    c['prefixes'] += 1
    if p not in md:
        note('prefix_missing_in_md', p); c['actions_in_missing_prefixes'] += len(j['Actions']); continue
    m = md[p]
    ja = {a['Name']: a for a in j['Actions']}
    c['actions_json'] += len(ja); c['actions_md'] += len(m['actions'])
    for n in sorted(set(ja) - set(m['actions'])):
        note('action_json_only', f'{p}:{n}')
    for n in sorted(set(m['actions']) - set(ja)):
        note('action_md_only', f'{p}:{n}')
    for n in set(ja) & set(m['actions']):
        a, b = ja[n], m['actions'][n]
        c['actions_common'] += 1
        lj = set(level(a['Annotations']['Properties']).split(', '))
        lm = {x.strip() for x in b['access'].split(',') if x.strip()}
        if lj == lm: c['access_equal'] += 1
        else: note('access_differ', (f'{p}:{n}', sorted(lj), sorted(lm)))
        rj = {r['Name'] for r in a.get('Resources', [])}
        _rs = ' ' + b['resources'].replace('<br />', ' ') + ' '
        # リソース型名に空白を含むもの（lambda の `durable execution` 等）があるため、JSON の名前ごとに文字列で探す
        rm = {r for r in {x['Name'] for x in a.get('Resources', [])} if (' ' + r + ' ') in _rs or (' ' + r + '* ') in _rs}
        rm |= {t.rstrip('*') for t in _rs.split()} - {w for r in {x['Name'] for x in a.get('Resources', [])} if ' ' in r for w in r.split()} - rm
        dup = len(m['titles']) > 1
        if rj == rm: c['resources_equal'] += 1
        else: note('resources_differ_dup_section' if dup else 'resources_differ', (f'{p}:{n}', sorted(rj - rm)[:3], sorted(rm - rj)[:3]))
        kj = set(a.get('ActionConditionKeys', []))
        km = set(b['condkeys'].replace('<br />', ' ').split())
        if kj == km: c['condkeys_equal'] += 1
        elif kj <= km: c['condkeys_md_superset'] += 1
        else: note('condkeys_json_has_more', (f'{p}:{n}', sorted(kj - km)[:3]))
    for r in j.get('Resources', []):
        c['resource_types_json'] += 1
        mr = m['resources'].get(r['Name'])
        if not mr: note('resource_type_missing_in_md', f"{p}:{r['Name']}"); continue
        arn_j = ' '.join(r.get('ARNFormats', []))
        arn_m = re.sub(r'`', '', mr['arn']).replace('\\*', '*').replace('\\_', '_').replace('<br />', ' ').strip()
        if arn_j == arn_m: c['arn_equal'] += 1
        else: note('arn_differ', (f"{p}:{r['Name']}", arn_j[:80], arn_m[:80]))
        if set(r.get('ConditionKeys', [])) == set(mr['condkeys'].replace('<br />', ' ').split()): c['resource_condkeys_equal'] += 1
        else: note('resource_condkeys_differ', f"{p}:{r['Name']}")
    for k in j.get('ConditionKeys', []):
        c['condkeys_json'] += 1
        mk = m['condkeys'].get(k['Name'])
        if not mk: note('condkey_missing_in_md', f"{p}:{k['Name']}"); continue
        if [t.strip() for t in mk['type'].split(',')] == k.get('Types', []) or mk['type'] in k.get('Types', []): c['condkey_type_equal'] += 1
        else: note('condkey_type_differ', (k['Name'], k.get('Types'), mk['type']))
print(dict(c))
for k, v in ex.items():
    print(' ', k, v)
