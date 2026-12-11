"""usage: python3 -I selfcheck.py <durable dir> <repo-sources.txt (今回取り直し)> -> durable/sap の成果物の整合と他スキルとの重複を検査（apimig の selfcheck.py の SAP 版）。
検査: スキルごと 22 カテゴリ以内 / scope の twin が sap-twin にあり、scope == guides == sap-twin / 選定 ∪ 非選定 == core 261（table261 の core-prod.tsv）、重複なし /
DM 14 ページを選んでいない / スキルの割り当て（ABAP SDK・BigQuery Connector・データ統合・SecOps は gcp-sap-apps）/ 他スキルの選定・収録との重複 0 /
25 行以下・2,570 行超は merge: 行のみ / 行集合 jaccard >= 0.8 の対と H2 の並び（3 個以上）が同一の対は、同じ merge 組でなければ選ばない。"""
import sys, os, glob, csv, re, itertools
D, RS = sys.argv[1:3]; SAP = D + "/sap"
def n(p): return open(p, encoding="utf-8").read().count("\n")
sc = {}; skillcol = {}; merge = {}
for f in sorted(glob.glob(SAP + "/sap-scopes/*.txt")):
    c = os.path.basename(f)[:-4]
    for l in open(f):
        if not l.strip(): continue
        cols = l.rstrip("\n").split("\t"); p = cols[0]
        sc.setdefault(c, []).append(p); skillcol[p] = (cols[1], c)
        if len(cols) > 2: assert cols[2].startswith("merge:"), cols; merge[p] = cols[2][6:]
allp = [p for v in sc.values() for p in v]
def path(p): return os.path.basename(p)[:-3].replace("__", "/")
G = {sk: [l.strip() for l in open(f"{SAP}/sap-guides-{sk}.txt") if l.strip()] for sk in ("gcp-sap", "gcp-sap-apps")}
gl = G["gcp-sap"] + G["gcp-sap-apps"]
tw = set(os.listdir(SAP + "/sap-twin"))
core = [r["path"] for r in csv.DictReader(open(D + "/sap-phase0/core-prod.tsv"), delimiter="\t")]
prod = {r["path"]: r["product"] for r in csv.DictReader(open(D + "/sap-phase0/core-prod.tsv"), delimiter="\t")}
uns = [r["path"] for r in csv.DictReader(open(SAP + "/sap-unselected.tsv"), delimiter="\t")]
DM = {"sap/docs/" + s for s in "getting-support-diag-info-dmt dm-templates-for-sap netweaver-deployment-windows-dm netweaver-deployment-linux-dm sap-ase-deployment-windows sap-ase-deployment-linux sap-maxdb-deployment-linux sap-maxdb-deployment-windows sap-hana-deployment-guide sap-hana-ha-config-sles sap-hana-ha-config-rhel sap-hana-ha-scaleout-config-sles sap-hana-ha-dm-deployment sap-hana-ha-scaleout-deployment-guide".split()}
APPS = ("ABAP SDK", "BigQuery Connector", "Data integration", "Google SecOps")
cats = {sk: sum(1 for c, v in sc.items() if skillcol[v[0]][0] == sk) for sk in G}
# 他スキル
other = {}; srcn = {}
lists = sorted(glob.glob(D + "/apimig/final/*-guides.txt") + glob.glob(D + "/guides/*-guides.txt") + glob.glob(D + "/agent-platform/*-guides.txt") + glob.glob(D + "/data-pipelines/*-guides.txt") + glob.glob(D + "/agent-platform-ml/*-guides.txt") + glob.glob(D + "/ai-apis/*-guides.txt") + glob.glob(D + "/architecture/arch-guides.txt") + glob.glob(D + "/apimig/apimig-guides.txt"))
for f in lists:
    k = 0
    for l in open(f):
        if l.strip(): other.setdefault(l.strip(), os.path.relpath(f, D)); k += 1
    srcn[os.path.relpath(f, D)] = k
for f, tag in ((D + "/apimig/apimig-tools/foundation-paths.txt", "foundation"), (D + "/apimig/apimig-tools/repo-sources.txt", "repo-sources-2026-11-30"), (RS, "repo-sources-now")):
    k = 0
    for l in open(f):
        if l.strip(): other.setdefault(l.strip(), tag); k += 1
    srcn[tag] = k
clash = sorted((g, other[g]) for g in gl if g in other)
otherSap = sorted((p, t) for p, t in other.items() if p.startswith("sap/"))
checks = {
 "cats<=22 per skill": all(v <= 22 for v in cats.values()),
 "no dup": len(allp) == len(set(allp)) == len(gl) == len(set(gl)),
 "scope files in sap-twin": all(os.path.isfile(p) and os.path.dirname(p) == SAP + "/sap-twin" for p in allp),
 "scopes==guides==twin": {path(p) for p in allp} == set(gl) and {os.path.basename(p) for p in allp} == tw,
 "selected+unselected==core261": sorted(gl + uns) == sorted(core) and len(core) == 261 and not (set(gl) & set(uns)),
 "no DM selected": not (set(gl) & DM),
 "skill column == guides list": all(skillcol[p][0] == ("gcp-sap-apps" if path(p) in G["gcp-sap-apps"] else "gcp-sap") for p in allp),
 "skill by product": all((prod[path(p)].startswith(APPS)) == (skillcol[p][0] == "gcp-sap-apps") for p in allp),
 "no clash with other skills": not clash,
 "merge groups size>=2 in one category": all(sum(1 for q in merge if merge[q] == m) >= 2 and len({skillcol[q][1] for q in merge if merge[q] == m}) == 1 for m in set(merge.values())),
}
bad = [(path(p), n(p)) for p in allp if (n(p) <= 25 or n(p) > 2570) and p not in merge]
same = lambda a, b: a in merge and b in merge and merge[a] == merge[b]
L = {p: set(x.strip() for x in open(p, encoding="utf-8").read().split("\n") if x.strip()) for p in allp}
nd = []
for a, b in itertools.combinations(allp, 2):
    u = len(L[a] | L[b])
    if u and len(L[a] & L[b]) / u >= 0.8 and not same(a, b): nd.append((path(a), path(b), round(len(L[a] & L[b]) / u, 2)))
hd = {}
for p in allp:
    hs = tuple(re.findall(r"(?m)^## (.+)$", open(p, encoding="utf-8").read()))
    if len(hs) >= 3: hd.setdefault(hs, []).append(p)
samehd = [[path(x) for x in v] for v in hd.values() if len(v) > 1 and not all(same(v[0], x) for x in v[1:])]
checks2 = {"stub<=25 / >2570 only merge rows": not bad, "no neardup pair outside merge": not nd, "no identical-H2 pair outside merge": not samehd}
print("other-skill sources (paths loaded):", srcn, "total unique", len(other))
print("other lists containing sap/ paths:", otherSap[:10])
print("categories per skill", cats, "pages", {k: len(v) for k, v in G.items()}, "unselected", len(uns), "merge rows", len(merge), "merge groups", len(set(merge.values())))
print(checks); print(checks2); print("clash", clash, "bad", bad, "neardup", nd, "sameH2", samehd)
sys.exit(0 if all(checks.values()) and all(checks2.values()) else 1)
