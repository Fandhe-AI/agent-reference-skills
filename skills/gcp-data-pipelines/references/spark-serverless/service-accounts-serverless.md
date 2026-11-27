---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/service-accounts-serverless
---

# Service accounts for serverless Spark

Service accounts authenticate batch workloads and interactive sessions to access Google Cloud resources. Workloads run with either end-user or service account credentials; which service account runs the workload depends on the runtime version.

## Signature / Usage

### Cross-project service account (runtimes prior to `3.0`)

A batch can use a service account from a different project (the `service account project`) than the project where the batch is submitted (the `batch project`). The examples apply to runtime versions prior to `3.0`. In the service account project, enable cross-project attachment, enable the Managed Service for Apache Spark API, then grant the submitting user the Service Account User role:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=USER_EMAIL \
    --role="roles/iam.serviceAccountUser"
```

`USER_EMAIL` has the format `user:user-name@example.com`. At the service account level instead:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=USER_EMAIL \
    --role="roles/iam.serviceAccountUser"
```

Grant the service account the Worker role on the batch project:

```bash
gcloud projects add-iam-policy-binding BATCH_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@SERVICE_ACCOUNT_PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

In the batch project, grant the Managed Service for Apache Spark service agent (`service-BATCH_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com`) the Service Account User and Service Account Token Creator roles, at the project level:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountUser"
```

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

or at the service account level:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountUser"
```

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

Also grant the Compute Engine Service Agent (`service-BATCH_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`) the Service Account Token Creator role, at the project level:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

or at the service account level:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-BATCH_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

Then submit the batch workload, specifying the service account in the service account project.

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/service-accounts-serverless (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Which service account runs the workload (with service account credentials): runtimes prior to `3.0` use the Compute Engine default service account or a user-specified custom service account; runtimes `3.0` and later use a user-specified custom service account.
- Minimum roles to check for permission failures: Managed Service for Apache Spark Worker (`roles/dataproc.worker`), which lets the service manage and execute Spark workloads and sessions; Storage Object Viewer (`roles/storage.objectViewer`) to read from Cloud Storage, and Storage Object Creator (`roles/storage.objectCreator`) or Storage Object Admin (`roles/storage.admin` in the source) to write to it; BigQuery Data Editor (`roles/bigquery.dataEditor`) or BigQuery Data Viewer (`roles/bigquery.dataViewer`) when the application uses BigQuery; Logging Writer (`roles/logging.logWriter`), typically sufficient to write logs to Cloud Logging.
- Source inconsistency: the source labels `roles/storage.admin` as Storage Object Admin. In the Cloud Storage IAM reference (`gcp-storage` skill), `roles/storage.admin` is Storage Admin and Storage Object Admin is `roles/storage.objectAdmin`.
- Runtime `3.0` and later create the Dataproc Resource Manager Node Service Agent service account `service-project-number@gcp-sa-dataprocrmnode.iam.gserviceaccount.com` in the user project, with the Dataproc Resource Manager Node Service Agent role. It handles Cloud Logging and Cloud Monitoring and Resource Manager Node basic operations such as `get`, `heartbeat` and `mintOAuthToken`.
- Permission failures can surface as the error "Driver compute node failed to initialize for batch in 600 seconds" (the Spark driver couldn't start within the timeout). Common causes: missing `dataproc.worker` role, insufficient Cloud Storage permissions, VPC Service Controls or firewall rules blocking access to Google APIs.
- Permissive: Service Account User and Token Creator granted at the project level apply to every service account in that project; the source says granting on the single service account gives more granular control.
- Enabling APIs requires `serviceusage.services.enable` (for example via the Service Usage Admin role, `roles/serviceusage.serviceUsageAdmin`).
- The source also shows IAM Console steps for viewing and editing the service account roles.
- Formerly Dataproc Serverless; role names keep `dataproc`.

## Related

- [spark-batch.md](./spark-batch.md)
- [network-serverless.md](./network-serverless.md)
- [monitor-troubleshoot-batches.md](./monitor-troubleshoot-batches.md)
