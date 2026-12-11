"""Usage: python3 -I count.py <twin dir> -> "<lines> <path>" per twin (lines = newline count + 1 if last line lacks newline)."""
import os, sys
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    s = open(os.path.join(d, f), encoding="utf-8").read()
    n = s.count("\n") + (0 if s.endswith("\n") or s == "" else 1)
    print(n, f[:-3].replace("__", "/"))
