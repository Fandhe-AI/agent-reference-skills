"""Usage: python3 -I overlap.py <twin dir> -> 選定 twin 同士の行（21 字以上）集合の重なり。jaccard >= 0.3 または短い方の包含率 >= 0.5 の対を出す。
selfcheck.py の neardup（jaccard >= 0.8）より弱い近似の確認用。出力の対は selection.md の選定基準節で扱いを書く。"""
import os, sys, itertools
d = sys.argv[1]; fs = sorted(f for f in os.listdir(d) if f.endswith(".md"))
L = {f: {l.strip() for l in open(os.path.join(d, f), encoding="utf-8") if len(l.strip()) > 20} for f in fs}
for a, b in itertools.combinations(fs, 2):
    i = len(L[a] & L[b]); j = i / max(1, len(L[a] | L[b])); c = i / max(1, min(len(L[a]), len(L[b])))
    if j >= 0.3 or c >= 0.5: print(f"{j:.2f}\t{c:.2f}\t{i}\t{a[:-3].replace('__', '/')}\t{b[:-3].replace('__', '/')}")
