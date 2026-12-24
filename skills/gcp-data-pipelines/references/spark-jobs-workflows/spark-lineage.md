---
source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-lineage
---

# Spark data lineage

Enable data lineage (a Knowledge Catalog feature) for Managed Service for Apache Spark jobs at the project or cluster level. Jobs capture lineage events and publish them to the Data Lineage API through OpenLineage and the OpenLineage Spark plugin. Lineage is available for all jobs except SparkR and Spark streaming jobs, supports BigQuery, Cloud Storage and Lakehouse runtime catalog Apache Iceberg REST catalog tables, and is included with image versions `2.0.74`+, `2.1.22`+, `2.2.50`+, `2.3.1`+ and `3.0`.

## Signature / Usage

### Enable on a cluster

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --project PROJECT_ID \
    --region REGION \
    --properties 'dataproc:dataproc.lineage.enabled=true'
```

### Disable on a job

If lineage is enabled on the cluster, pass `spark.extraListeners` with an empty value when submitting the job:

```bash
gcloud dataproc jobs submit spark \
    --cluster=CLUSTER_NAME \
    --project PROJECT_ID \
    --region REGION \
    --class CLASS \
    --jars=gs://APPLICATION_BUCKET/spark-application.jar \
    --properties=spark.extraListeners=''
```

### Submit a Spark job with custom lineage identifiers

```bash
gcloud dataproc jobs submit spark \
    --cluster=CLUSTER_NAME \
    --project PROJECT_ID \
    --region REGION \
    --class CLASS \
    --jars=gs://APPLICATION_BUCKET/spark-application.jar \
    --properties=spark.openlineage.namespace=CUSTOM_NAMESPACE,spark.openlineage.appName=CUSTOM_APPNAME
```

### PySpark example (BigQuery to BigQuery)

Reads a public BigQuery table and writes a new table in an existing dataset, with a Cloud Storage bucket for temporary storage. Replace `BUCKET` (existing bucket) and `PROJECT_ID`, `DATASET`, `TABLE` (existing dataset, new table that must not exist).

Adapted (not in the official docs): the bucket line ends with a backtick (`` 'gs://BUCKET` ``), which is a Python syntax error; the string is closed with a single quote.

```python
#!/usr/bin/env python

from pyspark.sql import SparkSession
import sys

spark = SparkSession \
  .builder \
  .appName('LINEAGE_BQ_TO_BQ') \
  .getOrCreate()

bucket = 'gs://BUCKET'
spark.conf.set('temporaryCloudStorageBucket', bucket)

source = 'bigquery-public-data:samples.shakespeare'
words = spark.read.format('bigquery') \
  .option('table', source) \
  .load()
words.createOrReplaceTempView('words')

word_count = spark.sql('SELECT word, SUM(word_count) AS word_count FROM words GROUP BY word')

destination_table = 'PROJECT_ID:DATASET.TABLE'
word_count.write.format('bigquery') \
  .option('table', destination_table) \
  .save()
```

## Options / Props

### Project-level custom metadata

| Key | Value |
|-----|-------|
| `DATAPROC_LINEAGE_ENABLED` | `true` (set `false` to disable at the project level) |
| `DATAPROC_CLUSTER_SCOPES` | `https://www.googleapis.com/auth/cloud-platform`; necessary only for `2.0` image version clusters, set automatically on `2.1` and later |

## Notes

- `dataproc:dataproc.lineage.enabled`: set to `true` or `false` when you create the cluster; the cluster-level setting overrides the project-level setting.
- `spark.extraListeners`: pass it with an empty value (`''`) when you submit a job to disable lineage on that job.
- `spark.openlineage.namespace` and `spark.openlineage.appName`: optional, used to uniquely identify the job; defaults are the project ID (`PROJECT_ID`) and `spark.app.name`.
- Roles for a custom VM service account (grant the minimum for your use case): Dataproc Worker (`roles/dataproc.worker`) is the standard data plane role and already includes `datalineage.locations.processOpenLineageMessage`, which the OpenLineage Spark plugin uses to publish lineage events, so no extra Data Lineage role is needed if the service account has it (the default VM service account has it); Data Lineage Events Producer (`roles/datalineage.producer`) is the minimum standalone role to publish lineage events, granted if the service account lacks Dataproc Worker; Data Lineage Editor (`roles/datalineage.editor`) also edits and deletes lineage processes and events, more than standard pipelines need, required only if workloads must modify existing lineage metadata; Data Lineage Administrator (`roles/datalineage.admin`) grants full administrative access and is not required for cluster service accounts.
- Users who view lineage in Knowledge Catalog or the console need Data Lineage Viewer (`roles/datalineage.viewer`); it is not intended for the cluster service account.
- Enable the Data Lineage API (`datalineage.googleapis.com`) in the project before use. The source announces an upcoming change (see the Managed Service for Apache Spark release notes) that makes Spark lineage available automatically when the Data Lineage API is enabled, without project or cluster level settings.
- A cluster-level setting overrides the project-level setting: if lineage is disabled for the project but enabled on the cluster, supported jobs on the cluster have lineage enabled.
- Disabling lineage ingestion for Managed Service for Apache Spark in Knowledge Catalog overrides all other lineage settings.
- After cluster creation you cannot disable Spark data lineage on the cluster; recreate the cluster with `dataproc:dataproc.lineage.enabled` set to `false`.
- Clusters on image version `2.0` need the `cloud-platform` VM access scope; `2.1` and later have it enabled.
- Corrected from the official docs: the PySpark example has `` bucket = 'gs://BUCKET` `` (the string is opened with `'` and closed with a backtick).
- Browsing lineage graphs and the Data Lineage API are covered by the `gcp-knowledge-catalog` skill; enabling lineage from Spark stays here.
- Formerly called Dataproc; the gcloud group stays `dataproc`, the property prefix stays `dataproc:`.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-lineage (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

### OpenLineage versions

- Cluster images `2.2.93` and `2.3.42` update OpenLineage from `1.49.1` to `1.49.2`.
- Serverless runtimes `1.2.93` and `2.2.93` move from OpenLineage `1.10.3` to `1.49.2` with breaking transport changes; see [serverless-overview.md](../spark-serverless/serverless-overview.md#runtime-versions).
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 10 and 16, 2026 entries)

## Related

- [submit-job.md](./submit-job.md)
- [life-of-a-job.md](./life-of-a-job.md)
