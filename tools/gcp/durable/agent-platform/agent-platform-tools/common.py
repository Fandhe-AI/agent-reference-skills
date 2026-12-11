"""共通: twin プール（agent-platform-tools/ 配下の cand-twin・extra-out・depr-out）・行数・categories.txt 解析・スキル判定。
分割（推奨案）: prods.skill() の担当スキルから gcp- を除いたものが prefix（agent-platform / agent-search / gemini-enterprise-cx。
gcp-agent-platform-ml・gcp-ai-apis・未定 は本選定でガイドを選ばない）。categories.txt は <S>/<prefix>-tools/ に置き、プールは agent-platform-tools/ を共有する。"""
import os, re, sys
POOL = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, POOL)
from prods import skill as _skill
SRCS = [os.path.join(POOL, d) for d in ("cand-twin", "extra-out", "depr-out")]
PREFIXES = ("agent-platform", "agent-search", "gemini-enterprise-cx")
def skill_of(path):
    s = _skill(path); return s[4:] if s.startswith("gcp-") else s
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
        if l.startswith("["): cat = l[1:-1]; order.append(cat); res[cat] = []
        else: res[cat].append(l)
    return order, res
def p2f(p): return p.replace("/", "__") + ".md"
def f2p(f): return f[:-3].replace("__", "/")
