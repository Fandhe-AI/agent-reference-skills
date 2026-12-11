"""Usage: python3 -I eff.py <cand-view.tsv> -> cand-view に実質行数（selfcheck._eff と同じ判定で C++ / C# / Go / Java / PHP / Ruby タブを除く）を足した TSV（skill raw eff path）。"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import p2f, SRCS
L = re.compile(r"^(#{2,4}) (C\+\+|C#|Go|Java|PHP|Ruby)\s*$"); H = re.compile(r"^(#{1,6}) ")
def eff(p):
    o = 0; lv = None; t = 0
    for l in open(p, encoding="utf-8"):
        t += 1; m = L.match(l); h = H.match(l)
        if m: lv = len(m.group(1)); o += 1; continue
        if h and lv is not None and len(h.group(1)) <= lv: lv = None
        if lv is not None: o += 1
    return t - o
for l in open(sys.argv[1]):
    sk, raw, p = l.split("\t")[:3]
    f = next(os.path.join(d, p2f(p)) for d in SRCS if os.path.isfile(os.path.join(d, p2f(p))))
    print(sk, raw, eff(f), p, sep="\t")
