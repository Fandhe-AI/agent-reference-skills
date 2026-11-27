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

Interactive sessions let you write and run code in Jupyter notebooks. A notebook session can be created in these ways:

- BigQuery Studio notebooks: a BigQuery Python notebook creates a Spark-Connect-based interactive session. Each BigQuery notebook can have only one active session associated with it.
- The JupyterLab plugin: create multiple Jupyter notebook sessions from templates that you create and manage. Installed on a local machine or Compute Engine VM, it adds cards for different Spark kernel configurations on the JupyterLab launcher page. The launcher page can also create Managed Service for Apache Spark clusters, submit jobs to clusters and view Google Cloud and Spark logs.
- Google Cloud Data Agent Kit: manages the data workload lifecycle in an IDE, with support for Managed Service for Apache Spark (develop code, create interactive sessions and build pipelines from VS Code or a supported agentic CLI).

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/serverless-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch (the source page has no code block).
- Batch workload types: PySpark, Spark SQL, Spark R and Spark (Java or Scala). Spark properties can be specified when you submit a batch workload.
- Security compliance: serverless workloads adhere to all data residency, CMEK, VPC-SC and other security requirements that Managed Service for Apache Spark is compliant with.
- Naming: this product was formerly Dataproc Serverless / Google Cloud Serverless for Apache Spark. The gcloud group stays `dataproc`, the API stays `dataproc.googleapis.com`, and IAM roles stay `roles/dataproc.*`. Release notes (https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28) announce on April 03, 2026 that Dataproc and Google Cloud Serverless for Apache Spark are unified in the console under the Managed Service for Apache Spark brand.
- The source also shows a video link.

## Related

- [spark-batch.md](./spark-batch.md)
- [tiers.md](./tiers.md)
- [create-serverless-sessions-templates.md](./create-serverless-sessions-templates.md)
- [spark-connect-client.md](./spark-connect-client.md)
