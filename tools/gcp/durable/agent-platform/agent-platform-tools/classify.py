"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・modelcard・core）。denom.py / 候補生成で共用。
moved は sitemap にあるがナビに無く、HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認。vertex-ai/ → gemini-enterprise-agent-platform/ 等）で、候補に入れない。
copy は別 book に置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。
modelcard はモデル別のページ（モデル ID・版・日付・リージョンの表が主。models/gemini/<model>・models/partner-models/<vendor>/<model>・models/maas/<vendor>/<model> 等、
最後のセグメントに数字を含むもの）。brief により選定せず、母数と所在だけ数える。
REST 群: /reference/・/rest/・/rpc/・MCP のツール定義（reference/mcp）。ただし KEEP（reference/ 配下の手書きガイド）はコア。
samples 群: /samples/（prompt gallery の各サンプルを含む）。
connector は Gemini Enterprise のサードパーティ・Google Workspace 別のコネクタページ（gemini/enterprise/docs/connectors/<vendor>/...）。共通の手順（connect-*・configure-*・create-* 等）はコア。"""
import os, re, sys
KEEP = re.compile(r"^gemini-enterprise-agent-platform/reference/models/[^/]+$|^gemini-enterprise-agent-platform/reference/(use-agent-platform-mcp|express-mode)$|^gemini-enterprise-cx/cx-agent-studio/reference/(region|language|export|python)$|^gemini-enterprise-cx/cx-agent-studio/tool/mcp$")
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
RULES = [
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)"),
    ("samples", r"/samples(/|$)|/samples-[a-z]|/prompt-gallery/"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins"),
    ("versioned", r"^gemini-enterprise-cx/insights/bigquery-v(?!19-)\d+-schema$|previous-generation|/deprecations(/|$)|archived|/archive(/|$)|/v\d+\.\d+(\.x)?(/|$)"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$"),
    ("quotas", r"/quotas$|-quotas$|/throughput-quota$"),
    ("asset", r"/google[0-9a-f]{16}$|\.(pdf|png|svg|jpg|gif|txt|yaml|json|ipynb)$|/includes(/|$)|/shared/___|/images(/|$)|//"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index|blog|glossary)$|/learn(/|$)|^[\w-]+$|^gemini/(docs|enterprise/docs)$|^generative-ai-app-builder/docs$"),
    ("connector", r"^gemini/enterprise/docs/connectors/(?!(configure-|connect-|create-|introduction-|manage|prepare-|troubleshoot-|data-cloud-|custom-connector$|custom-mcp-server))[^/]+(/|$)"),
    ("modelcard", r"^gemini-enterprise-agent-platform/models/(gemini|imagen|veo|lyria|chirp|vto|partner-models/[\w-]+|maas/[\w-]+|open-models/[\w-]+)/[\w.-]*\d[\w.-]*$|^gemini-enterprise-agent-platform/models/(gemini|imagen|veo|lyria)/[\w.-]*\d"),
]
for l in open(sys.argv[1]):
    p = l.strip()
    if not p: continue
    if p in MOVED: print(f"moved\t{p}"); continue
    g = "core" if KEEP.match(p) else next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    print(f"{g}\t{p}")
