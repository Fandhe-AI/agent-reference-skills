---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/iam
---

# Managed Service for Apache Spark on clusters: IAM permissions and roles

Permissions required to call the Managed Service for Apache Spark (cluster) APIs, the predefined `roles/dataproc.*` roles that bundle them, project roles, an operations-by-role summary and the VM access scopes that limit what cluster VMs can call. The scope of the permissions is the containing Google Cloud project (`cloud-platform` scope).

## Signature / Usage

### Default VM access scopes

If scopes are not specified when a cluster is created (`gcloud dataproc clusters create --scopes`), cluster VMs get this default set:

```text
https://www.googleapis.com/auth/cloud-platform (clusters created with image version 2.1+).
https://www.googleapis.com/auth/bigquery
https://www.googleapis.com/auth/bigtable.admin.table
https://www.googleapis.com/auth/bigtable.data
https://www.googleapis.com/auth/cloud.useraccounts.readonly
https://www.googleapis.com/auth/devstorage.full_control
https://www.googleapis.com/auth/devstorage.read_write
https://www.googleapis.com/auth/logging.write
```

## Options / Props

### Clusters methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.clusters.create` (1, 2) | `dataproc.clusters.create` |
| `projects.regions.clusters.get` | `dataproc.clusters.get` |
| `projects.regions.clusters.list` | `dataproc.clusters.list` |
| `projects.regions.clusters.patch` (1, 2, 3) | `dataproc.clusters.update` |
| `projects.regions.clusters.delete` (1) | `dataproc.clusters.delete` |
| `projects.regions.clusters.start` | `dataproc.clusters.start` |
| `projects.regions.clusters.stop` | `dataproc.clusters.stop` |
| `projects.regions.clusters.getIamPolicy` | `dataproc.clusters.getIamPolicy` |
| `projects.regions.clusters.setIamPolicy` | `dataproc.clusters.setIamPolicy` |

### Jobs methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.jobs.submit` (1, 2) | `dataproc.jobs.create`, `dataproc.clusters.use` |
| `projects.regions.jobs.get` | `dataproc.jobs.get` |
| `projects.regions.jobs.list` | `dataproc.jobs.list` |
| `projects.regions.jobs.cancel` (1) | `dataproc.jobs.cancel` |
| `projects.regions.jobs.patch` (1) | `dataproc.jobs.update` |
| `projects.regions.jobs.delete` (1) | `dataproc.jobs.delete` |
| `projects.regions.jobs.getIamPolicy` | `dataproc.jobs.getIamPolicy` |
| `projects.regions.jobs.setIamPolicy` | `dataproc.jobs.setIamPolicy` |

### Operations methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.operations.get` | `dataproc.operations.get` |
| `projects.regions.operations.list` | `dataproc.operations.list` |
| `projects.regions.operations.cancel` | `dataproc.operations.cancel` |
| `projects.regions.operations.delete` | `dataproc.operations.delete` |
| `projects.regions.operations.getIamPolicy` | `dataproc.operations.getIamPolicy` |
| `projects.regions.operations.setIamPolicy` | `dataproc.operations.setIamPolicy` |

### Workflow templates methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.workflowTemplates.instantiate` | `dataproc.workflowTemplates.instantiate` |
| `projects.regions.workflowTemplates.instantiateInline` | `dataproc.workflowTemplates.instantiateInline` |
| `projects.regions.workflowTemplates.create` | `dataproc.workflowTemplates.create` |
| `projects.regions.workflowTemplates.get` | `dataproc.workflowTemplates.get` |
| `projects.regions.workflowTemplates.list` | `dataproc.workflowTemplates.list` |
| `projects.regions.workflowTemplates.update` | `dataproc.workflowTemplates.update` |
| `projects.regions.workflowTemplates.delete` | `dataproc.workflowTemplates.delete` |
| `projects.regions.workflowTemplates.getIamPolicy` | `dataproc.workflowTemplates.getIamPolicy` |
| `projects.regions.workflowTemplates.setIamPolicy` | `dataproc.workflowTemplates.setIamPolicy` |

