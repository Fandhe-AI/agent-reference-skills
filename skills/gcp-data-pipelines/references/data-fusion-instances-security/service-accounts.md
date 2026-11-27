---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/service-accounts
---

# Cloud Data Fusion service accounts

A service account gives Cloud Data Fusion an identity and access to your resources in tenant and customer projects. When you enable the Cloud Data Fusion API and create an instance, a service account (the Cloud Data Fusion API Service Agent) is added to your project to access resources such as Service Networking, Managed Service for Apache Spark, Cloud Storage, BigQuery, Spanner and Bigtable; roles are granted to it automatically. A service account is identified by its email address, which is unique to the account.

## Signature / Usage

Attach a custom VM service account to a Managed Service for Apache Spark cluster (example from the Managed Service for Apache Spark service accounts page, which the source links for the cluster service account):

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --service-account=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --scopes=SCOPE
```

### Projects

- **Tenant project**: created by Cloud Data Fusion to hold the resources and services it needs to manage pipelines on your behalf (for example, running pipelines on your Managed Service for Apache Spark clusters in your customer project). Not exposed to you, but for a private instance you might need its name to set up VPC peering.
- **Customer project**: you create and own it; by default Cloud Data Fusion creates an ephemeral Managed Service for Apache Spark cluster here to run pipelines.

## Options / Props

| Service account | Description |
|---|---|
| `service-CUSTOMER_PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com` | The **service agent**, called the Cloud Data Fusion API Service Agent, which Cloud Data Fusion creates to gain access to customer resources so that it can act on the customer's behalf. It is used in the tenant project to access customer project resources. For example, Preview runs in memory instead of in a Managed Service for Apache Spark cluster. The Cloud Data Fusion API Service Agent (`roles/datafusion.serviceAgent`) IAM role, assigned to the Cloud Data Fusion Service Account by default, includes additional permissions to ensure an optimal user experience. To enhance security, you can create a custom role with a set of minimum permissions required for a task, and assign it to the Cloud Data Fusion Service Account. |
| `CUSTOMER_PROJECT_NUMBER-compute@developer.gserviceaccount.com` | The **default Compute Engine service account** that Cloud Data Fusion creates to deploy jobs that access other Google Cloud resources. By default, it attaches to a Managed Service for Apache Spark cluster VM to enable Cloud Data Fusion to access Managed Service for Apache Spark resources during a pipeline run. In the Cloud Data Fusion Enterprise edition, you can run pipelines from a **user-managed service account** by creating a profile from the Cloud Data Fusion console > System Admin > Configuration tab and adding the custom service account. In versions 6.2.3 and later, you can choose a custom service account to attach to the Managed Service for Apache Spark cluster when creating a Cloud Data Fusion instance. |

## Notes

- Corrected from the official docs: the source's table writes the principals as `service-CUSTOMER_PROJECT_NUMBER@gcp-sa- datafusion.iam.gserviceaccount.com` and `CUSTOMER_PROJECT_NUMBER- compute@developer.gserviceaccount.com` (each with a space). The forms above follow the access-control page, which writes `service-CUSTOMER_PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`, and the Dataflow security page, which writes `PROJECT_NUMBER-compute@developer.gserviceaccount.com`.
- The borrowed block creates a Managed Service for Apache Spark cluster directly with a custom VM service account (`SCOPE` is the access scope for cluster VMs, for example `https://www.googleapis.com/auth/cloud-platform`). In Cloud Data Fusion you choose the custom service account when creating the instance or in a new compute profile, and Cloud Data Fusion provisions the cluster.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc; the gcloud group stays `dataproc`.
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/service-accounts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/security-and-permissions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts

## Related

- [access-control.md](./access-control.md)
- [granting-service-account-permission.md](./granting-service-account-permission.md)
- [networking.md](./networking.md)
