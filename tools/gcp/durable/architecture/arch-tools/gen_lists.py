"""Usage: python3 -I gen_lists.py <scratch gcp dir> <prefix> -> category table (with the owner skill from plans.tsv) + per-category lists (Markdown) from <prefix>-scopes/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import n, plans
S, pre = sys.argv[1], sys.argv[2]
order = [l[1:-1] for l in (x.strip() for x in open(f"{S}/{pre}-tools/categories.txt")) if l.startswith("[")]
PL = plans(); tab = ["| Category | Pages | Twin lines | Skill |", "|---|---|---|---|"]; body = []; tp = tl = 0
for c in order:
    fs = [l.split("\t")[0].strip() for l in open(f"{S}/{pre}-scopes/{c}.txt") if l.strip()]
    ls = [n(f) for f in fs]; tp += len(fs); tl += sum(ls)
    tab.append(f"| `{c}` | {len(fs)} | {sum(ls):,} | " + " | ".join(PL[c]) + " |")
    body.append(f"#### `{c}` ({len(fs)} pages, {sum(ls):,} lines)\n")
    for f, k in zip(fs, ls):
        p = os.path.basename(f)[:-3].replace("__", "/")
        body.append(f"- `{p}` ({k}) https://docs.cloud.google.com/{p}")
    body.append("")
tab.append(f"| **Total** | **{tp}** | **{tl:,}** | |")
print("\n".join(tab)); print(); print("### Pages per category\n"); print("\n".join(body))
