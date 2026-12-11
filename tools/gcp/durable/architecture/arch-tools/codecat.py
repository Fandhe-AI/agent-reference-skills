"""Usage: python3 -I codecat.py <S> <prefix> -> カテゴリ別のコード片の 3 分類（codeblocks.tsv から）。
F = fenced（npx skills の導入コマンドだけのフェンスは除く）、I = インデントのコードブロックのみ、P = 散文のみ（WAF の npx フェンスだけのページを含む）。
借用元の候補 = 同じカテゴリで F か I のページ。TSV: category pages F I P npx-only borrow-sources"""
import os, sys, glob
S, pre = sys.argv[1], sys.argv[2]; H = os.path.dirname(os.path.abspath(__file__))
cb = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(H + "/codeblocks.tsv")}
order = [l.strip()[1:-1] for l in open(H + "/categories.txt") if l.startswith("[")]
tot = [0, 0, 0, 0, 0]
for c in order:
    ps = [os.path.basename(l.split("\t")[0])[:-3].replace("__", "/") for l in open(f"{S}/{pre}-scopes/{c}.txt") if l.strip()]
    F = [p for p in ps if int(cb[p][2]) - int(cb[p][5]) > 0]; I = [p for p in ps if p not in F and int(cb[p][3]) > 0]
    P = [p for p in ps if p not in F and p not in I]; N = [p for p in ps if int(cb[p][5]) > 0]
    for i, x in enumerate((ps, F, I, P, N)): tot[i] += len(x)
    print(c, len(ps), len(F), len(I), len(P), len(N), " ".join(F + I) or "-", sep="\t")
print("TOTAL", *tot, sep="\t")
