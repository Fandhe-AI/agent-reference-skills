"""denom.py / lines.py 共用のプロダクト分類（正規表現・表示名・スキル・表示用の接頭辞）。先に当たったものを採る。
bigquery/docs の DTS 転送元別・Migration Service 移行元別はパスで判別できないため、devsite ナビ（navtree.tsv）の最上位見出しで判定する。\nそれ以外は「BigQuery 本体」にまとめ、ナビの大分類別の行数は selection の「BigQuery 本体のナビ大分類別」表で別に出す。"""
import os, re
D = "gcp-bigquery"; K = "gcp-knowledge-catalog"
PRODS = [
 (r"^bigquery/docs/reference/standard-sql/bigqueryml-", "GoogleSQL: BigQuery ML 構文（sqlref）", D, "bigquery/docs/reference/standard-sql/bigqueryml-*"),
 (r"^bigquery/docs/reference/standard-sql/graph-", "GoogleSQL: GQL（Graph、sqlref）", D, "bigquery/docs/reference/standard-sql/graph-*"),
 (r"^bigquery/docs/reference/standard-sql/[\w-]*functions", "GoogleSQL: 関数（sqlref）", D, "bigquery/docs/reference/standard-sql/*functions*"),
 (r"^bigquery/docs/reference/(standard-sql|legacy-sql|system-)", "GoogleSQL: 構文・データ型・DDL / DML / DCL ほか / legacy SQL / system variables・procedures（sqlref）", D, "bigquery/docs/reference/{standard-sql,legacy-sql,system-*}"),
 (r"^bigquery/docs/information-schema-(?!intro/)", "INFORMATION_SCHEMA ビュー（isref）", D, "bigquery/docs/information-schema-*"),
 (r"^bigquery/docs/reference/bq-cli-reference/", "bq コマンドラインツール リファレンス（cliref）", D, "bigquery/docs/reference/bq-cli-reference"),
 (r"^NAV:BigQuery Migration Service/", "BigQuery Migration Service（ナビの Migration source reference）", D, "bigquery/docs/migration/ ほか（ナビで判定）"),
 (r"^bigquery/docs/reference/", "BigQuery API / ライブラリ（REST 群 + KEEP の手書き）", D, "bigquery/docs/reference/"),
 (r"^NAV:BigQuery Data Transfer Service/", "BigQuery Data Transfer Service（ナビの Transfer source reference、転送元別）", D, "bigquery/docs/*-transfer 等（ナビで判定）"),
 (r"^bigquery/", "BigQuery 本体", D, "bigquery/（上記以外）"),
 (r"^(lakehouse|biglake)/", "Google Cloud Lakehouse（旧 BigLake）", D, "lakehouse/（旧 biglake/）"),
 (r"^dataform/docs/reference/dataform-", "Dataform CLI / core リファレンス（cliref）", D, "dataform/docs/reference/dataform-{cli,core}-reference"),
 (r"^dataform/", "Dataform", D, "dataform/"),
 (r"^dataprep/", "Dataprep by Trifacta（Google の docs なし）", D, "dataprep/"),
 (r"^gemini/(data-agents|docs/conversational-analytics-api)/", "Conversational Analytics API（Gemini Data Analytics、data agents）", D, "gemini/data-agents/conversational-analytics-api/（旧 gemini/docs/conversational-analytics-api/）"),
 (r"^(knowledge-catalog|dataplex)/", "Knowledge Catalog（旧 Dataplex Universal Catalog、Data Lineage を含む）", K, "knowledge-catalog/（旧 dataplex/）"),
 (r"^data-catalog/", "Data Catalog（Shutdown date: June 1, 2026）", K, "data-catalog/"),
]
NAV = {}
_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "navtree.tsv")
for _l in open(_f, encoding="utf-8"):
    _p, _b = _l.rstrip("\n").split("\t", 1); NAV[_p] = _b.split(" > ")[0]
def prod(p):
    q = "NAV:" + NAV[p] + "/" if p.startswith("bigquery/") and NAV.get(p) in ("BigQuery Migration Service", "BigQuery Data Transfer Service") else p + "/"
    for rx, n, _, _ in PRODS:
        if re.search(rx, q): return n
    return "UNMATCHED"
