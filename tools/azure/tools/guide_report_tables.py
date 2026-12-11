#!/usr/bin/env python3
"""unit 一式（out/guides-units-vN）からスキル別の集計表（行数・unit 数・見積もり・印の数）を出す。

Usage: python3 -I guide_report_tables.py <out/guides-units-vN>  > data/guides/_report_tables_vN.txt
"""
import collections
import csv
import glob
import os
import sys


def main():
    d = sys.argv[1]
    rows = [r for f in sorted(glob.glob(os.path.join(d, "azure-*.tsv")))
            for r in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t")]
    summ = {r["skill"]: r for r in csv.DictReader(open(os.path.join(d, "_summary.tsv"), encoding="utf-8"), delimiter="\t")}
    st = collections.defaultdict(collections.Counter)
    for r in rows:
        c = st[r["target_path"].split("/")[1]]
        c["rows"] += 1
        for k in ("no-code", "dropped-code", "tier3", "oversized-part"):
            if k in r["flags"]:
                c[k] += 1
        if "part=" in r["flags"]:
            c["part"] += 1
    keys = ["pages", "units", "est_lines", "est_bytes", "cat", "rows", "no", "dr", "t3", "part", "ov"]
    print(f"# {os.path.basename(os.path.normpath(d))} per skill (from {d}/*.tsv and _summary.tsv)")
    print("skill\tpages\tunits\test_lines\test_bytes\tcategories\trows\tno_code\tdropped_code\ttier3\tpart\toversized")
    tot = collections.Counter()
    for sk in sorted(summ):
        s, c = summ[sk], st[sk]
        vals = [s["pages"], s["units"], s["est_lines"], s["est_bytes"], s["categories"], c["rows"], c["no-code"],
                c["dropped-code"], c["tier3"], c["part"], c["oversized-part"]]
        print(sk + "\t" + "\t".join(str(v) for v in vals))
        for k, v in zip(keys, vals):
            tot[k] += int(v)
    print("TOTAL\t" + "\t".join(str(tot[k]) for k in keys))


if __name__ == "__main__":
    main()
