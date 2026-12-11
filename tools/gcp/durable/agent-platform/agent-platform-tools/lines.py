"""Usage: python3 -I lines.py <union-class.tsv> -> プロダクト × 群（core / copy / modelcard / connector）の候補数・取得 twin 数・twin 行数（TSV）。
twin は cand-twin/・extra-out/・depr-out/（common.SRCS）。COUNT_ONLY（dialogflow/・retail/・mcp/）は取得していないので取得 0。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prods import PRODS, prod
from common import n, p2f, SRCS
from collections import defaultdict
G = ("core", "copy", "modelcard", "connector")
r = defaultdict(lambda: [0, 0, 0])
for l in open(sys.argv[1]):
    g, p = l.rstrip("\n").split("\t")
    if g not in G: continue
    k = (prod(p), g); r[k][0] += 1
    f = next((os.path.join(d, p2f(p)) for d in SRCS if os.path.isfile(os.path.join(d, p2f(p)))), None)
    if f: r[k][1] += 1; r[k][2] += n(f)
print("product\tskill\tgroup\tcandidates\tfetched\tlines")
for _, name, sk, _ in PRODS:
    for g in G:
        if (name, g) in r: print(name, sk, g, *r[(name, g)], sep="\t")
