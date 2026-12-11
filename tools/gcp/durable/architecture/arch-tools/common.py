"""共通: twin プール（$S/arch-pool/ 配下の cand-twin・extra-out・depr-out）・行数・categories.txt 解析・スキル判定。
prefix は arch（スキル名 gcp-architecture。分割案ごとの担当は scope ファイルの 2 列目以降、plans.tsv（plans()））。categories.txt は <S>/<prefix>-tools/ に置く。"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from prods import skill as _skill
POOL = os.path.join(os.path.dirname(H), "arch-pool")
SRCS = [os.path.join(POOL, d) for d in ("cand-twin", "extra-out", "depr-out")]
PREFIXES = ("arch",)
def skill_of(path):
    "gcp-architecture は接頭辞 arch（依頼文の指定）。他は gcp- を外した名前"
    s = _skill(path); return "arch" if s == "gcp-architecture" else (s[4:] if s.startswith("gcp-") else s)
def n(f):
    s = open(f, encoding="utf-8").read(); return s.count("\n") + (0 if s.endswith("\n") or s == "" else 1)
def pool():
    allf = {}
    for d in SRCS:
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            if f.endswith(".md"): allf.setdefault(f, os.path.join(d, f))
    return allf
def cats(S, prefix):
    order, res, cat = [], {}, None
    for l in open(f"{S}/{prefix}-tools/categories.txt"):
        l = l.strip()
        if not l or l.startswith("#"): continue
        if l.startswith("["): cat = l[1:l.index("]")]; order.append(cat); res[cat] = []
        else: res[cat].append(l.split()[0])
    return order, res
def scope_path(line):
    "scope ファイルの 1 行（<twin path>\\t<案 A の担当>\\t<案 B>...）から twin のパスを取り出す"
    return line.rstrip("\n").split("\t")[0].strip()
def plans(T=None):
    "plans.tsv: category\t案 A の担当\t案 B\t案 C（- はその案で収録しない）。返り値は {category: [A, B, C]}"
    T = T or H; r = {}
    for l in open(os.path.join(T, "plans.tsv"), encoding="utf-8"):
        if l.startswith("#") or not l.strip(): continue
        c = l.rstrip("\n").split("\t"); r[c[0]] = c[1:]
    return r
PLANS = ("A", "B", "C")  # 分割案 A（1 スキル）/ B / C（plans.tsv の 2〜4 列）
# 案 C で受け側になる収録済みスキルの既存のガイドカテゴリ数（skills/gcp-gemini-enterprise-cx/references/ の 11 ディレクトリから gcloud・iam・rest・rest-schemas を除く）
EXISTING = {}
def p2f(p): return p.replace("/", "__") + ".md"
def f2p(f): return f[:-3].replace("__", "/")
