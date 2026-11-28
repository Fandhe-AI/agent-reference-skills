---
source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference
---

# Orchestration Pipelines DSL: pyspark, notebook and sql actions

Keys and examples of the `pyspark` (run a PySpark script), `notebook` (execute an `.ipynb` notebook through Papermill) and `sql` (execute SQL queries) actions of the Orchestration Pipelines YAML pipeline definition (model version `1.0`). Top-level keys, common action keys and the `python` action are in [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md); engine and framework keys are in [orchestration-pipelines-dsl-reference-engines-frameworks.md](./orchestration-pipelines-dsl-reference-engines-frameworks.md).

## Signature / Usage

### `pyspark` action on an existing cluster

```yaml
modelVersion: "1.0"
pipelineId: "dataproc-existing-cluster-script-pipeline-pyfiles"
description: "A pipeline with a Dataproc Existing cluster running a PySpark task with additional python files."
runner: "airflow"
owner: "data-eng-team"
tags: ["dataproc_create_batch", "example", "pyfiles"]
defaults:
  projectId: "example-project"
  location: "us-central1"
  executionConfig:
    retries: 0
triggers:
  - schedule:
      interval: "0 4 * * *"
      startTime: "2025-10-01T00:00:00"
      endTime: "2026-10-01T00:00:00"
      catchup: false
      timezone: "UTC"
actions:
  - pyspark:
      name: "run-pyspark-with-pyfiles-on-existing-cluster"
      engine:
        dataprocOnGce:
          existingCluster:
            clusterName: "example-dataproc-cluster"
            location: "us-central1"
            projectId: "example-project"
            impersonationChain: "example-account@example-project.iam.gserviceaccount.com"
      mainFilePath: "scripts/my_spark_job_with_pyfiles.py"
      pyFiles:
        - "data/lib1.py"
```

### `pyspark` action on serverless

```yaml
actions:
  - pyspark:
      name: "run-pyspark-on-dataproc-serverless"
      mainFilePath: "scripts/my_spark_job_with_pyfiles.py"
      pyFiles:
        - "data/lib1.py"
      engine:
        dataprocServerless:
          location: "us-central1"
          resourceProfile:
            inline:
              environmentConfig:
                executionConfig:
                  serviceAccount: "example-account@example-project.iam.gserviceaccount.com"
                  networkUri: "projects/example-project/global/networks/default"
              runtimeConfig:
                version: "2.3"
                properties:
                  spark.app.name: "run-notebook-on-dataproc-serverless"
                  spark.executor.instances: "2"
                  spark.driver.cores: "4"
```

### `notebook` action on serverless

```yaml
actions:
  - notebook:
      name: "run-notebook-on-dataproc-serverless"
      mainFilePath: "scripts/notebookWithArchivesCheck.ipynb"
      archiveUris:
        - "gs://example-bucket-additional-data/custom_venv.tar.gz"
      staging_bucket: "example-bucket-additional-data-additional-data"
      engine:
        dataprocServerless:
          location: "us-central1"
          resourceProfile:
            externalConfigPath: "gs://example-runner-bucket/data/batch-resource-profile.yml"
            overrides:
              runtimeConfig:
                properties:
                  spark.app.name: "run-notebook-on-dataproc-serverless"
                  spark.executor.instances: "2"
                  spark.driver.cores: "4"
```

### `sql` action on BigQuery

```yaml
actions:
  - sql:
      name: "run_bigquery_insert_job_create"
      query:
        inline: "CREATE TABLE IF NOT EXISTS `example-project.example_dataset.example_table` (id INT64, name STRING, timestamp TIMESTAMP );"
      engine:
        bigquery:
          location: "US"
  - sql:
      name: "run_bigquery_insert_job_select"
      query:
        path: "sql-scripts/count_rows.sql"
      engine:
        bigquery:
          location: "US"
          destinationTable: "example-project.example_dataset.example_table_query_results"
      dependsOn:
        - "run_bigquery_insert_job_create"
```

