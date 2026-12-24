---
source: https://docs.cloud.google.com/managed-spark/docs/serverless-overview
---

# Managed Service for Apache Spark serverless overview

Managed Service for Apache Spark serverless runs Spark workloads without provisioning or managing a cluster. There are two ways to run workloads: batch workloads and interactive sessions.

## Signature / Usage

### Submit a batch workload

Batch workloads can be submitted with the Google Cloud console, the Google Cloud CLI or the REST API. The workload runs on managed compute infrastructure and autoscales resources as needed. Charges apply only to the time when the workload is executing (see the pricing page: https://cloud.google.com/products/managed-service-for-apache-spark/pricing).

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --version=3.0 \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    -- 1000
```

### Schedule batch workloads

A Spark batch workload can be scheduled as part of an Airflow or Managed Service for Apache Airflow workflow using an Airflow batch operator (https://airflow.apache.org/docs/apache-airflow-providers-google/stable/operators/cloud/dataproc.html#create-a-batch). See "Run Managed Service for Apache Spark serverless workloads with Managed Airflow" at https://docs.cloud.google.com/composer/docs/composer-2/run-dataproc-workloads.

### Create an interactive session

Interactive sessions let you write and run code in Jupyter notebooks (runtime `4.0` doesn't support Jupyter sessions; see Notes). A notebook session can be created in these ways:

- BigQuery Studio notebooks: a BigQuery Python notebook creates a Spark-Connect-based interactive session. Each BigQuery notebook can have only one active session associated with it.
- The JupyterLab plugin: create multiple Jupyter notebook sessions from templates that you create and manage. Installed on a local machine or Compute Engine VM, it adds cards for different Spark kernel configurations on the JupyterLab launcher page. The launcher page can also create Managed Service for Apache Spark clusters, submit jobs to clusters and view Google Cloud and Spark logs.
- Google Cloud Data Agent Kit: manages the data workload lifecycle in an IDE, with support for Managed Service for Apache Spark (develop code, create interactive sessions and build pipelines from VS Code or a supported agentic CLI).

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/serverless-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch (the source page has no code block).
- Batch workload types: PySpark, Spark SQL, Spark R (not supported in runtime `4.0`) and Spark (Java or Scala). Spark properties can be specified when you submit a batch workload.
- Security compliance: serverless workloads adhere to all data residency, CMEK, VPC-SC and other security requirements that Managed Service for Apache Spark is compliant with.
- Naming: this product was formerly Dataproc Serverless / Google Cloud Serverless for Apache Spark. The gcloud group stays `dataproc`, the API stays `dataproc.googleapis.com`, and IAM roles stay `roles/dataproc.*`. Release notes (https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28) announce on April 03, 2026 that Dataproc and Google Cloud Serverless for Apache Spark are unified in the console under the Managed Service for Apache Spark brand.
- The source also shows a video link.

### Runtime versions

Serverless runtime versions (not cluster image versions), retrieved 2026-12-24.

| Runtime version | Supported until | Available until |
|---|---|---|
| 4.0 LTS | 2029/04/30 | 2031/04/30 |
| 3.0 | 2027/01/31 | 2029/01/31 |
| 2.3 LTS | 2027/11/26 | 2029/11/26 |
| 2.2 LTS (default) | 2027/03/31 | 2029/03/31 |
| 1.2 LTS | 2027/03/31 | 2029/03/31 |

- Runtime subminor version pinning is not supported. Subminor serverless runtimes `1.2.94`, `2.2.94` and `2.3.47` were announced on December 16, 2026.
- **Breaking, serverless runtimes `1.2.93` and `2.2.93` (December 10, 2026):** OpenLineage is upgraded from `1.10.3` to `1.49.2`. The default lineage transport changes from `datacatalog` to `gcplineage`, and the `datacatalog` and `kinesis` transports are removed: workloads that set `spark.openlineage.transport.type` to either of them must migrate to `gcplineage`. Process naming (`processId` normalization) and run attributes (moved from `environment-properties` to `gcp_dataproc`) use the OpenLineage `1.23` and later format.
- **Breaking, serverless runtimes `1.2.94`, `2.2.94` and `2.3.47` (December 16, 2026):** `jupyterlab` is upgraded from `4.5.11` to `4.6.4` and `notebook` from `7.5.6` to `7.6.3`; on `1.2.94` and `2.2.94`, rebuilding custom source JupyterLab extensions requires Node.js 20.19 or later, or 22.12 or later. `soupsieve` is upgraded from `2.9` to `4.0.1`: CSS selectors no longer descend into HTML `<template>` elements unless called directly on the `<template>` tag. On `2.3.47`, `keras` is upgraded from `3.11.2` to `3.15.1` with stricter `safe_mode` deserialization defaults for models with `Lambda`, `TorchModuleWrapper`, `TFSMLayer` or external links (pass `safe_mode=False` for trusted models). `nvidia-container-toolkit` is upgraded from `1.13.4-1` to `1.20.2-1`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versions/serverless-versions (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 10 and 16, 2026 entries)

### Runtime 4.0 defaults

- Batch workloads run in the premium tier unless `dataproc.tier` is `standard`, and premium tier workloads are charged at the premium DCU rate. Interactive sessions always run in the premium tier.
- Premium tier batch workloads use Lightning Engine by default (opt out with `spark.dataproc.engine=default`). Interactive sessions don't use it by default.
- Drivers and executors use the `highmem` memory shape (7.75 GiB per vCPU) by default.
- The Lakehouse runtime catalog is the default Spark catalog.
- Workloads that don't use GPUs consume the Data Compute Units quota instead of Compute Engine CPU and disk quotas.
- When you omit a subnetwork in the gcloud CLI or the API, a Google-managed VPC network with an internal IPv6-only subnetwork is used (see [network-serverless.md](./network-serverless.md)).
- Not supported: SparkR batches, Jupyter sessions, the Persistent History Server, staging buckets, the compute and disk tier properties, and the off-heap memory properties (`spark.memory.offHeap.enabled`, `spark.memory.offHeap.size`).
- The default TTL is 1 hour for batch workloads and interactive sessions (see [spark-batch.md](./spark-batch.md)).
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0 (retrieved 2026-12-24)

## Related

- [spark-batch.md](./spark-batch.md)
- [tiers.md](./tiers.md)
- [create-serverless-sessions-templates.md](./create-serverless-sessions-templates.md)
- [spark-connect-client.md](./spark-connect-client.md)
