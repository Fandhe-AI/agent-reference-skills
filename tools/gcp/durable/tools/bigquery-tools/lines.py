"""Usage: python3 -I lines.py <union-class.tsv> -> プロダクト × 群（core / copy / connector / provider / eventlist）の候補数・取得 twin 数・twin 行数（TSV）。
twin は cand-twin/・extra-out/・depr-out/・ref-out/（SQL・CLI・INFORMATION_SCHEMA のリファレンス 268 件、プール外で行数を数えるためだけに取得）。depr-out（2 件、union では versioned）は union-class.tsv の core に無いので数えない（selection で別に数える）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prods import PRODS, prod
from common import n, p2f
H = os.path.dirname(os.path.abspath(__file__))
from collections import defaultdict
r = defaultdict(lambda: [0, 0, 0])
for l in open(sys.argv[1]):
    g, p = l.rstrip("\n").split("\t")
    if g not in ("core", "copy", "sqlref", "cliref", "isref"): continue
    k = (prod(p), g); r[k][0] += 1
    f = next((os.path.join(H, d, p2f(p)) for d in ("cand-twin", "extra-out", "depr-out", "ref-out") if os.path.isfile(os.path.join(H, d, p2f(p)))), None)
    if f: r[k][1] += 1; r[k][2] += n(f)
print("product\tskill\tgroup\tcandidates\tfetched\tlines")
for _, name, sk, _ in PRODS:
    for g in ("core", "copy", "sqlref", "cliref", "isref"):
        if (name, g) in r: print(name, sk, g, *r[(name, g)], sep="\t")
