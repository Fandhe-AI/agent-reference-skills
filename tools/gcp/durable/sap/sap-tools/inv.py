"""usage: python3 -I inv.py <core-prod.tsv> <twin-dir> <out.tsv> -> path / product / nav2 / lines / fences / DM / skill / h2 count"""
import sys, os, re, csv
T, TW, O = sys.argv[1:4]
DM = {"getting-support-diag-info-dmt","dm-templates-for-sap","netweaver-deployment-windows-dm","netweaver-deployment-linux-dm",
 "sap-ase-deployment-windows","sap-ase-deployment-linux","sap-maxdb-deployment-linux","sap-maxdb-deployment-windows",
 "sap-hana-deployment-guide","sap-hana-ha-config-sles","sap-hana-ha-config-rhel","sap-hana-ha-scaleout-config-sles",
 "sap-hana-ha-dm-deployment","sap-hana-ha-scaleout-deployment-guide"}
APPS = ("ABAP SDK", "BigQuery Connector", "Data integration", "Google SecOps")
def fences(s):
    n = 0; inside = False
    for m in re.finditer(r'^[ \t]*(```|~~~)([^\n`]*)$', s, re.M):
        if not inside: n += 1; inside = True
        else: inside = False
    return n
w = open(O, "w")
w.write("path\tproduct\tnav2\tlines\tfences\tdm\tskill\th2\n")
for r in csv.DictReader(open(T), delimiter="\t"):
    p = r["path"]; f = os.path.join(TW, p.replace("/", "__") + ".md")
    s = open(f, encoding="utf-8").read()
    slug = p.rsplit("/", 1)[-1]
    dm = "DM" if slug in DM else ""
    sk = "gcp-sap-apps" if r["product"].startswith(APPS) else "gcp-sap"
    w.write("\t".join([p, r["product"], r["nav2"], str(s.count("\n")), str(fences(s)), dm, sk, str(len(re.findall(r'(?m)^## ', s)))]) + "\n")
