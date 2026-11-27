---
source: https://docs.cloud.google.com/orchestration-pipelines/create-runner-environments
---

# Create runner environments

Each deployment environment must have a runner environment: a Managed Service for Apache Airflow (Managed Airflow) environment that executes the orchestration pipelines after deployment. This page covers prerequisites, the runner service account, creating the environment with gcloud, and optionally installing the `orchestration-pipelines` PyPI package.

## Signature / Usage

### Create a Managed Airflow environment

```bash
gcloud composer environments create example-runner \
  --location us-central1 \
  --image-version composer-3-airflow-3 \
  --service-account "example-account@example-project.iam.gserviceaccount.com"
```

### Recommended workloads configuration for Preview

You can scale it up or down later.

```bash
gcloud composer environments create example-runner \
  --location us-central1 \
  --image-version composer-3-airflow-3 \
  --service-account "example-account@example-project.iam.gserviceaccount.com" \
  --scheduler-cpu 2 \
  --scheduler-memory 8GB \
  --dag-processor-cpu 4 \
  --dag-processor-memory 8GB \
  --worker-cpu 4 \
  --worker-memory 8GB
```

### Install the Orchestration Pipelines package from PyPI (optional)

Use non-strict version requirements (`>=`); strict requirements (`==`) can cause package conflicts.

```bash
gcloud composer environments update example-runner \
    --location us-central1 \
    --update-pypi-package "orchestration-pipelines>=0.11.1"
```

## Options / Props

### Preinstalled package versions

The `orchestration-pipelines` package is preinstalled starting from these Managed Airflow versions:

| Image version |
|---------------|
| `composer-3-airflow-3.1.7-build.5` |
| `composer-3-airflow-2.11.1-build.1`, `composer-3-airflow-2.10.5-build.34`, and `composer-3-airflow-2.9.3-build.54` |
| `composer-2.16.11-airflow-2.11.1`, `composer-2.16.11-airflow-2.10.5` |

### Environment creation parameters

| Parameter | Description |
|-----------|-------------|
| Environment name | Any name, used later to deploy pipelines. Example: `example-runner`. |
| Image version | Managed Airflow and Airflow version. An alias to the default version can be used, for example `composer-3-airflow-3` or `composer-2-airflow-2`. |
| Location | Any location. Example: `us-central1`. |
| Service account | The service account created for this environment. |

### Required roles

| Role | Purpose |
|------|---------|
| `composer.environmentAndStorageObjectAdmin` (Environment and Storage Object Administrator, `roles/composer.environmentAndStorageObjectAdmin`) and `iam.serviceAccountUser` (Service Account User, `roles/iam.serviceAccountUser`) | For the user: create and manage environments and manage objects in the environments' buckets. |
| `composer.worker` (Composer Worker, `roles/composer.worker`) | For the runner service account; grant extra permissions only when necessary for the pipeline. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/create-runner-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The only available runner for Orchestration Pipelines is Managed Service for Apache Airflow (formerly Cloud Composer); all Managed Airflow quotas and system limits apply. Managed Airflow (Gen 3) and (Gen 2) runner environments are supported; Gen 3 supports both Airflow 3 and Airflow 2.
- Creating a Managed Airflow environment takes approximately 25 minutes.
- Environments can be created in the Google Cloud console, gcloud CLI, and Terraform; the source demonstrates only gcloud CLI.
- The default configuration in the source creates a Public IP Managed Airflow environment (the source points to Create environments in the Managed Airflow documentation for other networking and security options).
- Some actions in the first Preview versions might require more memory and CPU. If pipeline parsing or execution has issues, consider Worker and DAG Processor at 4 vCPU / 8 GB memory and Scheduler at 2 vCPU / 8 GB memory.
- Enable the Cloud Composer API and the APIs of the services your actions use (such as the Dataproc API).
- All orchestration tasks run as the runner environment's service account, so every permission the pipeline needs must be granted manually to it (for example, creating and deleting a Managed Service for Apache Spark cluster and managing its jobs when an action uses an ephemeral cluster). For a Gen 2 environment, grant the extra permissions described in the Managed Airflow (Gen 2) environment creation page.
- Environments incur cost; see Managed Airflow pricing at https://cloud.google.com/composer/pricing. Try creating environments in a disposable project first.
- Legacy Gen 1 end of life: "On **September 15, 2026** , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28). Legacy Gen 1 is not a supported runner.
- The source text contains an unresolved link placeholder (`[deploy][op-deploy]`) in the environment name bullet; it refers to the deploy page.

## Related

- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)
- [overview.md](./overview.md)
- [run-orchestration-pipelines.md](./run-orchestration-pipelines.md)
