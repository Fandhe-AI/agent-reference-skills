"""Usage: python3 -I catsum.py <categories.txt> <prefix> -> カテゴリ別のページ数・行数（cand-eff.tsv）と、候補外・担当違いのパス。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import skill_of
H = os.path.dirname(os.path.abspath(__file__))
cv = {l.split("\t")[3].strip(): int(l.split("\t")[1]) for l in open(H + "/cand-eff.tsv")}
cat = None; tot = {}; bad = []; seen = set()
for l in open(sys.argv[1]):
    l = l.strip()
    if not l or l.startswith("#"): continue
    if l.startswith("["): cat = l[1:-1]; tot[cat] = [0, 0]; continue
    if l not in cv or skill_of(l) != sys.argv[2] or l in seen: bad.append(l); continue
    seen.add(l); tot[cat][0] += 1; tot[cat][1] += cv[l]
for k, v in tot.items(): print(k, *v, "OVER" if v[1] > 2570 else "")
print(len(tot), "cats", sum(v[0] for v in tot.values()), "pages", sum(v[1] for v in tot.values()), "lines", "bad", bad)
