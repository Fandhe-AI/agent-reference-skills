---
source: https://docs.cloud.google.com/managed-spark/docs/overview/key-concepts
---

# Managed Service for Apache Spark key concepts

Explains the building blocks of Managed Service for Apache Spark: the serverless model (batches, interactive sessions, runtime profiles), the cluster-based model (clusters, jobs, workflow templates, autoscaling policies) and the container model (virtual clusters on GKE), plus the notebook and IDE integrations.

## Signature / Usage

### Create a cluster (cluster-based model)

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-machine-type=MASTER_MACHINE_TYPE \
    --worker-machine-type=WORKER_MACHINE_TYPE
```

## Notes

- Serverless model: batches (batch workloads, the serverless equivalent of a job; the service provisions resources on demand, runs the job and tears them down), interactive sessions (a live, on-demand environment for exploratory analysis, typically in a Jupyter notebook) and runtime profiles (called session templates in the Google Cloud CLI and Dataproc API; reusable settings such as compute tier, executor configuration, Spark properties and library dependencies).
- Cluster-based model: clusters (Google Cloud VMs running open-source frameworks such as Apache Spark and Apache Hadoop, with full control over size, machine types and configuration), jobs (a specific task such as a PySpark script or Hadoop query, submitted to the service; multiple jobs can be submitted to a cluster), workflow templates (a reusable definition that orchestrates a series of jobs with dependencies, on an existing cluster or an ephemeral cluster deleted after the workflow completes) and autoscaling policies (rules that add or remove worker machines based on cluster workload).
- Container model: Managed Service for Apache Spark on GKE deploys virtual clusters that provision node pools within a GKE cluster instead of separate master and worker VMs; jobs run as pods on these node pools, and the service manages the node pools and pod scheduling.
- Notebook and development environments: BigQuery Studio & Workbench (notebook environments that use a cluster or serverless session as the backend engine); the Managed Service for Apache Spark JupyterLab Plugin (`JupyterLabextension`, https://github.com/GoogleCloudDataproc/dataproc-jupyter-plugin, to browse, create and manage clusters and submit jobs from Jupyter); Google Cloud Data Agent Kit (manage the data workload lifecycle from an IDE: develop code, create interactive sessions and build pipelines from VS Code or a supported agentic CLI); the Managed Service for Apache Spark Connect Python Connector (handles authentication and endpoint configuration so a local Python environment can connect to a remote cluster through Spark Connect).
- Naming: Managed Service for Apache Spark was previously Dataproc / Google Cloud Serverless for Apache Spark (Dataproc Serverless). The gcloud group stays `dataproc`.
- Serverless pages are covered in the serverless category of this skill; this category covers cluster-based usage.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/create-cluster (the key-concepts page has no code block).
- Source: https://docs.cloud.google.com/managed-spark/docs/overview/key-concepts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [serverless-spark-compare.md](./serverless-spark-compare.md)
- [clusters-overview.md](./clusters-overview.md)
- [create-cluster.md](./create-cluster.md)
