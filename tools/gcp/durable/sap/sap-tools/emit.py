"""usage: python3 -I emit.py <sel.tsv> <unsel.tsv> <out dir = durable/sap> -> sap-scopes/<category>.txt・sap-guides-<skill>.txt・sap-unselected.tsv"""
import sys, csv, os
SEL, UNS, OUT = sys.argv[1:4]
rows = list(csv.DictReader(open(SEL), delimiter="\t")); TW = os.path.join(OUT, "sap-twin")
sc = {}
for r in rows:
    f = os.path.join(TW, r["path"].replace("/", "__") + ".md"); assert os.path.isfile(f), f
    line = f"{f}\t{r['skill']}" + (f"\tmerge:{r['merge']}" if r["merge"] else "")
    sc.setdefault(r["category"], []).append(line)
for c, ls in sc.items(): open(os.path.join(OUT, "sap-scopes", c + ".txt"), "w").write("\n".join(ls) + "\n")
for sk in ("gcp-sap", "gcp-sap-apps"):
    open(os.path.join(OUT, f"sap-guides-{sk}.txt"), "w").write("\n".join(sorted(r["path"] for r in rows if r["skill"] == sk)) + "\n")
u = list(csv.DictReader(open(UNS), delimiter="\t"))
with open(os.path.join(OUT, "sap-unselected.tsv"), "w") as o:
    o.write("path\treason\n")
    for r in sorted(u, key=lambda r: r["path"]): o.write(f"{r['path']}\t{r['reason']}\n")
print("scopes", len(sc), "selected", len(rows), "unselected", len(u))
