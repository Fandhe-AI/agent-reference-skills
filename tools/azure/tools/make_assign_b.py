"""check_coverage.py / estimate.py 用の割り当て表（kind, id, skill）を作る（Azure Phase 0-4 の part A と part B の結合）。

Usage: python3 -I make_assign_b.py DATA_DIR OUT_TSV

- rest: part A の assign_providers.tsv（spec_path → skill）。rest_providers.tsv の unit が A の行と一致しなければ前方一致で引く。
- rbac: provider 名（小文字）→ その provider の REST unit に part A が付けた skill の最頻値。REST に無い provider は
        estimate.py の仮規則（PROVISIONAL）。
- az:   estimate.py の仮規則（PROVISIONAL）。part A は az を割り当てていない（assign.tsv の az_groups 列は "(part B)"）。
出力の 4 列目 basis に a / a-provider / provisional を書き、どの根拠で決めたかを残す。
"""
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(HERE, "estimate.py"), encoding="utf-8").read().split("def main():")[0]
ns = {"__name__": "rules"}
saved, sys.argv = sys.argv, ["estimate.py", D]
exec(compile(src, "estimate.py", "exec"), ns)
sys.argv = saved
prov_rule = ns["assign"]
rows = lambda fn: list(csv.DictReader(open(os.path.join(D, fn), encoding="utf-8"), delimiter="\t"))
a = rows("assign_providers.tsv")
byprov = collections.defaultdict(collections.Counter)
for r in a:
    byprov[r["provider"].lower()][r["skill"]] += 1
out = []
amap = {r["spec_path"]: r["skill"] for r in a}
for r in rows("rest_providers.tsv"):
    sp = r["spec_path"]
    if sp in amap:
        out.append(("rest", sp, amap[sp], "a"))
        continue
    # rest_inventory.py の修正で unit のパスが変わったもの（2026-12-02: input-file の読み取り修正で readme の階層が上がった
    # discovery / OpenAIAssistants）は、part A の行と前方一致で対応付ける
    cand = sorted({v for k, v in amap.items() if k.startswith(sp + "/") or sp.startswith(k + "/")})
    out.append(("rest", sp, cand[0] if len(cand) == 1 else "UNASSIGNED", "a-prefix" if len(cand) == 1 else "none"))
seen = set()
for r in rows("rbac_ops_by_provider.tsv"):
    k = r["provider"].lower()
    if k in seen:
        continue
    seen.add(k)
    if k in byprov:
        out.append(("rbac", r["provider"], byprov[k].most_common(1)[0][0], "a-provider"))
    else:
        out.append(("rbac", r["provider"], prov_rule("rbac", r["provider"], None), "provisional"))
for r in rows("az_groups.tsv"):
    out.append(("az", r["group"], prov_rule("az", r["group"], None), "provisional"))
with open(OUT, "w", encoding="utf-8") as f:
    f.write("kind\tid\tskill\tbasis\n")
    for x in out:
        f.write("\t".join(x) + "\n")
c = collections.Counter((x[0], x[3]) for x in out)
print("rows", len(out), dict(c), "UNASSIGNED", sum(1 for x in out if x[2] == "UNASSIGNED"))