### Autoscaling policies methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.autoscalingPolicies.create` | `dataproc.autoscalingPolicies.create` |
| `projects.regions.autoscalingPolicies.get` | `dataproc.autoscalingPolicies.get` |
| `projects.regions.autoscalingPolicies.list` | `dataproc.autoscalingPolicies.list` |
| `projects.regions.autoscalingPolicies.update` | `dataproc.autoscalingPolicies.update` |
| `projects.regions.autoscalingPolicies.delete` | `dataproc.autoscalingPolicies.delete` |
| `projects.regions.autoscalingPolicies.getIamPolicy` | `dataproc.autoscalingPolicies.getIamPolicy` |
| `projects.regions.autoscalingPolicies.setIamPolicy` | `dataproc.autoscalingPolicies.setIamPolicy` |

### Node groups methods required permissions

| Method | Required permissions |
|---|---|
| `projects.regions.nodeGroups.create` | `dataproc.nodeGroups.create` |
| `projects.regions.nodeGroups.get` | `dataproc.nodeGroups.get` |
| `projects.regions.nodeGroups.resize` | `dataproc.nodeGroups.update` |

### Roles to grant for creating and managing clusters

| Grant role to | Roles |
|---|---|
| User | **Dataproc Editor** role (`roles/dataproc.editor`) to create and manage clusters; **Service Account User** role (`roles/iam.serviceAccountUser`) on the Managed Service for Apache Spark VM service account |
| Service account | The Managed Service for Apache Spark VM service account gets the **Dataproc Worker** role (`roles/dataproc.worker`) |

### Predefined roles

| Role | Description |
|---|---|
| Dataproc Administrator (`roles/dataproc.admin`) | Full control of Dataproc resources. |
| Dataproc Editor (`roles/dataproc.editor`) | Permissions necessary for viewing the resources required to manage Managed Service for Apache Spark, including machine types, networks, projects, and zones. Lowest-level resource where you can grant this role: Cluster. |
| Dataproc Viewer (`roles/dataproc.viewer`) | Read-only access to Managed Service for Apache Spark resources. Lowest-level resource where you can grant this role: Cluster. |
| Dataproc Hub Agent (`roles/dataproc.hubAgent`) | Allows management of Dataproc resources. Intended for service accounts running Dataproc Hub instances. |
| Dataproc Serverless Editor (`roles/dataproc.serverlessEditor`) | Permissions needed to run serverless sessions and batches as a user. |
| Dataproc Serverless Node (`roles/dataproc.serverlessNode`) | Node access to Dataproc Serverless sessions and batches. Intended for service accounts. |
| Dataproc Serverless Viewer (`roles/dataproc.serverlessViewer`) | Permissions needed to view serverless sessions and batches. |
| Dataproc Worker (`roles/dataproc.worker`) | Worker access to Managed Service for Apache Spark resources. Intended for service accounts. |
| Dataproc Service Agent (`roles/dataproc.serviceAgent`) | Gives the Dataproc service account access to service accounts, compute resources, storage resources, and Kubernetes resources. Includes access to service accounts. Do not grant service agent roles to any principals except service agents. |

### Project roles

| Project role | Permissions |
|---|---|
| Project Viewer | All project permissions for read-only actions that preserve state (get, list) |
| Project Editor | All Project Viewer permissions plus all project permissions for actions that modify state (create, delete, update, use, cancel, stop, start) |
| Project Owner | All Project Editor permissions plus permissions to manage access control for the project (get/set IamPolicy) and to set up project billing |

### IAM roles and operations summary

