#!/usr/bin/env python3
"""（$G/plan_all.py の写し。--max-bytes を手書き部分と pr_plan.py の両方に効かせる）手書き部分（ガイド・samples・scripts・SKILL.md）+ 機械生成部分を 1 つの PR プランにする。
使い方: plan_all.py <skill> <gen_root> [--max 4500] > plan.json   （リポジトリルートで実行。手書き部分は skills/<skill>/ の作業ツリー）"""
import sys, os, json
skill, gen = sys.argv[1], sys.argv[2]
MAX = int(sys.argv[sys.argv.index('--max')+1]) if '--max' in sys.argv else 4500
# 手書き部分の置き場所。PR ブランチの checkout で未追跡ファイルと衝突しないよう skills/ の外へ退避して指定できる
HAND = sys.argv[sys.argv.index('--hand')+1] if '--hand' in sys.argv else 'skills'
def lines(p): return sum(1 for _ in open(p, encoding='utf-8'))
base = os.path.join(HAND, skill)
GEN_CATS = {'gcloud', 'commands', 'rest', 'rest-schemas', 'iam'}  # commands は gcp-cli の gcloud 横断グループ
units = []  # (name, [relfiles], root)
def walk_dir(d):
    out = []
    for r, _, fs in os.walk(d):
        for f in fs: out.append(os.path.join(r, f))
    return sorted(out)
refs = os.path.join(base, 'references')
for cat in sorted(os.listdir(refs)):
    if cat in GEN_CATS: continue
    cp = os.path.join(refs, cat)
    for n in sorted(os.listdir(cp)):
        p = os.path.join(cp, n)
        if os.path.isdir(p): units.append((f'{cat}/{n}', [os.path.relpath(f, base) for f in walk_dir(p)], HAND))
        else: units.append((f'{cat}/{n}', [os.path.relpath(p, base)], HAND))
for d in ('samples', 'scripts'):
    if os.path.isdir(os.path.join(base, d)): units.append((d, [os.path.relpath(f, base) for f in walk_dir(os.path.join(base, d))], HAND))
first = [('SKILL.md', ['SKILL.md'], HAND)]
def cnt(root, fs): return sum(lines(os.path.join(root, skill, f)) for f in fs)
plan = []
def add(files, root): plan.append({'idx': len(plan)+1, 'lines': cnt(root, files), 'files': files, 'root': root})
MAXB = int(sys.argv[sys.argv.index('--max-bytes')+1]) if '--max-bytes' in sys.argv else 340000  # 写し: 上限バイトを引数で指定
def nbytes(root, fs): return sum(os.path.getsize(os.path.join(root, skill, f)) for f in fs)
# 手書き部分はカテゴリ単位で詰める（カテゴリが PR をまたぐと README 索引・Related が PR head で切れる）。
# 1 カテゴリが単独で上限を超える場合だけ、そのカテゴリをページ単位で分ける
cats = []
for name, fs, root in units:
    c = name.split('/')[0]
    if cats and cats[-1][0] == c: cats[-1][1].extend(fs)
    else: cats.append((c, list(fs)))
cur = list(first[0][1]); n, b = cnt(HAND, cur), nbytes(HAND, cur)
def flush():
    global cur, n, b
    if cur: add(cur, HAND)
    cur, n, b = [], 0, 0
for c, fs in cats:
    sz, bz = cnt(HAND, fs), nbytes(HAND, fs)
    if sz <= MAX and bz <= MAXB:
        if cur and (n + sz > MAX or b + bz > MAXB): flush()
        cur += fs; n += sz; b += bz
        continue
    flush()
    for f in fs:
        fz, fb = cnt(HAND, [f]), nbytes(HAND, [f])
        if cur and (n + fz > MAX or b + fb > MAXB): flush()
        cur.append(f); n += fz; b += fb
    flush()
if cur: add(cur, HAND)
# 機械生成部分
sub = os.popen(f'python3 -I _/tools/gcp/pr_plan.py {gen} {skill} --max {MAX} --max-bytes {MAXB} 2>/dev/null').read()
for e in json.loads(sub): plan.append({'idx': len(plan)+1, 'lines': e['lines'], 'files': e['files'], 'root': gen})
json.dump(plan, sys.stdout, ensure_ascii=False)
print(f'{len(plan)} PRs: {[e["lines"] for e in plan]}', file=sys.stderr)
