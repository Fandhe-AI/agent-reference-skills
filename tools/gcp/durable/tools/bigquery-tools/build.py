"""Usage: python3 -I build.py <scratch gcp dir> <prefix> -> カテゴリ毎のページ数・行数、MISSING / DUP / 他スキル混入 / 過大・スタブ（dry run）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import pool, cats, n, p2f, skill_of
S, pre = sys.argv[1], sys.argv[2]; allf = pool(); order, res = cats(S, pre)
tot = 0; seen = {}
for c in order:
    s = 0
    for p in res[c]:
        f = allf.get(p2f(p))
        if not f: print("MISSING", c, p); continue
        if p in seen: print("DUP", p, seen[p], c)
        if skill_of(p) != pre: print("WRONG-SKILL", c, p)
        k = n(f)
        if k <= 25 or k > 2570: print("STUB/OVER", c, p, k)
        seen[p] = c; s += k
    tot += s; print(f"{c:36s} {len(res[c]):3d} {s:6d}{'  OVER' if s > 2570 else ''}")
print("categories", len(order), "pages", len(seen), "total", tot)
