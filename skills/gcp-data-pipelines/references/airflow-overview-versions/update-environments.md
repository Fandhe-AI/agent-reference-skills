---
source: https://docs.cloud.google.com/composer/docs/composer-3/update-environments
---

# Update Managed Airflow (Gen 3) environments

Explains update operations on a Managed Airflow (Gen 3) environment, which changes terminate running Airflow tasks, how to view environment details, how to handle interrupted updates, and what affects update duration.

## Signature / Usage

### View environment details (gcloud)

```bash
gcloud composer environments describe ENVIRONMENT_NAME \
  --location LOCATION
```

### View environment details (API)

```text
GET https://composer.googleapis.com/v1/projects/example-project/
locations/us-central1/environments/example-environment
```

### View environment details (Terraform)

```bash
terraform state show google_composer_environment.RESOURCE_NAME
```

## Options / Props

### Changes that cause Airflow task termination

| Change |
|--------|
| Upgrading your environment to a new version. |
| Adding, changing, or deleting custom PyPI packages. |
| Changing Managed Airflow environment variables. |
| Adding or removing Airflow configuration option overrides, or changing their values. |
| Changing Airflow workers' CPU, memory, or storage. |
| Reducing the maximum number of Airflow workers, if the new value is lower than the number of currently running workers (for example, three workers running and the maximum reduced to two). |

### Changes that do not cause Airflow task termination

| Change |
|--------|
| Creating, updating, or deleting a DAG (not an update operation). |
| Pausing or unpausing DAGs (not an update operation). |
| Changing Airflow variables (not an update operation). |
| Changing Airflow connections (not an update operation). |
| Enabling or disabling Knowledge Catalog Data Lineage integration. |
| Changing environment's size. |
| Changing the number of schedulers. |
| Changing Airflow schedulers' CPU, memory, or storage. |
| Changing the number of triggerers. |
| Changing Airflow triggerers' CPU, memory, or storage. |
| Changing Airflow web server's CPU, memory, or storage. |
| Increasing or decreasing the minimum number of workers. |
| Reducing the maximum number of Airflow workers (for example, two workers running and the maximum reduced to three). |
| Changing maintenance windows. |
| Changing scheduled snapshots settings. |
| Changing environment labels. |

### Size recommendations for `/dags` and `/plugins`

| Item | Value |
|------|-------|
| Recommended data in `/dags` and `/plugins` | Less than 30 MB |
| Do not exceed | 100 MB |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/update-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- You can start only one update operation at a time for a single environment; wait for it to complete before starting another environment operation.
- Caution from the source: "Some update operations **terminate all running tasks**." Schedulers and workers might need a restart; after the update Airflow schedules the terminated tasks for a retry, depending on the retry configuration of your DAGs. Workers can also be restarted during maintenance windows. Run updates in a disposable environment first when unsure.
- Terraform warning from the source: if you change a configuration parameter that cannot be updated, Terraform "deletes your environment and creates a new one" with the new value. Run `terraform plan` before `terraform apply` to check whether a new environment would be created.
- Before you begin: your account needs a role that can trigger environment update operations; the environment's service account needs a role with enough permissions for update operations; the Managed Airflow Service Agent account in your project also needs the required permissions. `gcloud composer environments update` terminates when the operation finishes; use `--async` to avoid waiting.
- Rolling back update changes: in rare cases an interrupted update (for example by a timeout) might not be rolled back in all components (such as the Airflow web server), especially when it overlaps with cluster autoscaling or a maintenance operation. The source recommends repeating the operation.
- Duration: most updates restart Airflow components such as schedulers, workers and web servers; during initialization, schedulers and workers download the contents of `/dags` and `/plugins` from the environment's bucket; keep only DAG and plugin files there. The size of the Airflow database can significantly increase upgrade time; the source recommends maintaining it with a database retention policy.
- The name of the environment's Terraform resource might differ from the environment name.
- The source also shows Console steps and links to specific update operations (override Airflow configuration options, environment variables, Python dependencies, scaling).
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer; the gcloud group stays `composer`.

## Related

- [upgrade-environments.md](./upgrade-environments.md)
- [environment-scaling.md](./environment-scaling.md)
- [composer-overview.md](./composer-overview.md)
