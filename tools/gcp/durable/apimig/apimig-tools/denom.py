"""Usage: python3 -I denom.py <classified sitemap TSV> <classified union TSV> <guides.txt>... -> TSV
sitemap 英語パス（sm-target.txt、run-all-en.txt 2026-11-28 版から抽出。tgt.py の対象接頭辞 + 数のみの接頭辞）をプロダクト別に分類し、除外群・コア・ナビ ∪ sitemap コア・選定数を出す。
除外群の判定は classify.py と同じ（REST / samples / SLA / relnotes / versioned / pricing / quotas / asset / index / moved（旧パス・リダイレクト）、候補だが選定しない copy）。devops-tools/denom.py と同じ方式。sqlref / cliref / isref（GoogleSQL・bq CLI / Dataform CLI・core・INFORMATION_SCHEMA のリファレンス）は sitemap に無い分をナビから数える（navref）。
PRODS は (正規表現, 表示名, スキル, 表示用の接頭辞) で、先に当たったものを採る。"""
import re, sys
from collections import Counter, defaultdict
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prods import PRODS, prod
def load(f): return [l.rstrip("\n").split("\t") for l in open(f) if "\t" in l]
en = load(sys.argv[1]); un = load(sys.argv[2])
sel = [l.strip() for f in sys.argv[3:] for l in open(f) if l.strip()]
ens = {p for _, p in en}
G = ["REST", "cliref", "samples", "SLA", "relnotes", "versioned", "pricing", "quotas", "asset", "index", "moved", "notebook", "copy", "core"]
rows = defaultdict(Counter)
for g, p in en: n = prod(p); rows[n]["en"] += 1; rows[n][g] += 1
for g, p in un:
    if g in ("sqlref", "cliref", "isref"): rows[prod(p)]["navref"] += 1
    if g in ("core", "copy"): rows[prod(p)]["navcand"] += 1
    if g == "core": rows[prod(p)]["navcore"] += 1
for p in sel:
    rows[prod(p)]["sel"] += 1
    if p not in ens: rows[prod(p)]["sel_notin"] += 1
K = ["en"] + G + ["navref", "navcand", "navcore", "sel", "sel_notin"]
print("\t".join(["product", "skill", "prefix"] + K))
tot = Counter()
for _, n, sk, pre, *_ in PRODS:
    r = rows[n]; tot.update(r)
    print("\t".join([n, sk, pre] + [str(r[k]) for k in K]))
if "UNMATCHED" in rows: print("UNMATCHED\t-\t-\t" + "\t".join(str(rows["UNMATCHED"][k]) for k in K))
print("\t".join(["TOTAL", "-", "-"] + [str(tot[k]) for k in K]))
print("NOT_IN_SITEMAP\t" + " ".join(sorted(p for p in sel if p not in ens)))
