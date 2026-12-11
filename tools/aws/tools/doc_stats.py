#!/usr/bin/env python3
"""モデルのドキュメント文字列・trait の癖を数える（phase0-B.md 2 章の表の根拠）。ネットワークに出ない。
使い方: python3 -I doc_stats.py <api-models-aws dir>
- operation 形状の総数と、gen_ops.Model の到達可能 operation の数の差（到達不能の operation）
- HTML を含む smithy.api#documentation の件数、メンバー総数と @required / deprecated の件数、
  deprecated / examples を持つ到達可能 operation の件数、pattern に制御文字を含む件数"""
import sys, os, re, glob, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ops import Model

c = collections.Counter()
unreach = collections.Counter()
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'models', '*', 'service', '*', '*.json'))):
    m = Model(f)
    reach = set(m.ops)
    for k, v in m.sh.items():
        t = v.get('traits', {})
        d = t.get('smithy.api#documentation')
        if d is not None:
            c['documentation'] += 1
            c['documentation_html'] += bool(re.search(r'<[a-zA-Z][^>]*>', d))
        if 'smithy.api#pattern' in t and re.search(r'[\t\n\r]', t['smithy.api#pattern']):
            c['pattern_with_control_char'] += 1
        if v['type'] == 'operation':
            c['operation_shapes'] += 1
            if k not in reach:
                unreach[f.split(os.sep)[-4]] += 1
            else:
                c['ops_deprecated'] += 'smithy.api#deprecated' in t
                c['ops_examples'] += bool(t.get('smithy.api#examples'))
        for mem in (v.get('members') or {}).values():
            if not isinstance(mem, dict):
                continue
            mt = mem.get('traits', {})
            c['members'] += 1
            c['members_required'] += 'smithy.api#required' in mt
            c['members_deprecated'] += 'smithy.api#deprecated' in mt
    c['reachable_ops'] += len(reach)
print(dict(c))
print('unreachable operation shapes by model', dict(unreach))
