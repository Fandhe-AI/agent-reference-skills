---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/clusters-overview
---

# Managed Service for Apache Spark on clusters overview

Managed Service for Apache Spark on clusters lets you use open source data tools for batch processing, querying, streaming and machine learning, with automation to create clusters quickly, manage them easily and turn them off when not needed.

## Signature / Usage

### Create a cluster from the CLI

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-machine-type=MASTER_MACHINE_TYPE \
    --worker-machine-type=WORKER_MACHINE_TYPE
```

## Notes

- Advantages for clusters of three to hundreds of nodes: low cost (priced per virtual CPU in the cluster per hour on top of other Google Cloud resources, see the pricing page; preemptible instances; second-by-second billing with a one-minute minimum billing period); super fast (start, scale and shutdown take 90 seconds or less on average, versus five to 30 minutes on-premises or through IaaS providers); integrated with BigQuery, Cloud Storage, Bigtable, Cloud Logging and Cloud Monitoring; managed through the Google Cloud console, the Cloud SDK or the REST API, and clusters can be turned off when done; simple and familiar (move existing Spark, Hadoop, Pig and Hive projects without redevelopment).
- Ways to get started (quickstarts): REST API (create a cluster using a template), Cloud SDK, Google Cloud console and Cloud Client Libraries.
- For the open source (Hadoop, Spark, Hive, Pig) and Google Cloud connector versions supported, see the cluster image version lists (https://docs.cloud.google.com/managed-spark/docs/concepts/dataproc-versions).
- Naming: formerly Dataproc on Compute Engine. The gcloud group stays `dataproc`.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/create-cluster (the overview page has no code block; the master and worker machine types are optional but recommended there).
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/clusters-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [key-concepts.md](./key-concepts.md)
- [create-cluster.md](./create-cluster.md)
- [serverless-spark-compare.md](./serverless-spark-compare.md)
