"""denom.py / lines.py 共用のプロダクト分類（正規表現・表示名・担当スキル（案）・表示用の接頭辞）。先に当たったものを採る。
担当スキルは本選定の推奨案（data-pipelines-selection.md の「分割判断」）。data-agent-kit/ は担当未定で数のみ。"""
import re
P = "gcp-data-pipelines"
PRODS = [
 (r"^dataflow/docs/(guides/data-pipelines|audit-logging-data-pipeline|reference/data-pipelines)(/|$)", "Data Pipelines（datapipelines、Dataflow の定期実行パイプライン）", P, "dataflow/docs/guides/data-pipelines・audit-logging-data-pipeline"),
 (r"^dataflow(/|$)", "Dataflow", P, "dataflow/"),
 (r"^managed-spark/docs/(serverless-overview|faq-serverless|concepts/[\w-]*serverless[\w-]*|concepts/personas-and-serverless-iam-roles|concepts/serverless-spark-compare|guides/[\w-]*serverless[\w-]*|guides/spark-batch|quickstarts/spark-batch|guides/spark-connect-client|support/batch-session-creation-failures|concepts/versions/)", "Managed Service for Apache Spark: Serverless（旧 Dataproc Serverless / Google Cloud Serverless for Apache Spark。batch・session）", P, "managed-spark/docs/（serverless 系）"),
 (r"^managed-spark/docs/(guides/dpgke|concepts/gke-overview)", "Managed Service for Apache Spark: on GKE（旧 Dataproc on GKE）", P, "managed-spark/docs/guides/dpgke/・concepts/gke-overview"),
 (r"^(managed-spark|dataproc|dataproc-serverless)(/|$)", "Managed Service for Apache Spark: クラスタ（旧 Dataproc on Compute Engine）・共通", P, "managed-spark/（旧 dataproc/）"),
 (r"^dataproc-metastore(/|$)", "Dataproc Metastore", P, "dataproc-metastore/"),
 (r"^composer(/|$)", "Managed Service for Apache Airflow（旧 Cloud Composer）", P, "composer/"),
 (r"^orchestration-pipelines(/|$)", "Orchestration Pipelines（Managed Airflow 上、gcloud beta 専用）", P, "orchestration-pipelines/"),
 (r"^data-fusion(/|$)", "Cloud Data Fusion", P, "data-fusion/"),
 (r"^datastream(/|$)", "Datastream", P, "datastream/"),
 (r"^bigquery/docs/(use-spark|spark-procedures|connect-to-spark|orchestrate-dags|migration/external-metastore-lakehouse-migration)$", "BigQuery 側の Spark・Managed Airflow 連携・Dataproc Metastore からの移行（bigquery/docs/ の 5 件。gcp-bigquery の SKILL.md「対象外」が本スキルに委ねたページ）", P, "bigquery/docs/（5 件）"),
 (r"^data-agent-kit(/|$)", "Data Agent Kit（data-agent-kit/、担当未定・数のみ）", "未定", "data-agent-kit/"),
]
def prod(p):
    for rx, n, _, _ in PRODS:
        if re.search(rx, p): return n
    return "UNMATCHED"
def skill(p):
    for rx, _, sk, _ in PRODS:
        if re.search(rx, p): return sk
    return "UNMATCHED"
