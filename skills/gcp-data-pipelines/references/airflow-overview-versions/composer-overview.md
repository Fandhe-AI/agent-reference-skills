---
source: https://docs.cloud.google.com/composer/docs/composer-3/composer-overview
---

# Managed Airflow (Gen 3) overview

Managed Service for Apache Airflow ("Managed Airflow", formerly Cloud Composer) is a fully managed workflow orchestration service for creating, scheduling, monitoring, and managing workflow pipelines that span clouds and on-premises data centers. It is built on the Apache Airflow open source project and uses Python. This page covers Managed Airflow (Gen 3); Managed Airflow (Gen 2) and Managed Airflow (Legacy Gen 1) have their own versions of the page.

## Signature / Usage

### Create an environment (example)

```bash
gcloud composer environments create example-environment \
    --location us-central1 \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account ENVIRONMENT_SERVICE_ACCOUNT
```

## Options / Props

### Main components of an environment

| Component | Description |
|-----------|-------------|
| GKE cluster | Airflow schedulers, triggerers, and workers run as GKE workloads in a single cluster created for the environment and process and execute DAGs. The cluster also hosts other Managed Airflow components such as Composer Agent and Airflow Monitoring, which help manage the environment, gather logs for Cloud Logging, and gather metrics for Cloud Monitoring. |
| Airflow web server | Runs the Apache Airflow UI. |
| Airflow database | Holds the Apache Airflow metadata. |
| Cloud Storage bucket (environment's bucket) | Stores DAGs, logs, custom plugins, and data for the environment. |

### Airflow versions by generation

| Generation | Supported Airflow |
|------------|-------------------|
| Managed Airflow (Gen 3) | Airflow 2 and Airflow 3 |
| Managed Airflow (Gen 2) | Airflow 2 |
| Managed Airflow (Legacy Gen 1) | Airflow 1 and Airflow 2 |

### Airflow features available in Managed Airflow

| Feature | Notes |
|---------|-------|
| Airflow DAGs | Add, update, remove, or trigger in Google Cloud console or the native Airflow UI. |
| Airflow configuration options | Change defaults to custom values; some options are blocked and cannot be changed. |
| Airflow connections, Airflow UI, Airflow CLI | Native Airflow UI and CLI are available; CLI commands run through `gcloud`. |
| Custom plugins | Install custom Airflow operators, hooks, sensors, or interfaces. |
| Python dependencies | From the Python Package Index or a private package repository, including Artifact Registry repositories; plugins can be used if a dependency is not in the index. |
| Logging and monitoring | Task logs in the Airflow web interface and the `logs` folder of the environment's bucket; Cloud Monitoring logs and environment metrics. |

### Networking options

| Option |
|--------|
| Public IP and Private IP environments |
| Connecting an environment to your VPC network |
| Shared VPC environments |
| Configuring VPC Service Controls |

### Other features

| Feature |
|---------|
| Autoscaling environments |
| Development with local Airflow environments |
| Highly resilient environments |
| Environment snapshots |
| Agentic capabilities, including workflow failure investigations and read-only pre-upgrade DAG compatibility checks with Managed Airflow Agent |
| Data lineage integration with Knowledge Catalog |
| Encryption with customer-managed encryption keys (CMEK) |

### Zonal or regional environments

| Environment type | Airflow database | Airflow execution layer |
|------------------|------------------|-------------------------|
| Standard | Zonal; located in one of the zones in the specified region | Multi-zonal; Airflow components are distributed between several zones |
| Highly resilient (Highly Available) | Multi-zonal; the Cloud SQL component has a primary instance and a standby instance distributed between zones in the selected region | Multi-zonal; runs across at least two zones of the selected region |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/composer-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (the source page has no code block).
- Environments are self-contained Airflow deployments based on Google Kubernetes Engine; you can create one or more environments in a single project, in any supported region.
- Workflows are defined as DAGs (Directed Acyclic Graphs) in Python files; each task can prepare data for ingestion, monitor an API, send an email, or run a pipeline. DAGs run on a schedule, manually, or in response to events such as changes in a Cloud Storage bucket.
- You manage environments and DAGs through Google Cloud console, Google Cloud CLI, the Cloud Composer API, Terraform, the native Airflow UI, and Airflow CLI commands.
- Access control: security is managed at the project level with IAM roles; a person without project access or an appropriate Managed Airflow IAM role cannot access any environment. Airflow UI access control (based on the Apache Airflow Access Control model) is available in addition to IAM. In a Private IP environment, DAGs and Airflow components are fully isolated from the public internet.
- You control the Apache Airflow version of your environment and can upgrade it to a later Managed Airflow image. Each Managed Airflow release supports several Apache Airflow versions.
- It is not possible to use a user-provided database as the Airflow database, a self-managed GKE cluster as the environment cluster, or a user-provided container registry (Artifact Registry manages the image repositories).
- For production use cases, the source strongly recommends highly resilient environments.
- Naming: Cloud Composer is now Managed Service for Apache Airflow; Gen 3 / Gen 2 / Legacy Gen 1 correspond to Cloud Composer 3 / 2 / 1. The gcloud group stays `composer`.
- The source also shows a figure and links to the Console, Terraform and API pages; they are omitted here.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (retrieved 2026-12-24): image version of the borrowed create example.

## Related

- [environment-architecture.md](./environment-architecture.md)
- [composer-versioning-overview.md](./composer-versioning-overview.md)
- [environment-scaling.md](./environment-scaling.md)
- [run-apache-airflow-dag-gcloud.md](./run-apache-airflow-dag-gcloud.md)
