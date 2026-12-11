#!/usr/bin/env python3
"""網羅照合（Phase 0-8 / 0-9 の試作。_/tools/gcp/check_gcp_coverage.py の AWS 版）。
使い方:
  python3 -I check_operations.py maps  <services.tsv> <iam_prefix.tsv> <sar json dir>
      割り当て表（service_map.py）の孤児・重複・prefix 衝突（check_assign.py を呼ぶ）
  python3 -I check_operations.py skill <models dir> <sar full.md> <skills_root> <skill> [--only id,id] [--np <not_published.tsv>]
      スキル配下の欠落: 担当モデルの全 operation の見出し（### `Op`）、担当 prefix の全 IAM action（`prefix:Action`）
      2026-12-01 改訂（ユーザー決定 6）: IAM action の期待集合は SAR Markdown（公開物の出典）の action。SAR JSON にだけ
      ある action は --np の件数を別に表示するだけ（欠落には数えない）
  python3 -I check_operations.py index <services.tsv> <skills_root>
      aws-services-index の references/services/<id>.md が全 452 サービス分あるか（索引の網羅）
--only は試作（一部サービスだけ生成したスキル）の照合用。本番では付けない。
operation の集合は gen_ops.Model の到達可能 operation（service.operations + resources の再帰。phase0-B.md の定義）。"""
import sys, os, re, json, glob, csv, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from service_map import M
from gen_ops import Model
from sar_md import parse

HERE = os.path.dirname(os.path.abspath(__file__))


def skill_text(root, skill):
    t = ''
    for p in glob.glob(os.path.join(root, skill, '**', '*.md'), recursive=True):
        t += open(p, encoding='utf-8').read() + '\n'
    return t


def main():
    mode = sys.argv[1]
    if mode == 'maps':
        r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'check_assign.py')] + sys.argv[2:5])
        sys.exit(r.returncode)
    if mode == 'index':
        rows = list(csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'))
        d = os.path.join(sys.argv[3], 'aws-services-index', 'references', 'services')
        miss = [r['id'] for r in rows if not os.path.exists(os.path.join(d, r['id'] + '.md'))]
        print('index pages missing', len(miss), 'of', len(rows), miss[:10])
        sys.exit(1 if miss else 0)
    models, full_md, root, skill = sys.argv[2:6]
    only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
    text = skill_text(root, skill)
    heads = set(re.findall(r'^### `([A-Za-z0-9_]+)`', text, re.M))
    miss_ops, n_ops = [], 0
    for f in sorted(glob.glob(os.path.join(models, 'models', '*', 'service', '*', '*.json'))):
        sid = f.split(os.sep)[-4]
        if M.get(sid) != skill or (only and sid not in only):
            continue
        m = Model(f)
        for op in m.ops:
            n_ops += 1
            name = op.split('#')[-1]
            if name not in heads:
                miss_ops.append(f'{sid}:{name}')
    # IAM: 担当 prefix は check_assign.py が出した assign.tsv（kind=prefix 行）から取る（S の直書き・モデル経由・P_OWNER の解決済み）
    asg = sys.argv[sys.argv.index('--assign') + 1] if '--assign' in sys.argv else os.path.join(HERE, '..', 'assign.tsv')
    owner = {r['name']: r['skill'] for r in csv.DictReader(open(asg, encoding='utf-8'), delimiter='\t') if r['kind'] == 'prefix'}
    # operation ページの「IAM actions:」行にも action 名が出るため、照合は iam-actions ページだけで行う
    itext = ''.join(open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(root, skill, 'references', 'iam-actions', '*.md')))
    # action 名に - を含むものがある（vpc-lattice:AssociateViaAWSService-EventsAndStates。2026-12-01 に追加）
    acts = set(re.findall(r'^\| `([a-z0-9-]+:[A-Za-z0-9_-]+)` \|', itext, re.M))
    miss_iam, n_iam = [], 0
    md = parse(open(full_md, encoding='utf-8').read())
    for p, m in md.items():
        if owner.get(p) != skill or (only and p not in only):
            continue
        for a in m['actions']:
            n_iam += 1
            if f'{p}:{a}' not in acts:
                miss_iam.append(f'{p}:{a}')
    np_ = 0
    if '--np' in sys.argv:
        for r in csv.DictReader(open(sys.argv[sys.argv.index('--np') + 1], encoding='utf-8'), delimiter='\t'):
            if r['metric'] == 'json_only_actions' and owner.get(r['name']) == skill and (not only or r['name'] in only):
                np_ += int(r['count'])
    print(f'{skill}: operations {n_ops} missing={len(miss_ops)} {miss_ops[:5]} | iam actions (SAR Markdown) {n_iam} '
          f'missing={len(miss_iam)} {miss_iam[:5]} | JSON-only actions not published (counted in Notes) {np_}')
    sys.exit(1 if miss_ops or miss_iam else 0)


if __name__ == '__main__':
    main()