| Operation | Project Editor | Project Viewer | Admin | Editor | Viewer |
|---|---|---|---|---|---|
| Get/Set IAM permissions | No | No | Yes | No | No |
| Create cluster | Yes | No | Yes | Yes | No |
| List clusters | Yes | Yes | Yes | Yes | Yes |
| Get cluster details | Yes | Yes | Yes (1, 2) | Yes (1, 2) | Yes (1, 2) |
| Update cluster | Yes | No | Yes | Yes | No |
| Delete cluster | Yes | No | Yes | Yes | No |
| Start/Stop cluster | Yes | No | Yes | Yes | No |
| Submit job | Yes | No | Yes (3) | Yes (3) | No |
| List jobs | Yes | Yes | Yes | Yes | Yes |
| Get job details | Yes | Yes | Yes (4) | Yes (4) | Yes (4) |
| Cancel job | Yes | No | Yes | Yes | No |
| Delete job | Yes | No | Yes | Yes | No |
| List operations | Yes | Yes | Yes | Yes | Yes |
| Get operation details | Yes | Yes | Yes | Yes | Yes |
| Delete operation | Yes | No | Yes | Yes | No |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Formerly Dataproc / Google Cloud Serverless for Apache Spark (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`, roles stay `roles/dataproc.*`.
- Security requirement beginning August 3, 2020: users are required to have service account `ActAs` permission to deploy resources, for example to create clusters and instantiate workflows. Existing users as of August 3, 2020 can opt in.
- The source also lists the full permission set of each role (hundreds of permissions, including the service agent role); only role names and descriptions are kept here. See https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc for the full lookup.
- The source also shows allow policy management through the Console, the IAM API and the Google Cloud CLI, which is not reproduced.
- Typically you grant roles, not permissions.
- In some projects the VM service account may have been granted the project **Editor** role automatically, which includes the Dataproc Worker role permissions plus additional permissions not needed for data plane operations; to follow least privilege, replace it with the **Dataproc Worker** role.
- You might need to grant the VM service account additional predefined or custom roles for other operations, such as reading and writing data from and to Cloud Storage, BigQuery, Cloud Logging, and other Google Cloud resources. Depending on your organization policy, a required role may already have been granted.
- A user must have `monitoring.timeSeries.list` to view graphs on the Cluster details Overview tab and `compute.instances.list` to see instance status and the master SSH menu on the VM Instances tab. `compute` permissions are needed or recommended to create and view clusters in the Console or gcloud.
- To upload files grant `Storage Object Creator` (`roles/storage.objectCreator`); to view job output grant `Storage Object Viewer` (`roles/storage.objectViewer`).
- A cluster with a user-specified service account needs all permissions of the `Dataproc Worker` role, including access to the staging and temp buckets.
- Footnotes for cluster methods: (1) `dataproc.operations.get` is also required to get status updates from the Google Cloud CLI. (2) `dataproc.clusters.get` is also required to get the result of the operation from the Google Cloud CLI. (3) `dataproc.autoscalingPolicies.use` is also required to enable an autoscaling policy on a cluster.
- Footnotes for job methods: (1) The Google Cloud CLI also requires `dataproc.jobs.get` for the `jobs submit`, `jobs wait`, `jobs update`, `jobs delete` and `jobs kill` commands. (2) The gcloud CLI also requires `dataproc.clusters.get` to submit jobs (see Submitting Jobs with Granular IAM).
- Workflow templates: permissions are independent of cluster and job permissions, so a user without `create cluster` or `submit job` can create and instantiate a workflow template. The Google Cloud CLI additionally requires `dataproc.operations.get` to poll for workflow completion, and `dataproc.operations.cancel` is required to cancel a running workflow. `dataproc.autoscalingPolicies.use` is required to enable a policy through `clusters.patch`.
- Footnotes for the operations summary: (1) The performance graph is not available unless the user also has a role with `monitoring.timeSeries.list`. (2) The VM list shows no status or SSH link for the master unless the user also has `compute.instances.list`. (3) Jobs that upload files require `Storage Object Creator` or write access to the staging bucket. (4) Job output is not available unless the user also has Storage Object Viewer or read access to the project's staging bucket.
- VM access scopes work together with IAM roles: for example with only the `https://www.googleapis.com/auth/storage-full` scope, applications can call Cloud Storage but not BigQuery even if the VM service account has a broad BigQuery role. Best practice is to grant the broad `https://www.googleapis.com/auth/cloud-platform` scope and limit access with IAM roles on the VM service account. The `cloud-platform` scope is applied by default to cluster VMs created with image version 2.1 and higher.
- If you specify scopes at cluster creation, VMs get your scopes and also this minimum set: `https://www.googleapis.com/auth/cloud-platform` (clusters created with image version 2.1+), `https://www.googleapis.com/auth/cloud.useraccounts.readonly`, `https://www.googleapis.com/auth/devstorage.read_write`, `https://www.googleapis.com/auth/logging.write`.
- Dataproc Administrator (`roles/dataproc.admin`, full control of Dataproc resources) and the Project roles are listed for reference, not as a recommendation; the source's least-privilege guidance is to replace an automatically granted project Editor role on the VM service account with Dataproc Worker (see the Notes line on the Editor role).

## Related

- [iam-serverless.md](./iam-serverless.md)
- [principals.md](./principals.md)
- [service-accounts.md](./service-accounts.md)
- [personal-auth.md](./personal-auth.md)
