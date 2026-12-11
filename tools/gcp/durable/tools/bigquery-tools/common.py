"""共通: twin プール（bigquery-tools/ 配下の cand-twin・extra-out・depr-out）・行数・categories.txt 解析・スキル判定。
2 分割: knowledge-catalog/・data-catalog/・dataplex/（旧パス）は gcp-knowledge-catalog（prefix "knowledge-catalog"）、それ以外
（bigquery/・lakehouse/・biglake/・dataform/・dataprep/・gemini/data-agents/）は gcp-bigquery（prefix "bigquery"）。
categories.txt は <S>/<prefix>-tools/ に置く（knowledge-catalog-tools/ はカテゴリ・例外・must-cover だけを持ち、プールは bigquery-tools/ を共有する）。"""
import os, re
POOL = os.path.dirname(os.path.abspath(__file__))
SRCS = [os.path.join(POOL, d) for d in ("cand-twin", "extra-out", "depr-out")]
PREFIXES = ("bigquery", "knowledge-catalog")
KC = re.compile(r"^(knowledge-catalog|data-catalog|dataplex)(/|$)")
def skill_of(path): return "knowledge-catalog" if KC.match(path) else "bigquery"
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
