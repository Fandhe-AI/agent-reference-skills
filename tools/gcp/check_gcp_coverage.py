#!/usr/bin/env python3
"""網羅照合。使い方:
  python -I check_gcp_coverage.py maps   <data_dir>      # 割り当て表の孤児・余剰（gcloud グループ・IAM サービス・Discovery API）
  python -I check_gcp_coverage.py skill  <data_dir> <skills_root> <skill>  # スキル配下の欠落（gcloud コマンド・REST method id・IAM role）
data_dir: groups.tsv, cmds.txt, iam_names.txt, discovery_names.txt, discovery/<api>.<ver>.json, iam_pages/<svc>.md.txt を置く"""
import sys, os, re, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from product_map import P, D, skill_for_api
from group_map import M
mode, data = sys.argv[1], sys.argv[2]
def walk_ids(r, out):
    for m in r.get('methods', {}).values(): out.add(m['id'])
    for s in r.get('resources', {}).values(): walk_ids(s, out)
if mode == 'maps':
    g = [l.split('\t')[0] for l in open(f'{data}/groups.tsv')][1:]
    iam = [l.strip() for l in open(f'{data}/iam_names.txt') if l.strip()]
    api = sorted({l.split('.')[0] for l in open(f'{data}/discovery_names.txt')})
    o1 = [x for x in g if x not in M]; o2 = [x for x in iam if x not in P]; o3 = [x for x in api if not skill_for_api(x)]
    print('gcloud 孤児', o1, '\nIAM 孤児', o2, '\nDiscovery 孤児', o3)
    sys.exit(1 if (o1 or o2 or o3) else 0)
skills_root, skill = sys.argv[3], sys.argv[4]
text = ''
for p in glob.glob(os.path.join(skills_root, skill, '**', '*.md'), recursive=True): text += open(p, encoding='utf-8').read() + '\n'
miss = {'gcloud': [], 'rest': [], 'iam': []}
groups = {g for g, s in M.items() if s == skill}
for l in open(f'{data}/cmds.txt'):
    p = l.split()
    if len(p) > 1 and ((p[2] if p[1] in ('alpha', 'beta') and len(p) > 2 else p[1]) in groups):
        if l.strip() not in text: miss['gcloud'].append(l.strip())
ids = set()
for f in glob.glob(f'{data}/discovery/*.json'):
    if skill_for_api(os.path.basename(f).split('.')[0]) == skill: walk_ids(json.load(open(f)), ids)
miss['rest'] = sorted(i for i in ids if i not in text)
for svc, s in P.items():
    if s != skill or svc == 'jobfunctions': continue  # jobfunctions のページは生成しない（gen_machine.py の gen_iam）
    for r in set(re.findall(r'#### [^|]*?\(`(roles/[A-Za-z0-9_.\-/]+)`\)', open(f'{data}/iam_pages/{svc}.md.txt', encoding='utf-8', errors='replace').read())):
        if r not in text: miss['iam'].append(r)
for k, v in miss.items(): print(f'{k} missing={len(v)}', v[:5])
sys.exit(1 if any(miss.values()) else 0)
