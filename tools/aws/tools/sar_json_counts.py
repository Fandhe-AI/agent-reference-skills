#!/usr/bin/env python3
"""SAR JSON にあって公開物（SAR Markdown + api-models-aws + botocore）に載らないものを、件数だけ数える（2026-12-01）。

ユーザー決定 6: SAR JSON は手元の照合だけに使う。失う分は各ページの Notes に件数で書く。
このスクリプトだけが SAR JSON を読む。出力 TSV は件数と、その件数の置き場所を決めるキー（name 列: SAR の prefix 名か
model id）だけで、action・リソース型・condition key の名前や値、URL は書かない（生成器は TSV だけを読む）。name 列の prefix 名は、
SAR Markdown かモデルにある名前と一致するときだけ公開ページに出す（gen_iam.py は Markdown にある prefix のページだけを作り、
gen_ops.py は md に節が無い prefix の名前を、モデル自身の arnNamespace / sigv4 / endpointPrefix と同じときだけ出す）。
boto3 名の無いモデル（3 件）は JSON の operation を引けないので照合していない（gen_ops.py は Notes に "not compared" と書く）。

使い方: python3 -I sar_json_counts.py <api-models-aws dir> <sar json dir> <sar full.md> <botocore data dir> <out tsv>
出力 TSV の列: scope (prefix | model | prefix-no-md) / name / metric / count
  prefix       json_only_actions        JSON にあり md の action 一覧に無い action
               action_resource_pairs    JSON の action × リソース型のうち md のその action に無い組
               resource_types           JSON にあり md のリソース型表に無いもの
               condition_keys           JSON にあり md の condition key 表に無いもの
  prefix-no-md json_only_actions        md に節が無い prefix（ページが無い）の action 数
  model        opmap_json_only          JSON に AuthorizedActions があり、md の対応が無い operation
               opmap_differ             両方にあるが action の集合が異なる operation（md の方を載せる）
標準出力に合計と、md の対応のうち JSON に無いもの・複数モデル割り当ての照合結果を出す。"""
import sys, os, json, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_ops import Model, boto_for  # noqa: E402
from md_ops import load_md, opmap  # noqa: E402

models, sar_dir, full, bc_data, out_tsv = sys.argv[1:6]
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
md = load_md(full)
mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(models, r['file'])).ops} for r in rows}
boto_of = {r['id']: boto_for(r, None) for r in rows}
auth, pref, stat = opmap(md, rows, mops, boto_of)
print('md opitems', dict(stat))

W = []
tot = collections.Counter()
J = {}
for f in sorted(glob.glob(os.path.join(sar_dir, '*.json'))):
    j = json.load(open(f, encoding='utf-8'))
    J[j['Name']] = j
for p, j in sorted(J.items()):
    if p not in md:
        n = len(j['Actions'])
        W.append(('prefix-no-md', p, 'json_only_actions', n)); tot['prefix_no_md_actions'] += n; tot['prefix_no_md'] += 1
        continue
    m = md[p]
    ja = {a['Name']: a for a in j['Actions']}
    c = collections.Counter()
    for an, a in ja.items():
        if an not in m['actions']:
            c['json_only_actions'] += 1
            continue
        mr = {x.rstrip('*') for x in m['actions'][an]['resource_list']}
        for r in a.get('Resources', []):
            if r['Name'] not in mr:
                c['action_resource_pairs'] += 1
    for r in j.get('Resources', []):
        if r['Name'] not in m['resources']:
            c['resource_types'] += 1
    for k in j.get('ConditionKeys', []):
        if k['Name'] not in m['condkeys']:
            c['condition_keys'] += 1
    for k, v in sorted(c.items()):
        W.append(('prefix', p, k, v)); tot[k] += v

# operation → action（JSON の SDK 名 × operation 名で引く。measure_sar_md.py と同じ）
jauth = {}
for j in J.values():
    for o in j.get('Operations', []):
        for s in o.get('SDK', []):
            jauth.setdefault((s['Name'], o['Name']), set()).update(f"{a['Service']}:{a['Name']}" for a in o.get('AuthorizedActions', []))
cm = collections.Counter()
for r in rows:
    mid = r['id']
    c = collections.Counter()
    for op in mops[mid]:
        js = set().union(*[jauth.get((bn, op), set()) for bn in boto_of[mid]]) if boto_of[mid] else set()
        ms = set(auth.get((mid, op), []))
        if js and not ms:
            c['opmap_json_only'] += 1
        elif js and ms and js != ms:
            c['opmap_differ'] += 1
        elif ms and not js:
            cm['md_only_mapping'] += 1
        if js and ms and js == ms:
            cm['identical'] += 1
        cm['ops'] += 1
    for k, v in sorted(c.items()):
        W.append(('model', mid, k, v)); tot[k] += v
print('opmap vs json', dict(cm))
with open(out_tsv, 'w', encoding='utf-8') as w:
    w.write('scope\tname\tmetric\tcount\n')
    for s, n, k, v in W:
        w.write(f'{s}\t{n}\t{k}\t{v}\n')
print('totals', dict(sorted(tot.items())), 'rows', len(W))
