"""Usage: python3 -I view.py <union-class.tsv> [groups] -> TSV（group family raw eff title path）。eff は selfcheck._eff と同じ判定で C++ / C# / Go / Java / PHP / Ruby タブを除いた行数。"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import n, p2f, SRCS
from prods import family
G = set((sys.argv[2] if len(sys.argv) > 2 else "core").split(","))
L = re.compile(r"^(#{2,4}) (C\+\+|C#|Go|Java|PHP|Ruby)\s*$"); H = re.compile(r"^(#{1,6}) ")
def eff(f):
    o = 0; lv = None
    for l in open(f, encoding="utf-8"):
        m = L.match(l); h = H.match(l)
        if m: lv = len(m.group(1)); o += 1; continue
        if h and lv is not None and len(h.group(1)) <= lv: lv = None
        if lv is not None: o += 1
    return n(f) - o
for l in open(sys.argv[1]):
    g, p = l.rstrip("\n").split("\t")
    if g not in G: continue
    f = next((os.path.join(d, p2f(p)) for d in SRCS if os.path.isfile(os.path.join(d, p2f(p)))), None)
    if not f: print(g, family(p), "-", "-", "(not fetched)", p, sep="\t"); continue
    t = next((x[2:].strip() for x in open(f, encoding="utf-8") if x.startswith("# ")), "")
    print(g, family(p), n(f), eff(f), t[:90], p, sep="\t")
