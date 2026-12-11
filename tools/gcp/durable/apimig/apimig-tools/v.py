"""Usage: python3 -I v.py <family> [path-regex] -> 候補の簡易一覧（パスの /docs/ 以降・行数・fenced code 数・H1）"""
import re, sys
f = sys.argv[1]; rx = re.compile(sys.argv[2]) if len(sys.argv) > 2 else None
for l in open("cand-view.tsv"):
    p, a, e, fc, fam, t = l.rstrip("\n").split("\t")
    if fam != f or (rx and not rx.search(p)): continue
    s = p.split("/docs/", 1)[-1]
    print(f"{s} {a}{'/'+e if e != a else ''} f{fc} | {t[:55]}")
