"""Usage: python3 -I gen_lists.py <scratch gcp dir> <prefix> -> category table + per-category lists (Markdown) from <prefix>-scopes/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import n
S, pre = sys.argv[1], sys.argv[2]
order = [l[1:-1] for l in (x.strip() for x in open(f"{S}/{pre}-tools/categories.txt")) if l.startswith("[")]
tab = ["| Category | Pages | Twin lines |", "|---|---|---|"]; body = []; tp = tl = 0
for c in order:
    fs = [l.strip() for l in open(f"{S}/{pre}-scopes/{c}.txt") if l.strip()]
    ls = [n(f) for f in fs]; tp += len(fs); tl += sum(ls)
    tab.append(f"| `{c}` | {len(fs)} | {sum(ls):,} |")
    body.append(f"#### `{c}` ({len(fs)} pages, {sum(ls):,} lines)\n")
    for f, k in zip(fs, ls):
        p = os.path.basename(f)[:-3].replace("__", "/")
        body.append(f"- `{p}` ({k}) https://docs.cloud.google.com/{p}")
    body.append("")
tab.append(f"| **Total** | **{tp}** | **{tl:,}** |")
print("\n".join(tab)); print(); print("### Pages per category\n"); print("\n".join(body))
