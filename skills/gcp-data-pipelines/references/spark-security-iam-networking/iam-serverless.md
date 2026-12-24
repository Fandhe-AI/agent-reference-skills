---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam-serverless
---

# Managed Service for Apache Spark serverless: IAM permissions and roles

Permissions and roles for serverless batches, interactive sessions, session templates (called runtime profiles in the Google Cloud console) and operations, plus the `3.0+` runtime permissions on `dataprocrm` workloads, node pools and nodes. Required roles depend on the runtime version and on whether the workload runs with a service account or end-user credentials (EUC).

## Signature / Usage

Granting the Worker role to a service account that runs workloads on a pre-`3.0` runtime (the page itself shows no code).

```bash
gcloud projects add-iam-policy-binding CLUSTER_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

## Options / Props

### Batch permissions

| Method | Required permission(s) |
|---|---|
| `projects.locations.batches.create` | `dataproc.batches.create` (1) |
| `projects.locations.batches.delete` | `dataproc.batches.delete` |
| `projects.locations.batches.get` | `dataproc.batches.get` |
| `projects.locations.batches.list` | `dataproc.batches.list` |

### Session permissions

| Method | Required permission(s) |
|---|---|
| `projects.locations.sessions.create` | `dataproc.sessions.create` (1) (3) |
| `projects.locations.sessions.delete` | `dataproc.sessions.delete` |
| `projects.locations.sessions.get` | `dataproc.sessions.get` |
| `projects.locations.sessions.list` | `dataproc.sessions.list` |
| `projects.locations.sessions.terminate` | `dataproc.sessions.terminate` |

### Session template (runtime profile) permissions

| Method | Required permission(s) |
|---|---|
| `projects.locations.sessionTemplates.create` | `dataproc.sessionTemplates.create` (1) |
| `projects.locations.sessionTemplates.delete` | `dataproc.sessionTemplates.delete` |
| `projects.locations.sessionTemplates.get` | `dataproc.sessionTemplates.get` |
| `projects.locations.sessionTemplates.list` | `dataproc.sessionTemplates.list` |
| `projects.locations.sessionTemplates.update` | `dataproc.sessionTemplates.update` |

### Operations permissions

| Method | Required permission(s) |
|---|---|
| `projects.regions.operations.get` | `dataproc.operations.get` |
| `projects.regions.operations.list` | `dataproc.operations.list` |
| `projects.regions.operations.cancel` (2) | `dataproc.operations.cancel` |
| `projects.regions.operations.delete` | `dataproc.operations.delete` |
| `projects.regions.operations.getIamPolicy` | `dataproc.operations.getIamPolicy` |
| `projects.regions.operations.setIamPolicy` | `dataproc.operations.setIamPolicy` |

### 3.0+ runtime: workloads permissions

| Method | Required permission(s) |
|---|---|
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.create` | `dataprocrm.workloads.create` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.cancel` | `dataprocrm.workloads.cancel` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.delete` | `dataprocrm.workloads.delete` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.get` | `dataprocrm.workloads.get` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.list` | `dataprocrm.workloads.list` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.use` | `dataprocrm.workloads.use` |

### 3.0+ runtime: NodePools permissions

| Method | Required permission(s) |
|---|---|
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.create` | `dataprocrm.nodePools.create` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.delete` | `dataprocrm.nodePools.delete` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.resize` | `dataprocrm.nodePools.resize` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.deleteNodes` | `dataprocrm.nodePools.deleteNodes` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.update` | `dataprocrm.nodePools.update` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.get` | `dataprocrm.nodePools.get` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.list` | `dataprocrm.nodePools.list` |

### 3.0+ runtime: Nodes permissions

| Method | Required permission(s) |
|---|---|
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.create` | `dataprocrm.nodes.create` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.delete` | `dataprocrm.nodes.delete` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.update` | `dataprocrm.nodes.update` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.heartbeat` | `dataprocrm.nodes.heartbeat` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.get` | `dataprocrm.nodes.get` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.list` | `dataprocrm.nodes.list` |
| `dataprocrm.v1.dataprocrm.projects.locations.workloads.nodePools.nodes.mintOAuthToken` | `dataprocrm.nodes.mintOAuthToken` |

### 3.0+ runtime: operations permissions

