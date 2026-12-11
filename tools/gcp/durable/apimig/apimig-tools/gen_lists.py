"""Usage: python3 -I gen_lists.py <scratch gcp dir> <prefix> -> category table (code-less page count from codecheck.tsv and the owner skill per plan A / B / C from plans.tsv) + per-category lists (Markdown) from <prefix>-scopes/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import n, plans
S, pre = sys.argv[1], sys.argv[2]
order = [l[1:-1] for l in (x.strip() for x in open(f"{S}/{pre}-tools/categories.txt")) if l.startswith("[")]
PL = plans(); ZF = {l.split("\t")[1]: int(l.split("\t")[2]) for l in open(os.path.dirname(os.path.abspath(__file__)) + "/codecheck.tsv")}; tab = ["| Category | Pages | Twin lines | Code-less pages | 案 A | 案 B | 案 C |", "|---|---|---|---|---|---|---|"]; body = []; tp = tl = 0
for c in order:
    fs = [l.split("\t")[0].strip() for l in open(f"{S}/{pre}-scopes/{c}.txt") if l.strip()]
    ls = [n(f) for f in fs]; tp += len(fs); tl += sum(ls)
    z = sum(1 for f in fs if ZF.get(os.path.basename(f)[:-3].replace("__", "/"), 1) == 0)
    tab.append(f"| `{c}` | {len(fs)} | {sum(ls):,} | {z} | " + " | ".join(PL[c]) + " |")
    body.append(f"#### `{c}` ({len(fs)} pages, {sum(ls):,} lines)\n")
    for f, k in zip(fs, ls):
        p = os.path.basename(f)[:-3].replace("__", "/")
        body.append(f"- `{p}` ({k}) https://docs.cloud.google.com/{p}")
    body.append("")
tab.append(f"| **Total** | **{tp}** | **{tl:,}** | **{sum(1 for v in ZF.values() if v == 0)}** | | | |")
print("\n".join(tab)); print(); print("### Pages per category\n"); print("\n".join(body))
