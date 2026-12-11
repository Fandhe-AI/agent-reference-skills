"""Usage: python3 -I xskill.py <gcp dir> <twin dir[,dir...]> [other twin dirs, comma-separated] -> 候補 twin と他スキルの選定 twin（<gcp>/*-twin/、foundation-twin を含む）の行（21 字以上）集合の重なり。
候補側の包含率（候補の行のうち他スキル twin にある割合）>= 0.3 または共通行 >= 40 の対を出す。TSV: cover common cand other"""
import os, sys, glob
S = sys.argv[1]; DIRS = sys.argv[3].split(",") if len(sys.argv) > 3 else glob.glob(S + "/*-twin")
def L(p): return {l.strip() for l in open(p, encoding="utf-8") if len(l.strip()) > 20}
cand = {f: os.path.join(d, f) for d in sys.argv[2].split(",") for f in os.listdir(d) if f.endswith(".md")}
other = {}
for d in DIRS:
    sk = os.path.basename(d)[:-5]
    if sk in ("apimig",): continue
    for f in os.listdir(d):
        if f.endswith(".md"): other[(sk, f)] = L(os.path.join(d, f))
idx = {}
for k, s in other.items():
    for l in s: idx.setdefault(l, set()).add(k)
for f, p in sorted(cand.items()):
    c = L(p)
    if not c: continue
    cnt = {}
    for l in c:
        for k in idx.get(l, ()): cnt[k] = cnt.get(k, 0) + 1
    for k, i in sorted(cnt.items(), key=lambda x: -x[1])[:3]:
        if i / len(c) >= 0.3 or i >= 40: print(f"{i/len(c):.2f}\t{i}\t{f[:-3].replace('__','/')}\t{k[0]}:{k[1][:-3].replace('__','/')}")
