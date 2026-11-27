---
source: https://docs.cloud.google.com/composer/docs/composer-3/environment-architecture
---

# Managed Airflow (Gen 3) environment architecture

Describes how a Managed Airflow (Gen 3) environment splits its resources between a Google-managed tenant project and your customer project, and which components run where. Gen 3 environments have a single configuration that does not depend on the networking type.

## Signature / Usage

### Upload a DAG to the environment's `/dags` folder

```bash
gcloud composer environments storage dags import \
--environment example-environment --location us-central1 \
--source quickstart.py
```

## Options / Props

### Customer and tenant projects

| Project | Description |
|---------|-------------|
| Customer project | The Google Cloud project where you create environments; you can create more than one environment in a single customer project. |
| Tenant project | A Google-managed tenant project that belongs to the Google.com organization; provides unified access control and an additional layer of data security. Each environment has its own tenant project. |

### Environment components

| Component | Runs in | Description |
|-----------|---------|-------------|
| Environment's bucket | Customer project | Cloud Storage bucket storing DAGs, plugins, data dependencies, and Airflow logs. DAG files uploaded to `/dags` are synchronized to the Airflow components. |
| Airflow web server | Tenant project (all Airflow resources run in the tenant project) | Runs the Airflow UI; access is based on user identities and IAM policy bindings. |
| Airflow database | Tenant project | Cloud SQL instance hosting the Airflow metadata database; access is allowed only to the environment's service account. |
| Airflow schedulers | Tenant project | Parse DAG definition files, schedule DAG runs based on the schedule interval, and queue tasks for Airflow workers. |
| Airflow triggerers | Tenant project | Asynchronously monitor deferred tasks; with the number of triggerers above zero you can use deferrable operators in DAGs. |
| Airflow DAG processors | Tenant project | Process DAG files into DAG objects; in Gen 3 they run as separate environment components. |
| Airflow workers | Tenant project | Execute tasks scheduled by schedulers; the minimum and maximum number of workers changes dynamically depending on the number of tasks in the queue. |

### Highly resilient Gen 3 environments

| Aspect | Configuration |
|--------|---------------|
| Cloud SQL instance | Configured for high availability (regional instance); a primary instance and a standby instance. |
| Schedulers | Two, in separate zones. |
| Web servers | Two, in separate zones. |
| DAG processors | At least two (up to 10 total), in separate zones. |
| Triggerers | If used, at least two (up to 10 total). |
| Workers | Minimum number set to two; the cluster distributes workers between zones and reschedules affected workers in a different zone after a zonal outage. |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/environment-architecture (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (the source page has no code block).
- In Gen 3 environments: the tenant project hosts the Cloud SQL instance with the Airflow database; all Airflow resources run in the tenant project; the customer project hosts the environment's bucket.
- A custom VPC network attachment in the customer project can attach the environment to a custom VPC network. You can use an existing attachment or Managed Airflow can create it on demand. An environment can also be detached from a VPC network.
- Google Cloud console, Monitoring, and Logging in the customer project provide ways to manage the environment and DAGs and to access metrics and logs; you can also use the Airflow UI, Google Cloud CLI, Cloud Composer API and Terraform.
- Logging and Monitoring: Managed Airflow integrates with Cloud Logging and Cloud Monitoring. Because Cloud Logging is streaming, logs are visible immediately instead of waiting for them to appear in the environment's bucket. To limit log volume you can stop all logs ingestion; "Do not disable Logging."
- The source also shows an architecture figure.
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer; Gen 3 corresponds to Cloud Composer 3.

## Related

- [composer-overview.md](./composer-overview.md)
- [composer-versioning-overview.md](./composer-versioning-overview.md)
- [environment-scaling.md](./environment-scaling.md)
