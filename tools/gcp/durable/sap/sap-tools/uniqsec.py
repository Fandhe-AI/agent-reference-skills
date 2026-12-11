"""usage: python3 -I uniqsec.py <twin-dir> <slugA> <slugB> -> A にしか無い fenced block を A の H2 節ごとに数える（B と比較）"""
import sys, os, re
from collections import Counter
TW, A, B = sys.argv[1:4]
def load(s): return open(os.path.join(TW, "sap__docs__" + s + ".md"), encoding="utf-8").read()
def blocks_with_sec(s):
    out = []; cur = None; sec = "(top)"
    for l in s.split("\n"):
        if re.match(r"^[ \t]*(```|~~~)", l):
            if cur is None: cur = []
            else: out.append((sec, "\n".join(x.strip() for x in cur).strip())); cur = None
            continue
        if cur is not None: cur.append(l); continue
        m = re.match(r"^## (.+)$", l)
        if m: sec = m.group(1).strip()
    return out
ba = blocks_with_sec(load(A)); bb = Counter(b for _, b in blocks_with_sec(load(B)))
per = Counter(); tot = Counter()
for sec, b in ba:
    tot[sec] += 1
    if bb[b] > 0: bb[b] -= 1
    else: per[sec] += 1
print(f"{A} vs {B}: only-A blocks by H2 (only/total)")
for sec in tot:
    if per[sec]: print(f"  {per[sec]}/{tot[sec]}  {sec}")
