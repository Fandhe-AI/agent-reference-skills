#!/usr/bin/env python3
"""GCP の実績（GitHub の merged PR）から AWS の規模・PR 数・ラウンド・期間を見積もる（Phase 0-5 / brief B の 6）。
使い方: python3 -I estimate.py <A dir> <gcp skills root (= $R/skills)> [<gen_ops page 出力の references/api（全 452 件）>]
入力（すべて $A 配下）:
  data/gh/gcp_rows.json … gcp-* の merged PR（タイトル検索 726 件 ∪ skills/gcp-* を変更した PR）。kind は変更ファイルの
                          skills/gcp-*/ 配下のうち機械生成ディレクトリ（gcloud / rest / rest-schemas / iam / commands /
                          sql-ref 等）の割合で machine(≥80%) / hand(≤20%) / mixed / other に分類
  data/gh/sample.txt, data/gh/pr_<n>.json … 無作為抽出 30 件（hand 15 / machine 15、seed 20261201）の reviews / reviewThreads
  measure_full.tsv / measure_short.tsv / iam_measure.tsv / assign.tsv … gen_ops / gen_iam の全件測定と割り当て
定義:
  ラウンド = その PR に付いた codex レビュー（author = github-actions の review）の件数。push のたびに codex が 1 回走る。
  指摘 = bot が開いた review thread の件数。
上限: 1 PR ≤ 4,500 行かつ ≤ 340KB（GCP の分割 PR 運用）。"""
import sys, os, re, json, csv, glob, statistics as st, collections, datetime as dt

A, GSK = sys.argv[1], sys.argv[2]
rows = json.load(open(os.path.join(A, 'data/gh/gcp_rows.json'), encoding='utf-8'))
P = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
k = collections.Counter(r['kind'] for r in rows)
first, last = min(P(r['c']) for r in rows), max(P(r['m']) for r in rows)
days = (last - first).total_seconds() / 86400
print(f'[GCP] merged PRs {len(rows)} {dict(k)} span {first:%Y-%m-%d %H:%M} .. {last:%Y-%m-%d %H:%M} = {days:.1f} days '
      f'-> {len(rows) / days:.1f} PRs/day')
add = {}
for kind in ('hand', 'machine', 'mixed'):
    a = [r['add'] for r in rows if r['kind'] == kind]
    add[kind] = st.mean(a)
    print(f'[GCP] {kind}: PRs {len(a)} additions sum {sum(a)} mean {st.mean(a):.0f} median {st.median(a):.0f} max {max(a)}')
# 現在の gcp-* の内容量（手書き / 機械生成）
MACH = re.compile(r'references/(gcloud|rest|rest-schemas|iam|commands|sql-ref|googlesql|bq|dataform)(/|$)')
hl = ml = hb = mb = 0
per_hand = []
for d in sorted(glob.glob(os.path.join(GSK, 'gcp-*'))):
    h = 0
    for p in glob.glob(os.path.join(d, '**', '*.md'), recursive=True):
        n = sum(1 for _ in open(p, encoding='utf-8'))
        if MACH.search(os.path.relpath(p, d)):
            ml += n; mb += os.path.getsize(p)
        else:
            hl += n; hb += os.path.getsize(p); h += n
    per_hand.append(h)
nsk = len(per_hand)
print(f'[GCP] skills {nsk} content hand {hl} lines {hb / 1e6:.1f}MB, machine {ml} lines {mb / 1e6:.1f}MB; '
      f'hand lines/skill median {st.median(per_hand):.0f} mean {st.mean(per_hand):.0f}; machine bytes/line {mb / ml:.1f}')
# ラウンド（抽出 30 件）
R = collections.defaultdict(list)
T = collections.defaultdict(list)
for line in open(os.path.join(A, 'data/gh/sample.txt')):
    kind, n = line.split()
    p = json.load(open(os.path.join(A, f'data/gh/pr_{n}.json')))['data']['repository']['pullRequest']
    R[kind].append(sum(1 for r in p['reviews']['nodes'] if r['author'] and r['author']['login'] == 'github-actions'))
    T[kind].append(p['reviewThreads']['totalCount'])
for kind in R:
    print(f'[GCP] sample {kind} n={len(R[kind])} rounds {sorted(R[kind])} median {st.median(R[kind])} mean {st.mean(R[kind]):.2f}'
          f' | threads median {st.median(T[kind])} mean {st.mean(T[kind]):.2f}')
rh, rm = st.median(R['hand']), st.median(R['machine'])
if os.environ.get('ROUNDS') == 'mean':
    # 感度分析: ラウンドを抽出 30 件の平均（裾の重い分布。hand に 66 ラウンドの外れ値）で置く
    rh, rm = st.mean(R['hand']), st.mean(R['machine'])
    print(f'[GCP] ROUNDS=mean -> hand {rh:.2f} machine {rm:.2f}')
