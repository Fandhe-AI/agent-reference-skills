"""usage: python3 -I budget.py <twin-dir> <sel.tsv> -> カテゴリ別 ページ数 / twin 行（合計）/ 統合後見込み / fence 無し数。
統合後見込み = merge 組ごとに（大きい方の行数 + 小さい方の非空行のうち大きい方に無い行数）、それ以外はそのまま"""
import sys, csv, os
from collections import defaultdict, OrderedDict
TW, SEL = sys.argv[1:3]
def txt(p): return open(os.path.join(TW, p.replace("/", "__") + ".md"), encoding="utf-8").read()
rows = list(csv.DictReader(open(SEL), delimiter="\t"))
cats = OrderedDict()
for r in rows: cats.setdefault((r["skill"], r["category"]), []).append(r)
tot = defaultdict(lambda: [0, 0, 0, 0, 0])
print("skill\tcategory\tpages\tlines\test\tnofence\tmerges")
for (sk, c), rs in cats.items():
    lines = sum(int(r["lines"]) for r in rs); est = 0; groups = defaultdict(list)
    for r in rs:
        if r["merge"]: groups[r["merge"]].append(r["path"])
        else: est += int(r["lines"])
    for g, ps in groups.items():
        ts = sorted((txt(p) for p in ps), key=lambda t: -t.count("\n"))
        a = ts[0]; est += a.count("\n"); sa = set(x.strip() for x in a.split("\n"))
        for b in ts[1:]:
            add = [x.strip() for x in b.split("\n") if x.strip() and x.strip() not in sa]
            est += len(add); sa |= set(add)
    nf = sum(1 for r in rs if r["fences"] == "0")
    t = tot[sk]; t[0] += len(rs); t[1] += lines; t[2] += est; t[3] += nf; t[4] += 1
    print(f"{sk}\t{c}\t{len(rs)}\t{lines}\t{est}\t{nf}\t{','.join(f'{g}({len(p)})' for g, p in groups.items())}")
for sk, t in tot.items(): print(f"TOTAL {sk}: categories {t[4]} pages {t[0]} lines {t[1]} est {t[2]} nofence {t[3]}")
