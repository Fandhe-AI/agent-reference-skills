"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・core）。denom.py / 候補生成で共用。
moved は sitemap / ナビにあるが HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認）で、候補に入れない。
copy は別 book・別パスに置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。copies-manual.tsv は正本が他スキルの選定にある対。
REST 群: /reference/・/rest/・/rpc/ と各言語のクライアントライブラリ API リファレンス（reCAPTCHA の Android / iOS クライアントの class 別ページ等）。
KEEP（REST 群から外してコアに残す）: Dialogflow CX / ES の reference/ 配下の手書きのページ（condition・json-export・system-entities・system-functions・
code-block-system-library・common-types・follow-up-intent-expressions・api-overview）、Live Stream / Transcoder の reference/drm、各 API の reference/api-overview。
versioned: Talent Solution の旧 API 版の木（job-search/v3/・job-search/v4beta1/、docs と libs）、deprecations ページ、previous-generation 等。"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
COPY |= {l.split("\t")[0] for l in open(H + "/copies-manual.tsv") if l.strip()} if os.path.exists(H + "/copies-manual.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
KEEP = re.compile(r"^dialogflow/(cx|es)/docs/reference/(condition|json-export|system-entities|system-functions|code-block-system-library|common-types|follow-up-intent-expressions|api-overview)$|"
                  r"^(livestream|transcoder)/docs/reference/drm$|/docs/reference/(api-overview|service_apis_overview)$")
RULES = [
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)|/libs(/|$)|/reference-index$"),
    ("samples", r"/samples(/|$)"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins|/release-notes-"),
    ("versioned", r"^talent-solution/job-search/(v3|v4beta1)/|previous-generation|/deprecations?(/|$)|/deprecation$|archived|/archive(/|$)"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$|/cuds$|/billing$"),
    ("quotas", r"/quotas(-[\w-]+)?$|-quotas$|/request-quotas$|/limits$"),
    ("asset", r"\.(pdf|png|svg|jpg|gif|txt|yaml|json|ipynb|csv|zip)$|/includes(/|$)|/images(/|$)|//|/auth_success$|/google[0-9a-f]{16}$"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index|blog|glossary|tutorials|use-cases|how-to|media|case-studies)$|^[\w-]+$|^[\w-]+/docs$|^dialogflow/(cx|es)/docs$|^gemini-enterprise-cx/(agent-assist|ai-commerce-search)$|^talent-solution/job-search/docs$|^vision/product-search/docs$|/case-studies/"),
]
def group(p):
    if p in MOVED: return "moved"
    if KEEP.search(p): g = "core"
    else: g = next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    return g
if __name__ == "__main__":
    for l in open(sys.argv[1]):
        p = l.strip()
        if p: print(f"{group(p)}\t{p}")
