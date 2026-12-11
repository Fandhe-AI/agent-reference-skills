"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・provided・core）。denom.py / 候補生成で共用。
moved は sitemap にあるがナビに無く、HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認）で、候補に入れない。
copy は別 book・別パスに置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。
versioned は版別ページ: Managed Service for Apache Airflow の composer/docs/composer-1/・composer-2/ の木（現行の composer-3/ が正。brief の「版別ページ」）、
Managed Service for Apache Spark のイメージ版・ランタイム版ごとの一覧（concepts/versioning/image-release-*・image-version-lists・concepts/versions/*）、版ごとのプリインストール済みパッケージ表（composer/docs/versions-packages 128,672 行・dataflow/docs/concepts/sdk-worker-dependencies 16,747 行）、deprecations。
provided は 1 件 1 ページの個別群: Dataflow の Google 提供テンプレート別ページ（guides/templates/provided/<template>）・Managed Service for Apache Spark のテンプレート別ページ（docs/templates/<template>）・
Datastream のソース別（Google Cloud 外のホスティング・SaaS 別）の構成ページ（configure-amazon-*・configure-azure-*・configure-self-managed-*・configure-mongodb*・SaaS 等。共通の configure-your-source-*-database・Google Cloud 上のソース（Cloud SQL・AlloyDB・Spanner）と宛先は core）。選定せず母数だけ数える。
REST 群: /reference/・/rest/・/rpc/・MCP のツール定義（reference/mcp）。ただし KEEP（reference/ 配下の手書きガイド）はコア。"""
import os, re, sys
KEEP = re.compile(r"^data-fusion/docs/reference/(cdap-reference|replication-data-types|replication-ref|replication-schema-changes|sap-ariba-batch-source-reference)$|^dataflow/docs/reference/(flex-templates-base-images|pipeline-options|service-options)$|^managed-spark/docs/reference/libraries$|^orchestration-pipelines/reference/(orchestration-pipelines-dsl-reference|resource-types)$")
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
RULES = [
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)"),
    ("samples", r"/samples(/|$)|/notebooks/"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins"),
    ("versioned", r"^composer/docs/composer-[12](/|$)|^managed-spark/docs/concepts/versioning/(image-release-[\d.]+|image-version-lists)$|^managed-spark/docs/concepts/versions/|^composer/docs/versions-packages$|^dataflow/docs/concepts/sdk-worker-dependencies$|previous-generation|/deprecations(/|$)|archived|/archive(/|$)"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$|/cuds$"),
    ("quotas", r"/quotas(-[\w-]+)?$|-quotas$|/request-quotas$"),
    ("asset", r"\.(pdf|png|svg|jpg|gif|txt|yaml|json|ipynb)$|/includes(/|$)|/images(/|$)|//|/auth_success$"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index|blog|glossary|tutorials|use-cases|how-to|media)$|^[\w-]+$|^[\w-]+/docs$"),
    ("provided", r"^dataflow/docs/guides/templates/provided/|^managed-spark/docs/templates/(?!templates$)[\w-]+$|^datastream/docs/configure-(amazon|azure|self-managed|mongodb|pluggable|salesforce|servicenow|workday|dataverse)[\w-]*$"),
]
for l in open(sys.argv[1]):
    p = l.strip()
    if not p: continue
    if p in MOVED: print(f"moved\t{p}"); continue
    g = "core" if KEEP.match(p) else next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    print(f"{g}\t{p}")
