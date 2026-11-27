---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/granting-service-account-permission
---

# Granting service account permissions for Cloud Data Fusion

Grant the Service Account User role on the Managed Service for Apache Spark service account to the Cloud Data Fusion service agent so it can provision and run pipelines on Managed Service for Apache Spark clusters. For service accounts used by Managed Service for Apache Spark, also grant the `datafusion.instances.runtime` permission (Runner role) to access Cloud Data Fusion runtime resources.

## Signature / Usage

Grant the Service Account User role at the service account level (example from the Managed Service for Apache Spark service accounts page):

Adapted (not in the official docs): the principal is the Cloud Data Fusion service agent (`serviceAccount:service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`) instead of `USER_EMAIL` (see Notes).

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"
```

### Get the Cloud Data Fusion service account name

In the console IAM page, choose the project, folder or organization the instance belongs to and copy the Cloud Data Fusion service account, in the format `service-[project-number]@gcp-sa-datafusion.iam.gserviceaccount.com`.

### Give Service Account User permission

1. Console > **Service Accounts**; select the project where the service account you want to use for the Managed Service for Apache Spark cluster is located, and click its email address.
2. **Principals with access** > **Grant access**; paste the Cloud Data Fusion service account name in **New principals**, select **Service Account User**, **Save**.

When Cloud Data Fusion provisions a cluster, you can specify which user-managed service account to use for the cluster VMs. If no service account is specified, the default Compute Engine service account is used, in the format `[project-number]-compute@developer.gserviceaccount.com`.

Whether you use a user-managed service account or the default Compute Engine service account, you must grant the Service Account User role to Cloud Data Fusion. Otherwise Cloud Data Fusion cannot provision the cluster and the pipeline run fails with `PROVISION task failed in REQUESTING_CREATE state for program run [pipeline-name] due to Managed Service for Apache Spark operation failure: INVALID_ARGUMENT: User not authorized to act as service account '[service-account-name]'`.

### Grant roles to Managed Service for Apache Spark service accounts

- Runner role: grant the Cloud Data Fusion Runner role (`roles/datafusion.runner`) to service accounts used by Managed Service for Apache Spark. This authorizes the service account to run Cloud Data Fusion pipelines in your project.
- Cloud Storage admin: in Cloud Data Fusion versions 6.2.0 and above, grant the Cloud Storage admin role (`roles/storage.admin`) to service accounts used by Managed Service for Apache Spark in your project.

## Notes

- Starting in Cloud Data Fusion versions 6.2.3, you can grant these permissions in the UI when you create an instance. To get the permissions to create an instance, ask your administrator for Service Account Admin (`roles/iam.serviceAccountAdmin`) on the Managed Service for Apache Spark service account.
- Adapted from the official docs: the borrowed block grants the role with `--member=USER_EMAIL` (the borrowed page grants it to a user, in the format `user:user-name@example.com`). This page grants it to the Cloud Data Fusion service agent, in the format `service-[project-number]@gcp-sa-datafusion.iam.gserviceaccount.com`, so the block uses `--member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com"`. `VM_SERVICE_ACCOUNT_EMAIL` is the cluster's VM service account (the resource) and `PROJECT_NUMBER` the number of the project that contains the instance.
- `roles/storage.admin` grants full control of objects and buckets (IAM role description); the source presents it as required for versions 6.2.0 and above.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/granting-service-account-permission (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts

## Related

- [access-control.md](./access-control.md)
- [service-accounts.md](./service-accounts.md)
- [upgrading.md](./upgrading.md)
