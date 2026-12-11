#!/usr/bin/env python3
"""全 operation の smithy.api#examples を 1 例 1 fence で載せた場合の増分を測る（追加計測 2026-12-01、生成器は変えない）。
使い方: python3 -I measure_examples.py <api-models-aws dir> <after-3 root>
1 例のブロック = 前置き 1 行（gen_ops.py と同じ書式）+ 空行 + ```json + 本文（モデルの連続行）+ ``` + 空行。
現状ページに出ている例（after-3 の「Example from the model」fence）は差し引く。
秘密情報ゲート（secret_gate.scan_line）が要確認とする例は「載せられない」として別に数える。"""
import sys, os, re, json, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_ops import Model, cell
from service_map import M
import secret_gate
models, out = sys.argv[1:3]
rows = {r['id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t')}
TRIAL = {'sts', 'lambda-web', 'dynamodb-streams', 's3-control'}
agg = collections.defaultdict(lambda: collections.Counter())
for sid, r in rows.items():
    m = Model(os.path.join(models, r['file']))
    grp = ['all', 'OUT' if M.get(sid) == 'OUT' else 'skills'] + (['trial:' + sid] if sid in TRIAL else [])
    for osid in m.ops:
        sp = m.example_spans(osid)
        if not sp:
            continue
        for g in grp:
            agg[g]['ops'] += 1
        nm = osid.split('#')[1]
        for a, b in sp:
            body = m.excerpt(a, b)
            ttl = next((re.match(r'^ {12}"title": (".*?"),?$', l).group(1) for l in body if re.match(r'^ {12}"title": ', l)), '""')
            blk = [f'Example from the model (`smithy.api#examples` of `{nm}`, lines {a}-{b} of the model file, '
                   f'verbatim): {cell(json.loads(ttl))}', '', '```json'] + body + ['```', '']
            ok = all(o for l in body for _, o in secret_gate.scan_line(l))
            for g in grp:
                c = agg[g]
                c['examples'] += 1
                c['lines'] += len(blk); c['bytes'] += len(('\n'.join(blk) + '\n').encode())
                if not ok:
                    c['gate_review'] += 1; c['gate_lines'] += len(blk); c['gate_bytes'] += len(('\n'.join(blk) + '\n').encode())
                if len(body) > 60:
                    c['over60'] += 1
# 現状表示している例 fence（after-3）
shown = collections.defaultdict(collections.Counter)
for p in glob.glob(os.path.join(out, '**', 'operations-*.md'), recursive=True):
    L = open(p, encoding='utf-8').read().split('\n')
    sid = p.split('/references/api/')[1].split('/')[0]
    grp = ['all', 'OUT' if '/OUT/' in p else 'skills'] + (['trial:' + sid] if sid in TRIAL else [])
    for i, l in enumerate(L):
        if l.startswith('Example from the model ('):
            j = L.index('```', i + 3)
            n = j - i + 2
            b = len(('\n'.join(L[i:j + 2]) + '\n').encode())
            for g in grp:
                shown[g]['blocks'] += 1; shown[g]['lines'] += n; shown[g]['bytes'] += b
# 生成済みページの総量
tot = collections.defaultdict(collections.Counter)
for p in glob.glob(os.path.join(out, '**', '*.md'), recursive=True):
    t = open(p, encoding='utf-8').read()
    grp = ['all', 'OUT' if '/OUT/' in p else 'skills']
    if '/references/api/' in p:
        sid = p.split('/references/api/')[1].split('/')[0]
        if sid in TRIAL:
            grp.append('trial:' + sid)
    for g in grp:
        tot[g]['lines'] += t.count('\n'); tot[g]['bytes'] += len(t.encode())
for g in sorted(agg):
    c, s, t = agg[g], shown[g], tot[g]
    add_l = c['lines'] - s['lines']; add_b = c['bytes'] - s['bytes']
    print(f"{g}: ops_with_examples {c['ops']} examples {c['examples']} (over60 {c['over60']}, gate_review {c['gate_review']}) | "
          f"all-examples {c['lines']} lines {c['bytes']//1024} KB | shown now {s['blocks']} blocks {s['lines']} lines {s['bytes']//1024} KB | "
          f"increase {add_l} lines {add_b//1024} KB (gate-passing only: {add_l - c['gate_lines']} lines {(add_b - c['gate_bytes'])//1024} KB) | "
          f"current pages {t['lines']} lines {t['bytes']//1024} KB")
