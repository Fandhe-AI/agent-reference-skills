---
source: https://docs.cloud.google.com/dataflow/docs/guides/templates/provided-templates
---

# Google-provided Dataflow templates

Google provides open source Dataflow templates (https://github.com/GoogleCloudPlatform/DataflowTemplates) that you can use instead of writing pipeline code. Container images for these templates are hosted at `gcr.io/dataflow-templates`. The source lists the templates in three groups: streaming, batch and utility (see Notes).

## Signature / Usage

The source page only lists templates; each linked template page documents its own parameters and run commands. Google-managed template jobs run on Dataflow Prime by default; the source says to set the `enable_prime` Dataflow service option to `false` when you run the template. The Dataflow Prime page shows the option in this form (Python SDK 2.29.0 or later pipeline option):

```text
--dataflow_service_options=enable_prime=false
```

## Notes

- Streaming templates (Templates for processing data continuously):
  - [Bigtable change streams to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-bigtable-change-streams-to-bigquery)
  - [Bigtable change streams to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-bigtable-change-streams-to-pubsub)
  - [Spanner change streams to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-change-streams-to-bigquery)
  - [Spanner change streams to Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-change-streams-to-cloud-storage)
  - [Spanner change streams to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-change-streams-to-pubsub)
  - [Datastream to BigQuery (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/datastream-to-bigquery)
  - [Datastream to Spanner](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/datastream-to-cloud-spanner)
  - [Datastream to MySQL or PostgreSQL (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/datastream-to-sql)
  - [Data Masking/Tokenization from Cloud Storage to BigQuery (using Cloud DLP)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/dlp-text-to-bigquery)
  - [JMS to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/jms-to-pubsub)
  - [Kafka to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/kafka-to-bigquery)
  - [Kafka to Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/kafka-to-gcs)
  - [Kafka to Kafka](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/kafka-to-kafka)
  - [MongoDB to BigQuery (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/mongodb-change-stream-to-bigquery)
  - [MQTT to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/mqtt-to-pubsub)
  - [Change Data Capture from MySQL to BigQuery (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/mysql-change-data-capture-to-bigquery)
  - [Pub/Sub Avro to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-avro-to-bigquery)
  - [Pub/Sub Proto to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-proto-to-bigquery)
  - [Pub/Sub Proto to BigQuery with Python UDF](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-proto-to-bigquery-python-udf)
  - [Pub/Sub Subscription to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-subscription-to-bigquery)
  - [Pub/Sub to Avro Files on Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-avro)
  - [Pub/Sub to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-bigquery)
  - [Pub/Sub to BigQuery with Python UDF](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-bigquery-python-udf)
  - [Pub/Sub to Datadog](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-datadog)
  - [Pub/Sub to Elasticsearch](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-elasticsearch)
  - [Pub/Sub to Java Database Connectivity (JDBC)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-jdbc)
  - [Pub/Sub to MongoDB](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-mongodb)
  - [Pub/Sub to MongoDB with Python UDF](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-mongodb-python-udf)
  - [Pub/Sub to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-pubsub)
  - [Pub/Sub to Redis](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-redis)
  - [Pub/Sub to Splunk](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-splunk)
  - [Pub/Sub Topic or Subscription to Text Files on Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-topic-subscription-to-text)
  - [Pub/Sub Topic to Text Files on Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-topic-to-text)
  - [Spanner change streams to any source database](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/spanner-to-sourcedb)
  - [Text Files on Cloud Storage to BigQuery (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/text-to-bigquery-stream)
  - [Cloud Storage text files to BigQuery with Python UDF](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/text-to-bigquery-stream-python-udf)
  - [Text files on Cloud Storage to Pub/Sub (Stream)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/text-to-pubsub-stream)
- Batch templates (Templates for processing data in bulk):
  - [AstraDB to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/astradb-to-bigquery)
  - [Cloud Storage Avro to Bigtable](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/avro-to-bigtable)
  - [Cloud Storage Avro to Spanner](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/avro-to-cloud-spanner)
  - [Cloud Storage Avro to Spanner Data Validation](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/avro-to-spanner-dv)
  - [BigQuery to Bigtable](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-bigtable)
  - [BigQuery to Clickhouse](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-clickhouse)
  - [BigQuery to Elasticsearch](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-elasticsearch)
  - [BigQuery to MongoDB](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-mongodb)
  - [BigQuery export to Parquet (via Storage API)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-parquet)
  - [BigQuery to Cloud Storage TFRecords](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigquery-to-tfrecords)
  - [Bigtable change streams to Vertex AI Vector Search](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-change-streams-to-vector-search)
  - [Bigtable to Cloud Storage Avro](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-to-avro)
  - [Bigtable to Cloud Storage JSON](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-to-json)
  - [Bigtable to Cloud Storage Parquet](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-to-parquet)
  - [Bigtable to Cloud Storage SequenceFile](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-to-sequencefile)
  - [Bigtable to Vertex AI Vector Search files on Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bigtable-to-vector-embeddings)
  - [Apache Cassandra to Bigtable](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cassandra-to-bigtable)
  - [Spanner to Cloud Storage Avro](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-to-avro)
  - [Spanner to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-to-bigquery)
  - [Spanner to Cloud Storage Text](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-to-cloud-storage)
  - [Spanner to Vertex AI Vector Search files on Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-to-vertex-vector-search)
  - [Cloud Storage CSV files to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-csv-to-bigquery)
  - [Cloud Storage Text to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-bigquery)
  - [Cloud Storage text files to BigQuery with Python UDF](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-bigquery-python-udf)
  - [Cloud Storage Text to Spanner](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-cloud-spanner)
  - [Cloud Storage Text to Datastore](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-datastore) \[Deprecated\]
  - [Cloud Storage to Elasticsearch](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-elasticsearch)
  - [Cloud Storage Text to Firestore (Datastore mode)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-firestore)
  - [Cloud Storage Text to Pub/Sub (Batch)](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/cloud-storage-to-pubsub)
  - [Datastore to Cloud Storage Text](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/datastore-to-cloud-storage) \[Deprecated\]
  - [Firestore (Datastore mode) to Cloud Storage Text](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/firestore-to-cloud-storage)
  - [Google Ads to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/google-ads-to-bigquery)
  - [Google Cloud to Neo4j](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/google-cloud-to-neo4j)
  - [JDBC to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/jdbc-to-bigquery)
  - [JDBC to Pub/Sub](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/jdbc-to-pubsub)
  - [MongoDB to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/mongodb-to-bigquery)
  - [MySQL to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/mysql-to-bigquery)
  - [Oracle to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/oracle-to-bigquery)
  - [Cloud Storage Parquet to Bigtable](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/parquet-to-bigtable)
  - [PostgreSQL to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/postgresql-to-bigquery)
  - [Cloud Storage SequenceFile to Bigtable](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/sequencefile-to-bigtable)
  - [Any Source DB to Spanner](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/sourcedb-to-spanner)
  - [SQL Server to BigQuery](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/sqlserver-to-bigquery)
- Utility templates:
  - [Bulk Compress Cloud Storage Files](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bulk-compress-cloud-storage)
  - [Bulk Decompress Cloud Storage Files](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/bulk-decompress-cloud-storage)
  - [Datastore Bulk Delete](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/datastore-bulk-delete) \[Deprecated\]
  - [File Format Conversion](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/file-format-conversion)
  - [Firestore (Datastore mode) Bulk Delete](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/firestore-bulk-delete)
  - [Streaming Data Generator to Pub/Sub, BigQuery, and Cloud Storage](https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/streaming-data-generator)
- Starting August 4, 2025, Google-managed template jobs run on Dataflow Prime by default. To run on standard Dataflow, set the `enable_prime` Dataflow service option to `false` (`enable_prime=false`) when you run the template.
- The \[Deprecated\] markers are copied from the source index.
- To get started the source points to the WordCount sample template; to create your own template see extending templates.
- Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/enable-dataflow-prime (the Python SDK 2.29.0 or later form; Java uses `--dataflowServiceOptions=enable_prime=false`, Go `--dataflow_service_options=enable_prime=false`). The template list page itself has no code.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/templates/provided-templates (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The template images at `gcr.io/dataflow-templates` are Google-owned `gcr.io` images. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition).

## Related

- [dataflow-templates.md](./dataflow-templates.md)
- [create-template-udf.md](./create-template-udf.md)
- [running-templates.md](./running-templates.md)
