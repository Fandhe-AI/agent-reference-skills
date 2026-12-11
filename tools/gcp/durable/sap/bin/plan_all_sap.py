"""手書き（hand）をカテゴリ単位で 1 PR ~4500 行 / 340KB に詰め、機械生成の計画（pr_plan.py の出力）を後ろに連結する。
使い方: python3 -I plan_all.py <skill> <hand root> <genplan.json> <out.json>
SKILL.md は最初の PR に入れる（部分版は refresh_pr / make_pr が差し替える）。"""
import json, os, sys
sk, hand, genp, out = sys.argv[1:5]
MAX, MAXB = 4500, 320000  # SAP: diff の 340KB 上限に + 行頭と見出しの分の余裕を見る
base = os.path.join(hand, sk)
def lines(p): return sum(1 for _ in open(p, encoding='utf-8'))
units = [['SKILL.md']]
refs = os.path.join(base, 'references')
for c in sorted(os.listdir(refs)):
    d = os.path.join(refs, c)
    fs = sorted(f for f in os.listdir(d) if f.endswith('.md'))
    fs = [f for f in fs if f != 'README.md'] + ['README.md']
    units.append([f'references/{c}/{f}' for f in fs])
chunks, cur, nl, nb = [], [], 0, 0
for u in units:
    ul = sum(lines(os.path.join(base, f)) for f in u); ub = sum(os.path.getsize(os.path.join(base, f)) for f in u)
    if cur and (nl + ul > MAX or nb + ub > MAXB):
        chunks.append((cur, nl, nb)); cur, nl, nb = [], 0, 0
    cur += u; nl += ul; nb += ub
if cur: chunks.append((cur, nl, nb))
plan = [{'idx': i + 1, 'lines': l, 'bytes': b, 'root': '_/tools/gcp/hand', 'files': fs} for i, (fs, l, b) in enumerate(chunks)]
g = json.load(open(genp)); k = len(plan)
for e in g:
    e = dict(e); e['idx'] += k; e['root'] = '_/tools/gcp/out'; plan.append(e)
json.dump(plan, open(out, 'w'), ensure_ascii=False, indent=1)
print('hand PRs', k, [(p['lines'], p['bytes'] // 1000) for p in plan[:k]], 'total', len(plan))
