"""Usage: python3 -I codecheck.py <scopes dir> -> 選定ページの fenced code block 数（cand-view.tsv の 4 列目）と、0 件のページの借用元候補。
借用元候補: 同じカテゴリで fenced code を最も多く持つページ、無ければ同じ製品ファミリー（prods.family）の選定外を含む候補で最多のページ。
出力 codecheck.tsv: category\tpath\tfences\tborrow_from（0 件のときのみ）。標準出力にカテゴリ別の 0 件数。"""
import os, sys, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prods import family
cv = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open("cand-view.tsv")}
fam_best = {}
for p, r in cv.items():
    f = r[4]; k = int(r[3])
    if k > fam_best.get(f, ("", 0))[1]: fam_best[f] = (p, k)
out = []; summ = collections.Counter(); tot = collections.Counter()
for sf in sorted(glob.glob(sys.argv[1] + "/*.txt")):
    c = os.path.basename(sf)[:-4]
    ps = [os.path.basename(l.split("\t")[0])[:-3].replace("__", "/") for l in open(sf) if l.strip()]
    best = max(ps, key=lambda p: int(cv[p][3]))
    for p in ps:
        k = int(cv[p][3]); tot[c] += 1
        b = ""
        if k == 0:
            summ[c] += 1
            b = best if int(cv[best][3]) > 0 else fam_best.get(family(p), ("-", 0))[0]
        out.append((c, p, k, b))
open("codecheck.tsv", "w").write("".join(f"{c}\t{p}\t{k}\t{b}\n" for c, p, k, b in out))
print("pages", len(out), "zero-fence", sum(summ.values()))
for c in tot: print(f"{c}\t{summ[c]}/{tot[c]}")
