"""part A の現行の割り当て表を check_coverage.py の形式（kind, id, skill）に変換する（Azure Phase 0-11）。

Usage: python3 -I make_assign_from_a.py DATA_DIR OUT_TSV
- rest: assign_providers.tsv（spec_path → skill）
- az:   assign_az.tsv（group → skill）
- rbac: assign_rbac_ops.tsv（provider → skills。`;` 区切りの共有はそのまま 1 行で書く = 宣言した共有）
assign_b.tsv（part B の暫定版）は置き換えず、別ファイルに書く。
"""
import csv, os, sys
D, OUT = sys.argv[1], sys.argv[2]
rows = lambda fn: list(csv.DictReader(open(os.path.join(D, fn), encoding="utf-8"), delimiter="\t"))
out = [("rest", r["spec_path"], r["skill"]) for r in rows("assign_providers.tsv")]
out += [("az", r["group"], r["skill"]) for r in rows("assign_az.tsv")]
for r in rows("assign_rbac_ops.tsv"):
    # 複数スキルの共有（`a;b`）は 1 行のまま書き、check_coverage.py で宣言した共有として扱う
    out.append(("rbac", r["provider"], r["skills"]))
with open(OUT, "w", encoding="utf-8") as f:
    f.write("kind\tid\tskill\n")
    for x in out:
        f.write("\t".join(x) + "\n")
print("rows", len(out))