| Method | Required permission(s) |
|---|---|
| `dataprocrm.v1.dataprocrm.projects.locations.operations.get` | `dataprocrm.operations.get` |
| `dataprocrm.v1.dataprocrm.projects.locations.operations.list` | `dataprocrm.operations.list` |

### Roles by runtime version

| Runtime version | IAM roles |
|---|---|
| pre-`3.0` | Users: **Dataproc Editor** (`roles/dataproc.editor`) to run batches or sessions, or **Dataproc Viewer** (`roles/dataproc.viewer`) to get and list them. **Service Account User** role (`roles/iam.serviceAccountUser`) on the Compute Engine default service account or a custom service account; that service account gets the **Dataproc Worker** role (`roles/dataproc.worker`). |
| `3.0`+ | Users: **Dataproc Serverless Editor** (`roles/dataproc.serverlessEditor`) to submit batches and sessions, or **Dataproc Serverless Viewer** (`roles/dataproc.serverlessViewer`) to get and list them. If you select Service Account credentials instead of the default `3.0`+ End User Credentials (EUC), grant users **Service Account User** (`roles/iam.serviceAccountUser`) on a user-specified custom service account, and grant that service account the **Dataproc Serverless Node** role (`roles/dataproc.serverlessNode`) and the **Dataproc Resource Manager Node Service Agent** role (`roles/dataprocrm.nodeServiceAgent`). |

### Project roles

| Project role | Permissions |
|---|---|
| Project Viewer | All project permissions for read-only actions that preserve state (get, list) |
| Project Editor | All Project Viewer permissions plus all project permissions for actions that modify state (create, delete, update, use, cancel, stop, start) |
| Project Owner | All Project Editor permissions plus permissions to manage access control for the project (get/set IamPolicy) and to set up project billing |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam-serverless (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts (the iam-serverless page has no code of its own).
- Formerly Google Cloud Serverless for Apache Spark / Dataproc Serverless (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The API stays `dataproc.googleapis.com` and roles stay `roles/dataproc.*`.
- Footnote (1): `dataproc.batches.create`, `dataproc.sessions.create` and `dataproc.sessionTemplates.create` also require the matching `.get` permission and `dataproc.operations.get` to get status updates from the `gcloud` command-line tool.
- Footnote (2): to cancel batch operations, `dataproc.operations.cancel` also requires `dataproc.batches.cancel`.
- Footnote (3): if the session references a session template (runtime profile), the template must be in the same project and region as the session, and the caller also needs `dataproc.sessionTemplates.get` (inherited from project, folder or organization IAM policies; session templates don't support resource-level IAM policies).
- Users of the console or of Google Cloud Data Agent Kit in an IDE also need `compute.networks.get`, `compute.networks.list`, `compute.subnetworks.get`, `compute.subnetworks.list` and `serviceusage.services.list`, and the IDE extension also needs `serviceusage.services.get` (https://docs.cloud.google.com/managed-spark/docs/concepts/personas-and-serverless-iam-roles#console-and-ide-permissions, retrieved 2026-12-24).
- With a `3.0+` runtime and end user credentials (the 3.0+ default), dataplane system operations run as the Dataproc Resource Manager Node Service Agent.
- For backward compatibility the legacy **Dataproc Editor** and **Dataproc Viewer** roles can be granted with `3.0+` runtimes instead of the Serverless Editor and Viewer roles, and **Dataproc Worker** can be granted instead of **Dataproc Serverless Node**.
- A service account with the project **Editor** role contains the **Dataproc Worker** permissions. In some projects the batch or session service account may have been granted the project **Editor** role automatically; for least privilege replace it with the Worker role or, for runtime `3.0+`, the **Dataproc Serverless Node** role.
- Depending on your organization policy, a required role may already have been granted. Service agent roles (Dataproc Service Agent, `roles/dataproc.serviceAgent`) should only be granted to service agents.
- The source also lists the full permission sets of every `roles/dataproc.*` role (the same predefined roles as the cluster IAM page) and the Console / allow policy links; those lists are not reproduced (see https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc).

## Related

- [iam.md](./iam.md)
- [principals.md](./principals.md)
- [service-accounts.md](./service-accounts.md)
- [cmek-serverless.md](./cmek-serverless.md)
