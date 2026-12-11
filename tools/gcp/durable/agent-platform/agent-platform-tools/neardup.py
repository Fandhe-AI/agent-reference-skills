"""Usage: python3 -I neardup.py <twin dir[,dir...]> -> "<jaccard> <linesA> <linesB> A B" for page pairs whose non-empty line sets overlap >= 0.8 (near-duplicates across books)."""
import os, sys
D = {f: dd for dd in sys.argv[1].split(',') for f in os.listdir(dd) if f.endswith('.md')}; fs = sorted(D)
S = {}
for f in fs:
    s = open(os.path.join(D[f], f), encoding='utf-8').read()
    S[f] = (set(l.strip() for l in s.splitlines() if l.strip()), s.count('\n'))
for i, a in enumerate(fs):
    la, na = S[a]
    for b in fs[i+1:]:
        lb, nb = S[b]
        if not la or not lb or min(na, nb) < 0.6 * max(na, nb): continue
        j = len(la & lb) / len(la | lb)
        if j >= 0.8: print(f"{j:.2f} {na} {nb} {a[:-3].replace('__','/')} {b[:-3].replace('__','/')}")
