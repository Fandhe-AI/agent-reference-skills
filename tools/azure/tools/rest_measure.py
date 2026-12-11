"""REST の機械生成ページの規模を spec から見積もる（Azure Phase 0-5 / estimate.py の入力）。

Usage:
  python3 -I rest_measure.py SPEC_ROOT REST_OPS_TSV OUT_TSV

REST_OPS_TSV は rest_inventory.py の OPS 出力（収録対象 operation と、その operation がある swagger ファイル）。
unit ごとに、収録 operation のパラメーター数・レスポンス数・x-ms-examples の有無と先頭例の JSON 行数（indent=2 で整形）、
収録 operation のあるファイルの definitions 数とプロパティ数を数える。ページ行数の推定式は estimate.py 側に置く
（ここでは原数だけを出し、式を変えても再計測しなくて済むようにする）。
"""
import collections
import csv
import json
import os
import sys


def main():
    root, ops_tsv, out = sys.argv[1:4]
    cache = {}

    def load(rel):
        if rel not in cache:
            try:
                with open(os.path.join(root, rel), encoding="utf-8-sig") as f:
                    cache[rel] = json.load(f)
            except Exception:
                cache[rel] = {}
        return cache[rel]

    agg = collections.defaultdict(lambda: collections.Counter())
    files_by_unit = collections.defaultdict(set)
    for r in csv.DictReader(open(ops_tsv, encoding="utf-8"), delimiter="\t"):
        doc = load(r["file"])
        u = agg[r["spec_path"]]
        files_by_unit[r["spec_path"]].add(r["file"])
        u["ops"] += 1
        u["preview_only"] += r["kind"] == "preview-only"
        item = {}
        for k in ("paths", "x-ms-paths"):
            if isinstance(doc.get(k), dict) and isinstance(doc[k].get(r["path"]), dict):
                item = doc[k][r["path"]]
        op = item.get(r["method"].lower(), {}) if isinstance(item, dict) else {}
        u["params"] += len(op.get("parameters", [])) + len(item.get("parameters", []) if isinstance(item, dict) else [])
        u["responses"] += len(op.get("responses", {}) or {})
        ex = op.get("x-ms-examples") or {}
        if ex:
            u["ops_with_example"] += 1
            first = next(iter(ex.values()))
            ref = first.get("$ref") if isinstance(first, dict) else None
            if ref:
                p = os.path.normpath(os.path.join(os.path.dirname(r["file"]), ref))
                try:
                    with open(os.path.join(root, p), encoding="utf-8-sig") as f:
                        u["example_lines"] += len(json.dumps(json.load(f), indent=2).splitlines())
                except Exception:
                    u["example_missing"] += 1
    with open(out, "w", encoding="utf-8") as f:
        cols = ["ops", "preview_only", "params", "responses", "ops_with_example", "example_lines", "example_missing",
                "defs", "props"]
        f.write("spec_path\t" + "\t".join(cols) + "\n")
        tot = collections.Counter()
        for unit in sorted(agg):
            u = agg[unit]
            defs = {}
            for rel in files_by_unit[unit]:
                for name, d in (load(rel).get("definitions") or {}).items():
                    if isinstance(d, dict):
                        defs[name] = len(d.get("properties") or {}) + len(d.get("enum") or [])
            u["defs"] = len(defs)
            u["props"] = sum(defs.values())
            tot.update(u)
            f.write(unit + "\t" + "\t".join(str(u[c]) for c in cols) + "\n")
    print("units", len(agg), " ".join(f"{k}={tot[k]}" for k in ["ops", "preview_only", "params", "responses",
                                                                    "ops_with_example", "example_lines",
                                                                    "example_missing", "defs", "props"]))


if __name__ == "__main__":
    main()