# スキル別の PR 数と経過日数（複数スキルにまたがる PR は各スキルに重複計上）
by = collections.defaultdict(list)
for r in rows:
    for sk in r.get('skills', []):
        by[sk].append(r)
npr = {sk: len(v) for sk, v in by.items()}
span = {sk: (max(P(x['m']) for x in v) - min(P(x['c']) for x in v)).total_seconds() / 86400 for sk, v in by.items()}
top = sorted(npr.items(), key=lambda x: -x[1])[:4]
print(f'[GCP] per skill ({len(by)} skills): PRs min {min(npr.values())} median {st.median(npr.values()):.0f} '
      f'max {max(npr.values())} top {top}; days (first created .. last merged) min {min(span.values()):.1f} '
      f'median {st.median(span.values()):.1f} max {max(span.values()):.1f}')
# 生成修正の反映 PR を除いた「投入期間」: そのスキルの PR のうち、そのスキルだけを変更した PR の作成〜merge
own = {sk: [x for x in v if x['skills'] == [sk]] for sk, v in by.items()}
span1 = {sk: (max(P(x['m']) for x in v) - min(P(x['c']) for x in v)).total_seconds() / 86400 for sk, v in own.items() if v}
print(f'[GCP] per skill, single-skill PRs only ({len(span1)} skills): days min {min(span1.values()):.1f} '
      f'median {st.median(span1.values()):.1f} max {max(span1.values()):.1f}')
gcp_round_units = k['hand'] * rh + k['machine'] * rm + k['mixed'] * (rh + rm) / 2
rate = gcp_round_units / days
print(f'[GCP] round-weighted throughput = ({k["hand"]}x{rh} + {k["machine"]}x{rm} + {k["mixed"]}x{(rh + rm) / 2}) / {days:.1f} '
      f'= {rate:.1f} rounds/day')

# ---- AWS ----
asg = {r['name']: r for r in csv.DictReader(open(os.path.join(A, 'assign.tsv'), encoding='utf-8'), delimiter='\t')}
def load(fn, key):
    out = collections.Counter()
    for r in csv.DictReader(open(os.path.join(A, fn), encoding='utf-8'), delimiter='\t'):
        a = asg[r[key]]
        if a['skill'] == 'OUT':
            continue
        out['lines'] += int(r['lines']); out['bytes'] += int(r['bytes'])
        if a['legacy']:
            out['leg_lines'] += int(r['lines']); out['leg_bytes'] += int(r['bytes'])
    return out
ops_f, ops_s, iam = load('measure_full.tsv', 'id'), load('measure_short.tsv', 'id'), load('iam_measure.tsv', 'prefix')
skills = sorted({r['skill'] for r in asg.values() if r['skill'] != 'OUT'})
# モデルを持たないスキル（aws-cli / aws-sdk-* / aws-cdk）と索引を加える
skills_all = sorted(set(skills) | {'aws-services-index', 'aws-cli', 'aws-sdk-js', 'aws-sdk-python', 'aws-sdk-rust', 'aws-cdk'})
guide_lines = len(skills_all) * st.median(per_hand)
guide_bytes = guide_lines * hb / hl
print(f'[AWS] skills {len(skills_all)} (model-owning {len(skills)}); in-scope generated ops+shapes {ops_f["lines"]} lines '
      f'{ops_f["bytes"] / 1e6:.1f}MB (first-sentence {ops_s["bytes"] / 1e6:.1f}MB), iam-actions {iam["lines"]} lines '
      f'{iam["bytes"] / 1e6:.1f}MB, legacy share {ops_f["leg_lines"]} lines {ops_f["leg_bytes"] / 1e6:.1f}MB')
print(f'[AWS] hand guides = {len(skills_all)} skills x GCP median {st.median(per_hand):.0f} = {guide_lines:.0f} lines '
      f'(~{guide_bytes / 1e6:.1f}MB at GCP hand {hb / hl:.1f} B/line)')


def prs(lines, byts, per_pr_lines):
    # 実績の平均 PR 行数で割る。bytes は 340KB 上限 × (実績平均行数 / 4,500) を 1 PR の実効値とする
    eff_bytes = 340_000 * per_pr_lines / 4500
    return max(lines / per_pr_lines, byts / eff_bytes), lines / per_pr_lines, byts / eff_bytes


