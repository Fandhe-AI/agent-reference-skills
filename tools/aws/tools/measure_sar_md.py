#!/usr/bin/env python3
"""SAR JSON を公開物に使わない案（SAR の Markdown（CC-BY-SA）+ api-models-aws（Apache-2.0）+ botocore 1.44.15（Apache-2.0））
で、何が残り何が失われるかを測る（追加計測 2026-12-01。生成器は変えない。JSON はローカルの照合にだけ使う）。
使い方: python3 -I measure_sar_md.py <api-models-aws dir> <sar json dir> <sar full.md> <botocore/data dir> <botocore/__init__.py>
測るもの:
 A. operation → IAM action: md の「API operations defined by」節（項目ごとに IAM action と、ある場合は SDK client）。
    SDK client が書かれていない項目は、その節の prefix と同名の arnNamespace / sigv4 / endpointPrefix / CLI 名を持ち、
    その operation を持つモデルに割り当てる（JSON は使わない）。gen_ops.py の JSON 版（19,517 件）と集合で比べる
 B. boto3 名: botocore 1.44.15 の service-2.json に operation があれば xform_name（gen_ops.xform。botocore の
    xform_name と同じ正規表現・_xform_cache の写し）で作る。JSON の SDK Method と照合する
 C. iam-actions ページ: action 名集合・access level・action ごとのリソース型と condition key・リソース型の ARN と
    condition key・condition key の型を、md と JSON で比べる"""
import sys, os, re, json, glob, gzip, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_ops import Model, xform, boto_for
from gen_iam import level
from sar_md import parse, unlink
models, sar_dir, full, bc_data, bc_init = sys.argv[1:6]
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
text = open(full, encoding='utf-8').read()
out = collections.Counter()

# ---- _xform_cache の写しと botocore の原本が同じか
def cache_entries(t):
    return set(re.findall(r"\(\s*'(\w+)',\s*'([_-])',?\s*\):\s*'([\w-]+)'", t))
orig = open(bc_init, encoding='utf-8').read()
orig_cache = orig[orig.index('_xform_cache = {'):orig.index('}', orig.index('_xform_cache = {'))]
copy = open(os.path.join(os.path.dirname(HERE), 'data', 'botocore_xform_cache.py.txt'), encoding='utf-8').read()
print('xform_cache entries botocore', len(cache_entries(orig_cache)), 'copy', len(cache_entries(copy)),
      'identical', cache_entries(orig_cache) == cache_entries(copy))
print('regexes in botocore/__init__.py:', [l for l in orig.split('\n') if re.match(r'^_(first_cap_regex|end_cap_regex|special_case_transform) = ', l)])

# ---- JSON（照合用）
jauth, jmeth, jsdk_of_prefix = {}, {}, collections.defaultdict(set)
J = {}
for f in glob.glob(os.path.join(sar_dir, '*.json')):
    j = json.load(open(f, encoding='utf-8')); J[j['Name']] = j
    for o in j.get('Operations', []):
        for s in o.get('SDK', []):
            jauth.setdefault((s['Name'], o['Name']), set()).update(f"{a['Service']}:{a['Name']}" for a in o.get('AuthorizedActions', []))
            jmeth.setdefault((s['Name'], o['Name']), set()).add(s['Method'])
            jsdk_of_prefix[j['Name']].add(s['Name'])

# ---- モデル
mops = {}   # model id -> set(op)
for r in rows:
    m = Model(os.path.join(models, r['file']))
    mops[r['id']] = {o.split('#')[1] for o in m.ops}
names_of = {r['id']: set(boto_for(r, None)) for r in rows}
keys_of = {r['id']: {r['arnNamespace'], r['sigv4'], r['endpointPrefix']} | names_of[r['id']] for r in rows}

BC = {}
# ---- A. md の operation 節
md_items = []   # (prefix, op, sdk or None, set(actions))
for sec in re.split(r'^### Actions, resources, and condition keys for ', text, flags=re.M)[1:]:
    pm = re.search(r'\(service prefix: `([^`]+)`\)', sec)
    if not pm:
        continue
    for sub in re.split(r'^#### ', sec, flags=re.M)[1:]:
        if not sub.startswith('API operations defined'):
            continue
        for it in re.split(r'^(?=- \*\*\s)', sub, flags=re.M):
            mm = re.match(r'^- \*\*\s+(\S+)\s+\*\*', it)
            if not mm:
                continue
            sdk = re.findall(r'^  - \*\*SDK client:\*\*\s*(\S+)', it, re.M)
            acts = set(re.findall(r'\*\*IAM action:\*\*\s+\[([^\]]+)\]', it))
            md_items.append((pm.group(1), mm.group(1), sdk, acts))
