---
source: https://docs.cloud.google.com/data-fusion/docs/access-control
---

# Cloud Data Fusion access control

Access to control plane operations (create and update instances through console, gcloud and REST API) and to Google Cloud data services for pipeline service accounts is controlled with IAM; granular data plane permissions (such as starting pipelines) use role-based access control (RBAC). RBAC roles aren't typically assigned to pipeline service accounts. Access is controlled at the project level.

## Signature / Usage

Grant the Dataproc Worker role to a pipeline's user-managed service account on the cluster project (example from the Managed Service for Apache Spark service accounts page):

```bash
gcloud projects add-iam-policy-binding CLUSTER_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@SERVICE_ACCOUNT_PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

### Service accounts used by default

- **Cloud Data Fusion Service Account** (service agent): `service-CUSTOMER_PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`. Added automatically when you enable the API; used for all instances in the project. It communicates with Cloud Storage, BigQuery or Datastream during design and provisions Managed Service for Apache Spark clusters and submits jobs. By default it only has Cloud Data Fusion API Service Agent (`roles/datafusion.serviceAgent`); keep the default role and permissions and add roles per use case. Associated services include BigQuery, Bigtable, Compute Engine, Managed Service for Apache Spark, Cloud DNS, Firebase, Cloud Monitoring, Network Connectivity, Network Security Integration, Network Services API, Organization Policy, Recommender API, Cloud Resource Manager API, Service Networking, Service Usage, Spanner, Cloud Storage and Cloud Service Mesh.
- **Compute Engine default service account** or a user-managed custom service account: deploys and runs jobs that access other Google Cloud resources; attached to the Managed Service for Apache Spark cluster VM. Choose a custom account when creating an instance or in new compute profiles.

### Roles for the Compute Engine default or custom service account

- In the project containing the instance, grant the Cloud Data Fusion Runner role (the source writes `datafusion.runner`; role ID `roles/datafusion.runner`) to both default and user-managed custom service accounts (table below).
- On the default or user-managed service account in the project where clusters are launched when you run pipelines, grant the Cloud Data Fusion Service Account the Service Account User role (`roles/iam.serviceAccountUser`).
- To run the jobs on Managed Service for Apache Spark clusters, grant the Dataproc Worker role (`roles/dataproc.worker`) to the default or user-managed service accounts used by your pipelines.
- If you launch clusters in a different project, grant the roles in the project where Managed Service for Apache Spark runs; by default you grant them in the project containing the instance.

### Cross-project access

- Design time (Wrangler, Preview): in the project where the target resource exists, add the Cloud Data Fusion Service Account as a principal and grant roles on the target resource.
- Execution time: grant IAM roles to the Compute Engine default service account (or custom account) in the project where the resource is. If clusters launch in a different project, grant the roles in the project where Managed Service for Apache Spark runs.

## Options / Props

### Cloud Data Fusion Runner role

| Role | Description | Permission |
|---|---|---|
| Data Fusion Runner `(datafusion.runner)` | Lets the Compute Engine service account communicate with Cloud Data Fusion services in the tenant project | `datafusion.instances.runtime` |

### Roles for users

| Role | Description | Permissions |
|---|---|---|
| Cloud Data Fusion Admin (`roles/datafusion.admin`) | All viewer permissions, plus create, update and delete instances. | `datafusion.instances.get`, `datafusion.instances.list`, `datafusion.instances.create`, `datafusion.instances.delete`, `datafusion.instances.update`, `datafusion.operations.get`, `datafusion.operations.list`, `datafusion.operations.cancel`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Cloud Data Fusion Viewer (`roles/datafusion.viewer`) | View the project's instances in the console; cannot create, update or delete. | `datafusion.instances.get`, `datafusion.instances.list`, `datafusion.operations.get`, `datafusion.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |

### API call permissions

| API call | Permission |
|---|---|
| `instances.create` | `datafusion.instances.create` |
| `instances.delete` | `datafusion.instances.delete` |
| `instances.list` | `datafusion.instances.list` |
| `instances.get` | `datafusion.instances.get` |
| `instances.update` | `datafusion.instances.update` |
| `operations.cancel` | `datafusion.operations.cancel` |
| `operations.list` | `datafusion.operations.list` |
| `operations.get` | `datafusion.operations.get` |

### Permissions for common tasks

| Task | Permissions |
|---|---|
| Accessing the web interface | `datafusion.instances.get` |
| Accessing the **Instances** page | `datafusion.instances.list` |
| Accessing the **Details** page | `datafusion.instances.get` |
| Creating a new instance | `datafusion.instances.create` |
| Updating labels and advanced options | `datafusion.instances.update` |
| Deleting an instance | `datafusion.instances.delete` |

## Notes

- In version 6.11.2 and later, RBAC is enabled by default in all editions and can't be disabled; what you can do in the web interface and with the REST API depends on the RBAC roles granted to you.
- In versions earlier than 6.11.2, if RBAC isn't enabled, or the edition doesn't support RBAC, users with any Cloud Data Fusion IAM role have full access to the web interface; Admin only allows managing the instance (`Create`, `Update`, `Upgrade`, `Delete`).
- When RBAC is enabled, `roles/datafusion.admin` gives full access to all namespaces and `roles/datafusion.viewer` gives read-only access inside the instance. For the roles that control what users can do inside an instance, see RBAC roles and permissions (https://docs.cloud.google.com/data-fusion/docs/concepts/rbac-roles-and-permissions).
- If the instance uses the Compute Engine default service account, don't remove roles; doing so might cause problems with other Google Cloud services.
- In the borrowed block, `CLUSTER_PROJECT_ID` is the project where clusters run, and the member is the pipeline's user-managed VM service account.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts
- Source: https://docs.cloud.google.com/data-fusion/docs/access-control (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-accounts.md](./service-accounts.md)
- [granting-service-account-permission.md](./granting-service-account-permission.md)
- [security.md](./security.md)
