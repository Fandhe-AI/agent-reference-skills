"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・core・sqlref・cliref・isref）。denom.py / 候補生成で共用。
moved は sitemap にあるがナビに無く、HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認。dataplex/ → knowledge-catalog/ 等）で、候補に入れない。
copy は別 book に置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。
sqlref は GoogleSQL / legacy SQL リファレンス（bigquery/docs/reference/standard-sql/**・legacy-sql・system-variables・system-procedures）、
cliref は bq コマンドラインツールと Dataform CLI / Dataform core のリファレンス、isref は INFORMATION_SCHEMA ビューのページ（bigquery/docs/information-schema-*）。
3 群は機械生成の対象外のリファレンスで、母数と行数を別に数える（brief）。
MCP の tools_list・reference/mcp はツール定義のリファレンスとして REST 群に入れる。auditlogs のリファレンスも REST 群。
KEEP の <book>/docs/reference/libraries・BigQuery の odbc-jdbc-drivers・api-uploads・libraries-overview・reference/storage（Storage Read API のガイド）・reference/bigquery-dataframes（12 行のスタブ）・Dataform の reference/sample-scripts は手書きのページで、コアとして数える。information-schema-intro は概念の導入ページなのでコア。"""
import os, re, sys
KEEP = re.compile(r"^[\w-]+(/docs)?(/api)?/reference/libraries$|^bigquery/docs/reference/(odbc-jdbc-drivers|api-uploads|libraries-overview)$|^bigquery/docs/information-schema-intro$|^bigquery/docs/reference/(storage|bigquery-dataframes)$|^dataform/docs/reference/sample-scripts$")
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
RULES = [
    ("sqlref", r"^bigquery/docs/reference/(standard-sql|legacy-sql)(/|$)|^bigquery/docs/reference/system-(variables|procedures)$"),
    ("cliref", r"^bigquery/docs/reference/bq-cli-reference$|^dataform/docs/reference/dataform-(cli|core)-reference$"),
    ("isref", r"^bigquery/docs/information-schema-"),
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)"),
    ("samples", r"/samples(/|$)|/samples-[a-z]"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins"),
    ("versioned", r"previous-generation|/deprecations(/|$)|archived|/archive(/|$)|/v\d+\.\d+(\.x)?(/|$)"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$"),
    ("quotas", r"/quotas$"),
    ("asset", r"\.(pdf|png|svg|jpg|gif|txt|yaml|json)$|/includes(/|$)|/shared/___|/images(/|$)|//"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index)$|/learn(/|$)|^[\w-]+$"),
]
for l in open(sys.argv[1]):
    p = l.strip()
    if not p: continue
    if p in MOVED: print(f"moved\t{p}"); continue
    g = "core" if KEEP.match(p) else next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    print(f"{g}\t{p}")
