"""usage: python3 -I vpair.py <twin-dir> <inv.tsv> -> BTP / on-prem の同名ページの行集合 jaccard・包含率・union"""
import sys, csv, os
TW, INV = sys.argv[1:3]
rows = [r["path"] for r in csv.DictReader(open(INV), delimiter="\t")]
B = "sap/docs/abap-sdk/btp/latest"; O = "sap/docs/abap-sdk/on-premises-or-any-cloud/latest"
def L(p): return open(os.path.join(TW, p.replace("/", "__") + ".md"), encoding="utf-8").read()
for p in rows:
    if not p.startswith(B): continue
    q = O + p[len(B):]
    if q not in rows: print("btp-only", p); continue
    a, b = L(p), L(q); sa = set(x.strip() for x in a.split("\n") if x.strip()); sb = set(x.strip() for x in b.split("\n") if x.strip())
    j = len(sa & sb) / max(1, len(sa | sb)); inc = len(sa & sb) / max(1, min(len(sa), len(sb)))
    ub = sum(1 for x in a.split("\n") if x.strip() and x.strip() not in sb)
    print(f"{j:.2f}\t{inc:.2f}\t{a.count(chr(10))}\t{b.count(chr(10))}\tunion~{b.count(chr(10))+ub}\t{p[len(B):] or '/'}")