def scenario(name, gen_l, gen_b, gen_kind):
    gl, gb = guide_lines, guide_bytes
    hp = prs(gl, gb, add['hand'])
    if gen_kind == 'hand':
        mp = prs(gen_l, gen_b, add['hand']); r_gen = rh
    else:
        mp = prs(gen_l, gen_b, add['machine']); r_gen = rm
    total_prs = hp[0] + mp[0]
    rounds = hp[0] * rh + mp[0] * r_gen
    print(f'({name}) guides: max(lines {gl:.0f}/{add["hand"]:.0f}={hp[1]:.0f}, bytes {gb / 1e6:.1f}MB/'
          f'{340 * add["hand"] / 4500:.0f}KB={hp[2]:.0f}) = {hp[0]:.0f} PRs x {rh} rounds')
    print(f'    ops+iam ({gen_kind}): max(lines {gen_l}/{add[gen_kind]:.0f}={mp[1]:.0f}, bytes {gen_b / 1e6:.1f}MB/'
          f'{340 * add[gen_kind] / 4500:.0f}KB={mp[2]:.0f}) = {mp[0]:.0f} PRs x {r_gen} rounds')
    print(f'    total lines {gl + gen_l:.0f}, PRs {total_prs:.1f} (= {hp[0]:.1f} + {mp[0]:.1f}), rounds {rounds:.0f}, '
          f'duration {rounds:.0f}/{rate:.1f} = {rounds / rate:.1f} days at GCP throughput')
    return total_prs, rounds


L_all = ops_f['lines'] + iam['lines']; B_all = ops_f['bytes'] + iam['bytes']
scenario('a: plan as written, operation/IAM tables transcribed by researchers', L_all, B_all, 'hand')
scenario('b: operation/IAM pages machine-generated', L_all, B_all, 'machine')
Lc = ops_s['lines'] - ops_s['leg_lines'] + iam['lines']; Bc = ops_s['bytes'] - ops_s['leg_bytes'] + iam['bytes']
scenario('c: b + first-sentence descriptions + legacy models dropped', Lc, Bc, 'machine')

if len(sys.argv) > 3:
    # 縮退案 d: shapes-N.md を作らず、operation ページ（入れ子の型は名前だけ）+ README + iam-actions にする
    c = collections.Counter()
    for d in os.listdir(sys.argv[3]):
        if asg.get(d, {}).get('skill', 'OUT') == 'OUT':
            continue
        for f in glob.glob(os.path.join(sys.argv[3], d, '*.md')):
            kk = 'shapes' if os.path.basename(f).startswith('shapes-') else 'ops'
            c[kk + '_l'] += sum(1 for _ in open(f, encoding='utf-8')); c[kk + '_b'] += os.path.getsize(f)
    print(f"[AWS] generated in-scope split: operations+README {c['ops_l']} lines {c['ops_b'] / 1e6:.1f}MB, "
          f"shapes {c['shapes_l']} lines {c['shapes_b'] / 1e6:.1f}MB")
    scenario('d: b without shapes pages (nested types by name only)', c['ops_l'] + iam['lines'], c['ops_b'] + iam['bytes'], 'machine')
    w12 = {'aws-iam', 'aws-cloudformation', 'aws-lambda', 'aws-s3', 'aws-dynamodb', 'aws-sam', 'aws-app-integration',
           'aws-apis-graphql', 'aws-containers', 'aws-eks', 'aws-ec2-compute', 'aws-rds-aurora', 'aws-networking',
           'aws-security', 'aws-cognito', 'aws-observability', 'aws-bedrock'}
    c2 = collections.Counter()
    for fn, key in (('measure_full.tsv', 'id'), ('iam_measure.tsv', 'prefix')):
        for r in csv.DictReader(open(os.path.join(A, fn), encoding='utf-8'), delimiter='\t'):
            if asg[r[key]]['skill'] in w12:
                c2['l'] += int(r['lines']); c2['b'] += int(r['bytes'])
    print(f'[AWS] wave 1+2 model-owning skills {len(w12)}: generated {c2["l"]} lines {c2["b"] / 1e6:.1f}MB')

# 補助の数値（phase0-B.md の 1 章・4 章で引用）
ops = {r['id']: int(r['ops']) for r in csv.DictReader(open(os.path.join(A, 'services.tsv'), encoding='utf-8'), delimiter='\t')}
v = sorted(ops.values())
print(f'[AWS] ops per service: min {v[0]} median {st.median(v):.0f} max {v[-1]}; top5 {sorted(ops.items(), key=lambda x: -x[1])[:5]}')
sm = collections.Counter()
for r in csv.DictReader(open(os.path.join(A, 'measure_full.tsv'), encoding='utf-8'), delimiter='\t'):
    if r['id'].startswith('sagemaker'):
        sm['l'] += int(r['lines']); sm['b'] += int(r['bytes']); sm['n'] += 1
print(f"[AWS] sagemaker* models {sm['n']}: {sm['l']} lines {sm['b'] / 1e6:.1f}MB -> "
      f"max({sm['l']}/{add['machine']:.0f}, {sm['b']}/{340_000 * add['machine'] / 4500:.0f}) = "
      f"{max(sm['l'] / add['machine'], sm['b'] / (340_000 * add['machine'] / 4500)):.1f} machine PRs")
