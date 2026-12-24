---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/connectors/bigquery
---

# BigQuery connectors for Spark and Hadoop

BigQuery connectors give Spark and Hadoop applications programmatic read and write access to BigQuery. Command-line access is not exposed. The spark-bigquery-connector on GitHub reads BigQuery data through the BigQuery Storage API.

## Signature / Usage

The source has no code of its own on this page. The following run of the `wordcount.py` example reads a BigQuery table into a Spark DataFrame and writes the result back with the Spark BigQuery connector data source (`format('bigquery')`):

```python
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

## Notes

- Available connectors: the Spark BigQuery Connector (`GoogleCloudDataproc/spark-bigquery-connector`) adds a Spark data source, which allows DataFrames to interact directly with BigQuery tables using Spark's `read` and `write` operations; the Hive BigQuery Connector (`GoogleCloudDataproc/hive-bigquery-connector`) adds a Storage Handler, which allows Apache Hive to interact directly with BigQuery tables using HiveQL syntax; the Hadoop BigQuery Connector (`GoogleCloudDataproc/hadoop-connectors`) allows Hadoop mappers and reducers to interact with BigQuery tables using abstracted versions of the `InputFormat` and `OutputFormat` classes. The Hadoop BigQuery connector for Hadoop MapReduce is not supported.
- Charges besides BigQuery usage fees: Cloud Storage (the connector downloads data into a Cloud Storage bucket before or during job execution; the data is deleted after the job completes successfully; check your Cloud Storage account and remove unneeded temporary files); Storage Read API (when requests originate from Managed Service for Apache Spark serverless or BigQuery stored procedures for Apache Spark, streaming read costs are delegated to the connector at no additional charge, and standard network egress charges still apply if data is read across regions; when requests originate from cluster-based Apache Spark workloads, such as Managed Service for Apache Spark on clusters or Apache Spark on GKE, standard Storage Read API pricing applies).
- The source recommends the Spark BigQuery Connector over the Hadoop BigQuery connector for improved performance.
- Managed Service for Apache Spark was formerly named Dataproc; Dataproc and Google Cloud Serverless for Apache Spark are unified under the Managed Service for Apache Spark brand.
- Prices are not copied; see the BigQuery and Cloud Storage pricing pages.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/spark-bigquery-connector (a contiguous run of the `wordcount.py` block; the full script and the `gcloud dataproc batches submit pyspark` command are on the spark-bigquery-connector page).
- The source also links the Spark example, a Java MapReduce example, the Hive BigQuery connector page and a Console walkthrough.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/connectors/bigquery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### Query pushdown in newer cluster images

- Cluster images `2.2.93` and `2.3.42` ship Spark BigQuery connector `0.34.2` and `0.42.5`. Both remove full query pushdown (`enablePushdownSession` has no effect); column projection and predicate pushdown remain supported.
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 16, 2026 entry)

## Related

- [spark-bigquery-connector.md](./spark-bigquery-connector.md)
- [spark-procedures.md](./spark-procedures.md)
- [cloud-storage.md](./cloud-storage.md)
