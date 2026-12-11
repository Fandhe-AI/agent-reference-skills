"""Usage: python3 -I denom_md.py <denom.tsv> -> Markdown 母数表（Product / Prefix / 英語 / 除外群 / 旧パス / 複製 / コア / ナビ ∪ sitemap 候補 / コア / 選定 / 比率）をスキル別に出す。"""
import sys
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
h = rows[0]; data = [r for r in rows[1:] if r[0] not in ("TOTAL", "NOT_IN_SITEMAP", "UNMATCHED")]
K = ["en", "REST", "samples", "SLA", "relnotes", "versioned", "pricing", "quotas", "asset", "index", "moved", "modelcard", "connector", "copy", "core", "navcand", "navcore", "sel"]
def pct(a, b): return f"{100*a/b:.1f}%" if b else "—"
def f(x): return f"{x:,}"
for sk in sorted({r[1] for r in data}, key=lambda s: (s != "gcp-agent-platform", s)):
    print(f"#### {sk}\n")
    print("| Product | Prefix | 英語ページ | REST | samples | SLA | release notes | 版別・廃止告知 | 料金 | quotas | 画像等 | 索引 | 旧パス・リダイレクト | モデルカード | コネクタ別 | 複製 | コア | ナビ ∪ sitemap 候補（コア + 複製 + コネクタ別） | ナビ ∪ sitemap コア | 選定 | 選定 / 英語 | 選定 / 候補 | 選定 / コア |")
    print("|" + "---|" * 22)
    tot = dict.fromkeys(K, 0)
    for r in data:
        if r[1] != sk: continue
        d = {k: int(r[h.index(k)]) for k in K}
        for k in K: tot[k] += d[k]
        print(f"| {r[0]} | `{r[2]}` | " + " | ".join(f(d[k]) for k in K) + f" | {pct(d['sel'], d['en'])} | {pct(d['sel'], d['navcand'])} | {pct(d['sel'], d['navcore'])} |")
    print("| **合計** | | " + " | ".join(f"**{f(tot[k])}**" for k in K) + f" | **{pct(tot['sel'], tot['en'])}** | **{pct(tot['sel'], tot['navcand'])}** | **{pct(tot['sel'], tot['navcore'])}** |\n")
