"""Usage: python3 -I famstat.py -> ファミリー別の候補数・取得数・行数・実質行数（言語タブ除外）・fenced code を持たないページ数（cand-fam.tsv も出す）。
cand-view.tsv: path\tlines\teff\tfences\tfamily\tH1"""
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prods import family, prod
from common import pool, p2f, f2p, n
L = re.compile(r"^(#{2,4}) (C\+\+|C#|Go|Java|PHP|Ruby)\s*$"); HH = re.compile(r"^(#{1,6}) ")
def eff(p):
    o = 0; lv = None
    for l in open(p, encoding="utf-8"):
        m = L.match(l); h = HH.match(l)
        if m: lv = len(m.group(1)); o += 1; continue
        if h and lv is not None and len(h.group(1)) <= lv: lv = None
        if lv is not None: o += 1
    return n(p) - o
def fences(p):
    k = 0; inside = False
    for l in open(p, encoding="utf-8"):
        if re.match(r"^\s*(```|~~~)", l):
            if not inside: k += 1
            inside = not inside
    return k
P = pool(); r = collections.defaultdict(lambda: [0, 0, 0, 0])
with open(os.path.dirname(os.path.abspath(__file__)) + "/cand-view.tsv", "w") as o:
    for f, src in sorted(P.items()):
        p = f2p(f); fam = family(p); a, e, fc = n(src), eff(src), fences(src)
        t = next((l[2:].strip() for l in open(src, encoding="utf-8") if l.startswith("# ")), "")
        o.write(f"{p}\t{a}\t{e}\t{fc}\t{fam}\t{t}\n")
        x = r[fam]; x[0] += 1; x[1] += a; x[2] += e; x[3] += (fc == 0)
tot = [0, 0, 0, 0]
for k in sorted(r):
    print(k, *r[k], sep="\t"); tot = [a + b for a, b in zip(tot, r[k])]
print("TOTAL", *tot, sep="\t")
