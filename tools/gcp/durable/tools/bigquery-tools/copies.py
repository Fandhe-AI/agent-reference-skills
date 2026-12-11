"""Usage: python3 -I copies.py <neardup-core.txt> <canon.txt> [linkdup.txt] -> "<copy path>\t<canonical path>"
同じ本文が別の book に置かれた複製（コア同士の neardup の対のうち jaccard >= 0.86）を union-find でまとめ、正本を 1 件選ぶ
（HTML の rel=canonical が他を指していればそれ、次に PREF の接頭辞順）。NOT_COPY は本文が似ているが別ページの対。"""
import sys
PREF = ["build/docs/", "artifact-registry/docs/", "deploy/docs/", "secure-source-manager/docs/", "developer-connect/docs/", "source-repositories/docs/", "app-hub/docs/", "application-design-center/docs/", "app-lifecycle-manager/", "app-optimize/", "workload-manager/docs/", "developer-device-platform/"]
# linkdup.txt（リンク先 URL を除いた比較）で 0.86 以上でも別プロダクト・別ワークロードの定型ページ
NOT_COPY = {("secure-source-manager/docs/authentication", "workload-manager/docs/authentication"), ("workload-manager/docs/evaluate/set-up-agent-for-mysql", "workload-manager/docs/evaluate/set-up-agent-for-redis")}
par = {}
def find(x):
    par.setdefault(x, x)
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for l in open(sys.argv[1]):
    j, _, _, a, b = l.split(); j = float(j)
    if (a, b) in NOT_COPY or (b, a) in NOT_COPY: continue
    if j >= 0.86: par[find(a)] = find(b)
if len(sys.argv) > 3:
    for l in open(sys.argv[3]):
        j, a, b = l.split()
        if (a, b) in NOT_COPY or (b, a) in NOT_COPY: continue
        if float(j) >= 0.86: par[find(a)] = find(b)
canon = {}
for l in open(sys.argv[2]):
    p, c, cn = l.split()
    if cn not in ("-", p): canon[p] = cn
groups = {}
for x in list(par): groups.setdefault(find(x), []).append(x)
def rank(p): return next((i for i, k in enumerate(PREF) if p.startswith(k)), 99)
for g in groups.values():
    tgt = next((canon[p] for p in g if p in canon and canon[p] in g), None) or min(g, key=lambda p: (rank(p), p))
    for p in sorted(g):
        if p != tgt: print(f"{p}\t{tgt}")
