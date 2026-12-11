"""Usage: python3 -I twinlinks.py <twin dir> <union.txt> -> twin 本文のリンクのうち docs.cloud.google.com/architecture（cloud.google.com/architecture を含む）配下で union.txt に無いパスと、リンク元の件数。母数の完全性の確認用。"""
import os, re, sys
from collections import Counter
d, u = sys.argv[1], {l.strip() for l in open(sys.argv[2]) if l.strip()}
c = Counter()
for f in os.listdir(d):
    s = open(os.path.join(d, f), encoding="utf-8").read()
    for m in re.findall(r"\]\((?:https?://(?:docs\.)?cloud\.google\.com)?/(architecture[^)\s#?]*)", s):
        p = m.rstrip("/")
        if p not in u: c[p] += 1
for p, k in sorted(c.items()): print(k, p, sep="\t")