out['md_op_items'] = len(md_items)
mdauth = collections.defaultdict(set)
for p, op, sdk, acts in md_items:
    if sdk:
        out['md_items_with_sdk_client'] += 1
        targets = [mid for mid in mops if names_of[mid] & set(sdk) and op in mops[mid]]
    else:
        targets = [mid for mid in mops if p in keys_of[mid] and op in mops[mid]]
    if len(targets) == 1:
        out['md_items_resolved_unique'] += 1
    elif not targets:
        out['md_items_unresolved'] += 1; continue
    else:
        out['md_items_resolved_multi'] += 1
    for mid in targets:
        mdauth[(mid, op)] |= acts
for r in rows:
    mid = r['id']
    for op in mops[mid]:
        js = set().union(*[jauth.get((bn, op), set()) for bn in names_of[mid]]) if names_of[mid] else set()
        ms = mdauth.get((mid, op), set())
        out['ops_total'] += 1
        out['json_listed'] += bool(js)
        out['md_listed'] += bool(ms)
        if js and ms:
            out['both_listed'] += 1
            out['both_identical' if js == ms else 'both_differ'] += 1
        elif js:
            out['json_only_listed'] += 1
        elif ms:
            out['md_only_listed'] += 1
        # B. boto3
        meths = set().union(*[jmeth.get((bn, op), set()) for bn in names_of[mid]]) if names_of[mid] else set()
        in_bc = False
        for bn in names_of[mid]:
            d = os.path.join(bc_data, bn)
            if not os.path.isdir(d):
                continue
            if bn not in BC:
                v = sorted(os.listdir(d))
                ops = set()
                for ver in v:
                    p_ = os.path.join(d, ver, 'service-2.json.gz')
                    if os.path.exists(p_):
                        ops = set(json.load(gzip.open(p_, 'rt', encoding='utf-8'))['operations'])
                BC[bn] = ops
            if op in BC[bn]:
                in_bc = True
        out['boto_in_botocore'] += in_bc
        if in_bc and meths:
            out['boto_both'] += 1
            out['boto_xform_eq_json' if meths == {xform(op, '_')} else 'boto_xform_ne_json'] += 1
        elif meths and not in_bc:
            out['boto_json_only'] += 1
        elif in_bc and not meths:
            out['boto_botocore_only'] += 1
print('A/B', dict(out))

# ---- A の内訳（JSON にだけある対応・食い違い・解決できない md 項目）
lost = collections.Counter(); diff_ex = []
md_ops_by_prefix = collections.defaultdict(set)
for p, op, sdk, acts in md_items:
    md_ops_by_prefix[p].add(op)
for r in rows:
    mid = r['id']
    for op in mops[mid]:
        js = set().union(*[jauth.get((bn, op), set()) for bn in names_of[mid]]) if names_of[mid] else set()
        ms = mdauth.get((mid, op), set())
        if js and not ms:
            pref = {a.split(':')[0] for a in js}
            if not any(p in md_ops_by_prefix for p in pref):
                lost['prefix_has_no_md_operation_section'] += 1
            elif not any(op in md_ops_by_prefix[p] for p in pref):
                lost['op_absent_from_md_section'] += 1
            else:
                lost['md_item_unresolved_to_model'] += 1
            if len(diff_ex) < 6:
                diff_ex.append(('lost', mid, op, sorted(js)[:3]))
        elif js and ms and js != ms:
            diff_ex.append(('differ', mid, op, sorted(js - ms)[:3], sorted(ms - js)[:3]))
print('A lost breakdown', dict(lost))
for d in diff_ex:
    print('  ', d)
unres = [(p, op, sdk) for p, op, sdk, acts in md_items
         if not [mid for mid in mops if ((names_of[mid] & set(sdk)) if sdk else (p in keys_of[mid])) and op in mops[mid]]]
print('A unresolved md items', len(unres), collections.Counter(p for p, _, _ in unres).most_common(8), unres[:4])
nb = [(r['id'], op) for r in rows for op in mops[r['id']]
      if not any(os.path.isdir(os.path.join(bc_data, bn)) and op in BC.get(bn, set()) for bn in names_of[r['id']])]
print('B not in botocore', len(nb), collections.Counter(m for m, _ in nb).most_common(8))

# ---- A2: 解決できない md 項目を「その operation 名を持つモデルが 1 つだけ」なら割り当てる変種（JSON 不使用）
md2 = collections.defaultdict(set, {k: set(v) for k, v in mdauth.items()})
c2 = collections.Counter()
for p, op, sdk, acts in md_items:
    t = [mid for mid in mops if ((names_of[mid] & set(sdk)) if sdk else (p in keys_of[mid])) and op in mops[mid]]
    if t:
        continue
    t = [mid for mid in mops if op in mops[mid]]
    c2['unique' if len(t) == 1 else ('none' if not t else 'ambiguous')] += 1
    if len(t) == 1:
        md2[(t[0], op)] |= acts
ok = same = 0
for r in rows:
    for op in mops[r['id']]:
        js = set().union(*[jauth.get((bn, op), set()) for bn in names_of[r['id']]]) if names_of[r['id']] else set()
        ms = md2.get((r['id'], op), set())
        ok += bool(js and ms); same += bool(js and ms and js == ms)
print('A2 unresolved items', dict(c2), '| both_listed', ok, 'identical', same)
