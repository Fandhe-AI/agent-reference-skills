"""Usage: python3 -I classify.py <paths.txt> -> "<group>\t<path>"（group は除外群名・moved・copy・notebook・core）。denom.py / 候補生成で共用。
moved は sitemap にあるがナビに無く、HTML が別のパスへ解決する旧パス（moved.tsv、probe.py で確認）で、候補に入れない。
copy は別 book・別パスに置かれた同じ本文の複製（copies.tsv、正本は候補に残す）。copies-manual.tsv は正本が他スキル（gcp-agent-platform の橋渡し）の選定にある対。
notebook はノートブック（Colab / GitHub の .ipynb）へのリンク集のページ: Experiments の "Notebook tutorials"（experiments/user-journey/）、
各機能の notebooks 一覧（featurestore/latest/notebooks・pipelines/notebooks・tutorials/jupyter-notebooks）、NAS の beginner tutorials（nas-tutorials）。brief の「ノートブック」に当たり、選定せず母数だけ数える。
relnotes には Workbench の image release notes（notebooks/workbench/instances/release-notes-image/、版ごとの木）を含める。
REST 群: /reference/・/rest/・/rpc/（Workbench の notebooks API・Colab Enterprise の colaboratory API・Vertex AI Vision の visionai API）。
versioned には版ごとのコンテナイメージ・同梱パッケージの表（machine-learning/supported-frameworks 3,772 行・training/pre-built-containers 3,600 行・predictions/pre-built-containers 225 行（推論用の版別イメージと各版のサポート終了日の表）。data-pipelines の versions-packages と同じ扱い）を含める。
KEEP はない（machine-learning/ の Google Cloud Pipeline Components・NAS の reference 相当のページは reference/ パスの外にあり、コア）。"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
COPY = {l.split("\t")[0] for l in open(H + "/copies.tsv") if l.strip()} if os.path.exists(H + "/copies.tsv") else set()
# copies-manual.tsv: 他スキル（gcp-agent-platform の橋渡し）の選定と同じ本文の複製を xskill.py で見つけて手で足した対（copies.py は本スキルのプール内しか比べない）
COPY |= {l.split("\t")[0] for l in open(H + "/copies-manual.tsv") if l.strip()} if os.path.exists(H + "/copies-manual.tsv") else set()
MOVED = {l.split("\t")[0] for l in open(H + "/moved.tsv") if l.strip()} if os.path.exists(H + "/moved.tsv") else set()
RULES = [
    ("REST", r"/(reference|rest|rpc)(/|$)|/api$|/apis?(/|$)|-api-reference$|/mcp(/|$)|/tools_list(/|$)"),
    ("samples", r"/samples(/|$)"),
    ("notebook", r"/experiments/user-journey/|/(featurestore/latest|pipelines)/notebooks$|/tutorials/jupyter-notebooks$|/neural-architecture-search/nas-tutorials$"),
    ("SLA", r"/sla(-[\w-]+)?(/|$)"),
    ("relnotes", r"release-notes|/changelogs?(/|$)|security-bulletins"),
    ("versioned", r"^gemini-enterprise-agent-platform/machine-learning/(supported-frameworks|(training|predictions)/pre-built-containers)$|previous-generation|/deprecations(/|$)|archived|/archive(/|$)"),
    ("pricing", r"pricing|/billing-questions$|/estimating-bills$|/cuds$"),
    ("quotas", r"/quotas(-[\w-]+)?$|-quotas$|/request-quotas$"),
    ("asset", r"\.(pdf|png|svg|jpg|gif|txt|yaml|json|ipynb)$|/includes(/|$)|/images(/|$)|//|/auth_success$|/google[0-9a-f]{16}$"),
    ("index", r"/(resources|get-support|getting-support|support|locations|downloads|troubleshooting-index|blog|glossary|tutorials|use-cases|how-to|media)$|^[\w-]+$|^[\w-]+/docs$|^gemini-enterprise-agent-platform/machine-learning$"),
]
for l in open(sys.argv[1]):
    p = l.strip()
    if not p: continue
    if p in MOVED: print(f"moved\t{p}"); continue
    g = next((n for n, r in RULES if re.search(r, p)), "core")
    if g == "core" and p in COPY: g = "copy"
    print(f"{g}\t{p}")
