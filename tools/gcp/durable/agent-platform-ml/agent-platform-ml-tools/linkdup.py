"""Usage: python3 -I linkdup.py <twin dir[,dir...]> -> リンク先 URL を除いた行集合（21 字以上）の jaccard >= 0.86 の対。
copies.py / neardup.py はリンク先の book 違い（app-hub/docs/... と application-design-center/docs/...）で行が一致せず別 book の複製を見落とすため、その補完。"""
import os, re, sys, itertools
R = re.compile(r"\]\(https?://[^)]*\)")
L = {}
for d in sys.argv[1].split(","):
    for f in sorted(os.listdir(d)):
        if f.endswith(".md"): L[f] = {R.sub("]()", l.strip()) for l in open(os.path.join(d, f), encoding="utf-8") if len(l.strip()) > 20}
for a, b in itertools.combinations(sorted(L), 2):
    if not L[a] or not L[b]: continue
    i = len(L[a] & L[b]); j = i / len(L[a] | L[b])
    if j >= 0.86: print(f"{j:.2f}\t{a[:-3].replace('__', '/')}\t{b[:-3].replace('__', '/')}")