### `sql` action on serverless

```yaml
actions:
  - sql:
      name: "run-sql-on-dataproc"
      query:
        path: "sql-scripts/test_query.sql"
      engine:
        dataprocServerless:
          location: "us-central1"
          impersonationChain: "example-account@example-project.iam.gserviceaccount.com"
          resourceProfile:
            inline:
              runtimeConfig:
                properties:
                  spark.sql.catalog.bigquery: "com.google.cloud.spark.bigquery.BigQueryCatalog"
                  spark.sql.catalog.bigquery.project: "example-project"
                  dataproc.sparkBqConnector.version: "0.42.3"
```

## Options / Props

### Action-specific keys

| Action | Key | Description |
|--------|-----|-------------|
| `pyspark` | `mainFilePath` | Relative path to the PySpark script. |
| `pyspark` | `archiveUris` | List of archive URIs. |
| `pyspark` | `stagingBucket` | Cloud Storage bucket to use. |
| `pyspark` | `pyFiles` | List of Python files for the Spark job. |
| `pyspark` | `environment` > `requirements` > `path` | Python requirements file (PEP-508); has limitations. |
| `pyspark` | `engine` | `dataprocOnGce` > `existingCluster`, `dataprocOnGce` > `ephemeralCluster`, `dataprocServerless`. |
| `notebook` | `mainFilePath` | Relative path to the notebook file (an `.ipynb` notebook executed through Papermill). |
| `notebook` | `archiveUris`, `stagingBucket`, `environment`, `engine` | As for `pyspark`. |
| `sql` | `query` | `path` (file at a path relative to the deployment configuration file) or `inline` (has limitations). |
| `sql` | `engine` | `bigQuery`, `dataprocServerless`, `dataprocOnGce` > `existingCluster`, `dataprocOnGce` > `ephemeralCluster`. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The `dataprocServerless` example sets `dataproc.sparkBqConnector.version: "0.42.3"` and no runtime version. The Managed Service for Apache Spark Spark properties page marks `dataproc.sparkBqConnector.version` "Supported in 2.3 and earlier runtimes only" (https://docs.cloud.google.com/managed-spark/docs/concepts/spark-properties-serverless, retrieved 2026-11-28); the example is kept as the source writes it.
- Limitations of these actions (only one `requirements.txt` for all `pyspark` and `notebook` actions, no Windows package builds through `uv`, only prebuilt binaries, no `inline` query for `sql`) are listed in [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md).
- Source inconsistency (suspected key-name mismatches left verbatim, not settled by a verification source): the `notebook` example uses `staging_bucket` while the key list says `stagingBucket`; the engine text says `external_config_path` and `override` while the `notebook` example uses `externalConfigPath` and `overrides`.
- Source inconsistency: the `sql` key list says the `inline` query definition has limitations, and the limitations list says it "isn't supported", but the BigQuery `sql` example still uses `query: inline:`. Copied as written.
- Spark / Dataproc runtime version and Spark-BigQuery connector versions in examples (`version: "2.3"`, `0.42.3`) are copied as written.
- Blocks omitted to save space (they repeat the examples shown): the full pipeline examples for `pyspark` on an ephemeral cluster and for `sql` on an existing cluster and on an ephemeral cluster (the last two carry Spark-BigQuery connector `spark.jars` / metadata settings). The `pyspark` serverless, `notebook`, and both `sql` examples shown here are contiguous excerpts (their `actions:` section) of the source's full pipeline examples.
- Managed Service for Apache Spark was formerly Dataproc / Dataproc Serverless (gcloud group `dataproc`). BigQuery itself is covered by the `gcp-bigquery` skill.

## Related

- [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md)
- [orchestration-pipelines-dsl-reference-engines-frameworks.md](./orchestration-pipelines-dsl-reference-engines-frameworks.md)
- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)
