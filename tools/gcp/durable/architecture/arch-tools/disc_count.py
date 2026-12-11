"""Usage: python3 -I disc_count.py <discovery dir> <api>... -> api version revision title methods schemas documentationLink（ローカルの Discovery document を読むだけ）"""
import json, os, sys, glob
D = sys.argv[1]
def meth(r):
    n = len(r.get("methods", {}))
    for v in r.get("resources", {}).values(): n += meth(v)
    return n
for api in sys.argv[2:]:
    for f in sorted(glob.glob(f"{D}/{api}.*.json")):
        d = json.load(open(f, encoding="utf-8"))
        m = len(d.get("methods", {})) + sum(meth(v) for v in d.get("resources", {}).values())
        print(api, d.get("version"), d.get("revision"), d.get("title"), m, len(d.get("schemas", {})), d.get("documentationLink"), sep="\t")
