"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・core）。denom.py / 候補生成で共用。
moved は sitemap / ナビにあるが HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認）で、候補に入れない。
copy は別 book・別パスに置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。
REST 群: /reference/・/rest/・/rpc/、javadoc 等の各言語のクライアントライブラリ API リファレンス。
KEEP（REST 群から外してコアに残す）: Apigee の手書きのポリシー・設定リファレンス（apigee/docs/api-platform/reference/**。prods の am-apigee-ref で別に数える）、
Apigee hybrid の overrides の設定プロパティ（hybrid/v1.17/reference/config-properties 等）、各 API の reference/api-overview。
versioned: Apigee hybrid の v1.17 以外の版（sitemap は v1.16・v1.4-sandbox、ナビには v1.x の旧版も）と latest/（v1.17 の what-is-hybrid と同文）・preview/（次版のプレビュー）、GDC connected の latest 以外の版（1.5.1〜1.13.0）、GDC air-gapped の 1.16、Kf の 2.11 以外の版、Apigee Adapter for Envoy の v1.x（v2.0.x が最新）、BigQuery Connector for SAP の 2.0（latest が最新）、deprecations ページ等。
cliref: Kf の CLI リファレンス（migrate/kf/docs/2.11/cli/kf-*、kf コマンド 1 つ 1 ページ）。"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
COPY |= {l.split("\t")[0] for l in open(H + "/copies-manual.tsv") if l.strip()} if os.path.exists(H + "/copies-manual.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
KEEP = re.compile(r"^apigee/docs/api-platform/reference/|^apigee/docs/hybrid/v1\.17/reference/|/docs/reference/(api-overview|service_apis_overview)$")
RULES = [
    ("versioned", r"^apigee/docs/hybrid/(v(?!1\.17(/|$))|latest/|preview/)|^distributed-cloud/connected/(?!latest(/|$))|^distributed-cloud/hosted/docs/(?!latest(/|$))|^migrate/kf/docs/(?!2\.11(/|$))|^apigee/docs/api-platform/envoy-adapter/v1\.|^sap/docs/bq-connector/2\.0(/|$)"),
    ("cliref", r"^migrate/kf/docs/2\.11/cli(/|$)"),
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)|/libs(/|$)|/javadoc(/|$)|/reference-index$"),
    ("samples", r"/samples(/|$)"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins|/release-notes-|/whats-new$|/service-announcements(-archive)?$|/release(/|$)"),
    ("versioned", r"previous-generation|/deprecations?(/|$)|/deprecation$|archived|/archive(/|$)|deprecated-notice$"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$|/cuds$|/billing$"),
    ("quotas", r"/quotas(-[\w-]+)?$|-quotas$|/request-quotas$|/limits$"),
    ("asset", r"\.(pdf|png|svg|jpg|gif|txt|yaml|json|ipynb|csv|zip)$|/includes(/|$)|/images(/|$)|//|/auth_success$|/google[0-9a-f]{16}$|/specsheets(/|$)|/___"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index|blog|glossary|tutorials|use-cases|how-to|media|case-studies)$|^[\w-]+$|^[\w-]+/docs$|^migrate/[\w-]+/docs$|^migrate/kf/docs/2\.11$|^distributed-cloud/[\w-]+/latest$|^distributed-cloud/hosted/docs/latest/(gdcag|appliance)$|/case-studies/"),
]
def group(p):
    if p in MOVED: return "moved"
    if KEEP.search(p) and not re.search(RULES[0][1], p): g = "core"
    else: g = next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    return g
if __name__ == "__main__":
    for l in open(sys.argv[1]):
        p = l.strip()
        if p: print(f"{group(p)}\t{p}")
