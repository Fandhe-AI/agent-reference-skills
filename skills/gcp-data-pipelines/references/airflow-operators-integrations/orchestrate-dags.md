---
source: https://docs.cloud.google.com/bigquery/docs/orchestrate-dags
---

# Schedule Airflow DAGs in BigQuery

The BigQuery **Scheduling** page in the Google Cloud console lets you manually trigger, pause and monitor Airflow DAGs that run in Managed Airflow 3 environments of your project. It combines the DAGs of all environments in the project and shows run history, logs and DAG details. You can't manage Managed Airflow environments there (creating environments, installing dependencies, uploading, deleting or changing DAGs is done in Managed Airflow).

## Signature / Usage

The source describes console steps only. The page's operations on the **Scheduling** page (`https://console.cloud.google.com/bigquery/orchestration`):

- Trigger a DAG: open the DAG and click **Trigger DAG** on **DAG details**, or use **View actions** > **Trigger DAG** in the DAG's row. The DAG runs once, independently from its schedule.
- View details and logs: open the DAG, use **Details**, **Runs** (last 10 days by default, adjustable), **Diagram** (task dependencies and task details) and **Code** tabs.
- View all DAGs: the page lists DAGs from all Managed Airflow 3 environments in the project.
- Pause a DAG: **Pause DAG** on **DAG details** or in **View actions**.

The same trigger and pause actions with the Airflow CLI through gcloud. Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/schedule-and-trigger-dags:

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  dags trigger -- DAG_ID
```

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  dags pause -- DAG_ID
```

## Options / Props

### Required IAM roles (granted on the project)

| Action | Role | Permissions |
|---|---|---|
| View Airflow DAGs and their details | Environment and Storage Object Viewer (`roles/composer.environmentAndStorageObjectViewer`) | `composer.dags.list, composer.environments.list` |
| Trigger and pause Airflow DAGs | Environment and Storage Object User (`roles/composer.environmentAndStorageObjectUser`) | `composer.dags.list, composer.environments.list, composer.dags.execute` |

## Notes

- Prerequisites: the Cloud Composer API enabled (`composer.googleapis.com`), and at least one Managed Airflow 3 environment with at least one uploaded DAG file in the project. The source points to "Run an Apache Airflow DAG in Managed Airflow 3", "Add and update DAGs" and "Create Managed Airflow environments" for these steps.
- Corrected from the official docs: the source lists the permissions as `composers.dags.list, composer.environments.list` and `composers.dags.list, composer.environments.list, composer.dags.execute` (with an `s` in `composers`). The IAM roles reference has no `composers.*` permission; the permission there is `composer.dags.list`, included in both roles of the table (https://docs.cloud.google.com/iam/docs/roles-permissions/composer, retrieved 2026-11-28). The table uses `composer.dags.list`.
- The source says custom roles or other predefined roles may also provide these permissions.
- Troubleshooting DAGs is covered in "Troubleshooting Airflow DAGs" in the Managed Airflow documentation.
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/schedule-and-trigger-dags (the source page has no code of its own). `ENVIRONMENT_NAME` is the environment name, `LOCATION` its region, `DAG_ID` the name of the DAG. That page says triggering a large number of DAGs through Google Cloud CLI might reach quota limits for Airflow CLI commands and recommends the Airflow REST API instead.
- Source: https://docs.cloud.google.com/bigquery/docs/orchestrate-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-kubernetes-pod-operator.md](./use-kubernetes-pod-operator.md)
- [launch-dataflow-pipelines.md](./launch-dataflow-pipelines.md)
- [run-dataproc-workloads.md](./run-dataproc-workloads.md)
