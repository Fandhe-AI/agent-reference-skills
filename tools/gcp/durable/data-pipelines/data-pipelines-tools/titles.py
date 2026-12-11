"""Usage: python3 -I titles.py <twin dir> -> "<lines>\t<path>\t<H1 title>" per twin."""
import os, sys
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    s = open(os.path.join(d, f), encoding="utf-8").read()
    n = s.count("\n") + (0 if s.endswith("\n") or s == "" else 1)
    t = next((l[2:].strip() for l in s.splitlines() if l.startswith("# ")), "")
    print(f"{n}\t{f[:-3].replace('__', '/')}\t{t}")
