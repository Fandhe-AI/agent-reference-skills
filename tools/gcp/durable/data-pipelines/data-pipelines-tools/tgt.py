"""data-pipelines の対象接頭辞（navcrawl / links / denom で共用）。
Dataflow（dataflow/。Data Pipelines は dataflow/docs/guides/data-pipelines）・Managed Service for Apache Spark（managed-spark/、旧 dataproc/・dataproc-serverless/ は managed-spark/docs へリダイレクト）・
Dataproc Metastore（dataproc-metastore/）・Managed Service for Apache Airflow（composer/、旧 Cloud Composer）・Cloud Data Fusion（data-fusion/）・Datastream（datastream/）・
Orchestration Pipelines（orchestration-pipelines/、Composer 上、gcloud beta 専用）。data-agent-kit/ は担当未定で数のみ。"""
import re
TGT = re.compile(r"^(dataflow|managed-spark|dataproc|dataproc-serverless|dataproc-metastore|composer|data-fusion|datastream|orchestration-pipelines)(/|$)")
COUNT_ONLY = re.compile(r"^(data-agent-kit)(/|$)")
