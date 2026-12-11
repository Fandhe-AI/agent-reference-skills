"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"。architecture 用。
moved: HTML が別パス（architecture 外や索引ページ）へ解決する旧パス（moved.tsv、probe.py で確認）。
copy: 柱・perspective・パターン集の 1 ページ表示（*/printable・*/one-page-view。各節のページの連結で、正本は節ごとのページ）。copies*.tsv の対も copy。
jumpstart: 保守終了の Jump Start Solution（削除手順だけが残る 10 件）。versioned 相当で選定しない。
relnotes: Architecture Center の release notes と Well-Architected Framework の What's new。
index: Architecture Center のホームと Content overview（各節の索引。twin は数行の導入文だけ）。asset: PDF。
partner: architecture/partners/**（パートナー製品（Striim・Datadog・Wiz・Cohesity・Palo Alto 等）との連携。第三者製品の手順で、既定では選定しない）。
stub: 本文 25 行以下の導入・索引ページと */whats-next（リンク集）。stubs.tsv（cand-view.tsv の行数から作った一覧）で指定する。"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
def _set(f): return {l.split("\t")[0].strip() for l in open(os.path.join(H, f)) if l.strip()} if os.path.exists(os.path.join(H, f)) else set()
COPY = _set("copies.tsv") | _set("copies-manual.tsv"); MOVED = _set("moved.tsv"); STUB = _set("stubs.tsv")
INDEX = {"architecture", "architecture/fundamentals", "architecture/ai-ml", "architecture/application-development", "architecture/big-data-analytics",
         "architecture/databases", "architecture/hybrid-multicloud", "architecture/migrations", "architecture/monitoring", "architecture/networking",
         "architecture/reliability", "architecture/security-iam", "architecture/storage"}
RULES = [("asset", r"\.(pdf|png|svg)$"), ("relnotes", r"^architecture/release-notes$|^architecture/framework/whats-new$"),
         ("copy", r"/(printable|one-page-view)$"), ("partner", r"^architecture/partners/"),
         ("jumpstart", r"^architecture/(ai-ml/generative-ai-(document-summarization|knowledge-base|rag)|application-development/(cloud-client-api|dynamic-app-python|ecommerce-serverless|three-tier-web-app)|big-data-analytics/(analytics-lakehouse|data-warehouse)|reliability/load-balanced-vms)$")]
def group(p):
    if p in MOVED: return "moved"
    if p in INDEX: return "index"
    g = next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    if g == "core" and p in STUB: g = "stub"
    return g
if __name__ == "__main__":
    for l in open(sys.argv[1]):
        p = l.strip()
        if p: print(f"{group(p)}\t{p}")
