#!/usr/bin/env python3
"""measure_sar_md_iam.py で JSON とずれた項目が、SAR の Markdown（full.md）の本文に本当に無いのか、
sar_md.parse が落としているだけなのかを、本文の文字列で確かめる（追加計測 2026-12-01）。
使い方: python3 -I measure_sar_md_raw.py <sar json dir> <sar full.md>"""
import sys, os, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sar_md import parse
sar_dir, full = sys.argv[1:3]
text = open(full, encoding='utf-8').read()
md = parse(text)
secs = collections.defaultdict(list)
for s in re.split(r'^### Actions, resources, and condition keys for ', text, flags=re.M)[1:]:
    p = re.search(r'\(service prefix: `([^`]+)`\)', s)
    if p:
        secs[p.group(1)].append(s)


def action_items(p, n):
    """prefix p の全節から action n の項目テキスト（リスト形式の項目、または表の行）を集める。operation 節は除く。"""
    out = []
    for s in secs[p]:
        for sub in re.split(r'^#### ', s, flags=re.M)[1:]:
            if sub.startswith('API operations defined'):
                continue
            L = sub.split('\n')
            for i, l in enumerate(L):
                if re.match(r'^- \*\*\s+(\[' + re.escape(n) + r'\]\(|' + re.escape(n) + r'\s+\*\*)', l):
                    blk = [l]
                    for l2 in L[i + 1:]:
                        if l2.startswith('  - '):
                            blk.append(l2)
                        else:
                            break
                    out.append('\n'.join(blk))
                elif re.match(r'^\|\s*\[' + re.escape(n) + r'\]\(', l):
                    out.append(l)
    return out


def has_link(txt, name):
    return re.search(r'\[' + re.escape(name).replace('\\*', r'\\?\*') + r'(\\\*)?\]\(', txt) is not None


c = collections.Counter(); ex = collections.defaultdict(list)
BYP = collections.defaultdict(collections.Counter)
def note(k, v):
    c[k] += 1
    BYP[k][(v[0] if isinstance(v, tuple) else v).split(':')[0]] += 1
    if len(ex[k]) < 4:
        ex[k].append(v)
for f in sorted(glob.glob(os.path.join(sar_dir, '*.json'))):
    j = json.load(open(f, encoding='utf-8')); p = j['Name']
    if p not in md:
        c['prefix_absent_from_md_text' if p not in secs else 'prefix_in_text_but_not_parsed'] += 1
        continue
    m = md[p]
    rc = {r['Name']: set(r.get('ConditionKeys', [])) for r in j.get('Resources', [])}
    for a in j['Actions']:
        n = a['Name']
        items = action_items(p, n)
        if n not in m['actions']:
            note('action_json_only_present_in_text' if items else 'action_json_only_absent_in_text', f'{p}:{n}')
            continue
        rj = {r['Name'] for r in a.get('Resources', [])}
        _rs = ' ' + m['actions'][n]['resources'].replace('<br />', ' ') + ' '
        # リソース型名に空白を含むもの（lambda の `durable execution` 等）があるため、JSON の名前ごとに文字列で探す
        rm = {r for r in {x['Name'] for x in a.get('Resources', [])} if (' ' + r + ' ') in _rs or (' ' + r + '* ') in _rs}
        rm |= {t.rstrip('*') for t in _rs.split()} - {w for r in {x['Name'] for x in a.get('Resources', [])} if ' ' in r for w in r.split()} - rm
        for r in sorted(rj - rm):
            note('action_resource_present_in_text' if any(has_link(t, r) for t in items) else 'action_resource_absent_in_text',
                 f'{p}:{n}:{r}')
        kj = set(a.get('ActionConditionKeys', []))
        km = set(m['actions'][n]['condkeys'].replace('<br />', ' ').split())
        extra = km - kj
        if extra:
            res_keys = set().union(*[rc.get(r, set()) for r in rj]) if rj else set()
            if extra <= res_keys:
                c['condkeys_md_extra_all_from_resource_types'] += 1
            elif all(k in res_keys or k.startswith('aws:') for k in extra):
                c['condkeys_md_extra_resource_or_aws_global'] += 1
            else:
                note('condkeys_md_extra_other', (f'{p}:{n}', sorted(extra - res_keys)[:3]))
    alltext = '\n'.join(secs[p])
    for r in j.get('Resources', []):
        if r['Name'] not in m['resources']:
            hit = re.search(r'^\|\s*\[' + re.escape(r['Name']) + r'\]\(', alltext, re.M) or \
                  re.search(r'^\|\s*' + re.escape(r['Name']) + r'\s*\|', alltext, re.M)
            note('resource_type_present_in_text' if hit else 'resource_type_absent_in_text', f"{p}:{r['Name']}")
    for k in j.get('ConditionKeys', []):
        if k['Name'] not in m['condkeys']:
            hit = re.search(r'^\|\s*\[' + re.escape(k['Name']) + r'\]\(', alltext, re.M)
            note('condkey_present_in_text' if hit else 'condkey_absent_in_text', f"{p}:{k['Name']}")
print(dict(c))
for k, v in ex.items():
    print(' ', k, v)

for k in ('action_resource_present_in_text', 'action_resource_absent_in_text'):
    print(k, 'by prefix (sections in md):', [(p_, n_, len(secs[p_])) for p_, n_ in BYP[k].most_common(12)])
