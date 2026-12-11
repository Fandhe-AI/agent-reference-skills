"""Usage: python3 -I catview.py <union-class.tsv> <stats.tsv> <fam.tsv> -> cand-view.tsv（group family lines fences breadcrumb path）。stats.tsv は stats.py の出力（twin のある候補のみ）。"""
import sys
st = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")}
fm = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[3], encoding="utf-8")}
for l in open(sys.argv[1]):
    g, p = l.rstrip("\n").split("\t")
    s = st.get(p); f = fm.get(p, [p, "OTHER", "-"])
    print(g, f[1], s[1] if s else "-", s[2] if s else "-", f[2], p, sep="\t")
