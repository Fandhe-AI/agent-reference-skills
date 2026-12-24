---
source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-bigquery-connector
---

# Use the spark-bigquery-connector with Managed Service for Apache Spark

The spark-bigquery-connector reads and writes BigQuery data from PySpark (batch workloads and interactive sessions). It uses the BigQuery Storage API when reading. This tutorial submits a PySpark wordcount batch workload that reads a public table and writes the result to BigQuery.

## Signature / Usage

### Create the dataset and bucket

```bash
bq mk wordcount_dataset
```

```bash
gcloud storage buckets create gs://BUCKET_NAME
```

### wordcount.py

```python
#!/usr/bin/python
"""BigQuery I/O PySpark example."""
from pyspark.sql import SparkSession

spark = SparkSession \
  .builder \
  .appName('spark-bigquery-demo') \
  .getOrCreate()

# Cloud Storage bucket used by the connector for temporary BigQuery
# export data.
bucket = "BUCKET_NAME"
spark.conf.set('temporaryGcsBucket', bucket)
# Enable reading from BigQuery views and materializing query results.
spark.conf.set('viewsEnabled', 'true')
spark.conf.set('materializationDataset', 'wordcount_dataset')

# Load data from BigQuery.
words = spark.read.format('bigquery') \
  .load('bigquery-public-data.samples.shakespeare')
words.createOrReplaceTempView('words')

# Perform word count.
word_count = spark.sql(
    'SELECT word, SUM(word_count) AS word_count FROM words GROUP BY word')
word_count.show()
word_count.printSchema()

# Save the data to BigQuery
word_count.write.format('bigquery') \
  .save('wordcount_dataset.wordcount_output')
```

### Submit the batch workload

```bash
gcloud dataproc batches submit pyspark wordcount.py \
    --region=REGION \
    --deps-bucket=BUCKET_NAME
```

## Notes

- On runtime `3.0` and later, remove the bundled connector with `dataproc.artifacts.remove=spark-bigquery-connector` and add the connector JAR for the runtime's Spark version with the `jars` parameter (`spark.jars` property). On runtime `4.0`, replacing the connector with `--jars` works with the default Lightning Engine runtime but isn't supported yet with the `native` runtime (`spark.dataproc.lightningEngine.runtime=native`). On `4.0`, a batch that adds a connector JAR without removing the pre-installed one fails (https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0, retrieved 2026-12-24).
- `dataproc.sparkBqConnector.version` (Spark property, runtime `2.3` and earlier): updates the installed BigQuery connector version (see Other Spark properties on the Spark properties page). The Spark properties page marks it "Supported in 2.3 and earlier runtimes only" (https://docs.cloud.google.com/managed-spark/docs/concepts/spark-properties-serverless, retrieved 2026-11-28).
- Billing: by default the project associated with the credentials or service account is billed for API usage; to bill a different project set `spark.conf.set("parentProject", "<BILLED-GCP-PROJECT>")`, or add `.option("parentProject", "<BILLED-GCP-PROJECT>")` to a read or write operation.
- In `wordcount.py`, `temporaryGcsBucket` is the Cloud Storage bucket used by the connector for temporary BigQuery export data, and `viewsEnabled` / `materializationDataset` enable reading from BigQuery views and materializing query results.
- The connector is installed in all supported Managed Service for Apache Spark runtime versions. An unsupported runtime that does not install it (`Spark runtime 1.0`) needs the `jars` parameter pointing to a connector jar file (for example `spark-3.5-bigquery-version.jar`; jar files are listed in the GitHub releases of `GoogleCloudDataproc/spark-bigquery-connector`) when you submit a batch workload or run an interactive session. If the connector is not available at runtime, a `ClassNotFoundException` is thrown. Check the Managed Spark runtime releases page for the connector version in your runtime.
- Write sequence: the connector buffers data into temporary files in your Cloud Storage bucket, copies them into BigQuery in one operation, then deletes the temporary files after the load completes (also after the Spark application terminates). If deletion fails, delete leftovers manually; they are typically under `gs://BUCKET_NAME/.spark-bigquery-JOB_ID-UUID`.
- The tutorial uses billable components: Managed Service for Apache Spark, BigQuery, Cloud Storage.
- Managed Service for Apache Spark was formerly named Dataproc; the gcloud group is still `dataproc`.
- Omitted: the `--jars` batch example (its source block uses a `... other args` elision), the sample terminal output and the Console preview step.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-bigquery-connector (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

### Connector changes in serverless runtimes

- Serverless runtime `2.3.45` upgraded the connector from `0.42.3` to `0.46.2`, and `2.3.46` downgraded it to `0.42.5` to preserve `0.42.x` read and write behavior. Full query pushdown remains removed (`enablePushdownSession` has no effect). Serverless runtimes `1.2.93` and `2.2.93` (`0.36.4` to `0.36.6`) also remove full query pushdown.
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 3 and 10, 2026 entries)

## Related

- [bigquery.md](./bigquery.md)
- [use-spark.md](./use-spark.md)
