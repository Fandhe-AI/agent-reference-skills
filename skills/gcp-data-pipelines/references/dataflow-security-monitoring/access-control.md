---
source: https://docs.cloud.google.com/dataflow/docs/concepts/access-control
---

# Dataflow access control (IAM roles and permissions)

Dataflow access is controlled with IAM. Use the Dataflow predefined roles instead of granting basic roles (Viewer, Editor, Owner) on the whole project. This page lists the predefined roles with their permissions, the permission each REST method needs, and role assignment guidelines for developers, worker service accounts and Shared VPC.

## Signature / Usage

### View the permissions of a role

Snippet taken from https://docs.cloud.google.com/dataflow/docs/concepts/security-and-permissions

```bash
gcloud iam roles describe roles/dataflow.serviceAgent
```

## Options / Props

### Predefined roles

| Role | Description | Permissions |
|---|---|---|
| Dataflow Admin (`roles/dataflow.admin`) | Minimal role for creating and managing dataflow jobs. | `cloudbuild.builds.create`, `cloudbuild.builds.get`, `cloudbuild.builds.list`, `cloudbuild.builds.update`, `cloudbuild.locations.get`, `cloudbuild.locations.list`, `cloudbuild.operations.get`, `cloudbuild.operations.list`, `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `compute.machineTypes.get`, `compute.projects.get`, `compute.regions.list`, `compute.zones.list`, `dataflow.jobs.cancel`, `dataflow.jobs.create`, `dataflow.jobs.createTagBinding`, `dataflow.jobs.deleteTagBinding`, `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.jobs.snapshot`, `dataflow.jobs.updateContents`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.shuffle.read`, `dataflow.shuffle.write`, `dataflow.snapshots.createTagBinding`, `dataflow.snapshots.delete`, `dataflow.snapshots.deleteTagBinding`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `dataflow.streamingWorkItems.ImportState`, `dataflow.streamingWorkItems.commitWork`, `dataflow.streamingWorkItems.getData`, `dataflow.streamingWorkItems.getWork`, `dataflow.streamingWorkItems.getWorkerMetadata`, `dataflow.workItems.lease`, `dataflow.workItems.sendMessage`, `dataflow.workItems.update`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `recommender.dataflowDiagnosticsInsights.update`, `remotebuildexecution.blobs.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list` |
| Dataflow Viewer (`roles/dataflow.viewer`) | Provides read-only access to all Dataflow-related resources. Lowest-level resource where you can grant this role: Project. | `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Dataflow Developer (`roles/dataflow.developer`) | Provides the permissions necessary to execute and manipulate Dataflow jobs. Lowest-level resource where you can grant this role: Project. | `cloudbuild.builds.create`, `cloudbuild.builds.get`, `cloudbuild.builds.list`, `cloudbuild.builds.update`, `cloudbuild.locations.get`, `cloudbuild.locations.list`, `cloudbuild.operations.get`, `cloudbuild.operations.list`, `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `compute.projects.get`, `compute.regions.list`, `compute.zones.list`, `dataflow.jobs.cancel`, `dataflow.jobs.create`, `dataflow.jobs.createTagBinding`, `dataflow.jobs.deleteTagBinding`, `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.jobs.snapshot`, `dataflow.jobs.updateContents`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.snapshots.createTagBinding`, `dataflow.snapshots.delete`, `dataflow.snapshots.deleteTagBinding`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `recommender.dataflowDiagnosticsInsights.update`, `remotebuildexecution.blobs.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Dataflow Worker (`roles/dataflow.worker`) | Provides the permissions necessary for a Compute Engine service account to execute work units for a Dataflow pipeline. Lowest-level resource where you can grant this role: Project. | `autoscaling.sites.readRecommendations`, `autoscaling.sites.writeMetrics`, `autoscaling.sites.writeState`, `compute.instanceGroupManagers.update`, `compute.instances.delete`, `compute.instances.setDiskAutoDelete`, `dataflow.jobs.get`, `dataflow.shuffle.read`, `dataflow.shuffle.write`, `dataflow.streamingWorkItems.ImportState`, `dataflow.streamingWorkItems.commitWork`, `dataflow.streamingWorkItems.getData`, `dataflow.streamingWorkItems.getWork`, `dataflow.streamingWorkItems.getWorkerMetadata`, `dataflow.workItems.lease`, `dataflow.workItems.sendMessage`, `dataflow.workItems.update`, `logging.logEntries.create`, `logging.logEntries.route`, `monitoring.timeSeries.create`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get` |

### Required permissions by method

| Task or action | REST API method | Required permission | Relevant documentation |
|---|---|---|---|
| Create and run a pipeline job | [`projects.locations.jobs.create`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/create) | `dataflow.jobs.create` | [Run your pipeline](https://docs.cloud.google.com/dataflow/docs/guides/deploying-a-pipeline#run-your-pipeline) [`gcloud dataflow jobs run`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/run) |
| Cancel or drain a running pipeline job | [`projects.locations.jobs.update`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/update) | `dataflow.jobs.cancel` | [Cancel a job](https://docs.cloud.google.com/dataflow/docs/guides/stopping-a-pipeline#cancel) [Drain a job](https://docs.cloud.google.com/dataflow/docs/guides/stopping-a-pipeline#drain) [`gcloud dataflow jobs cancel`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/cancel) [`gcloud dataflow jobs drain`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/drain) |
| Update an existing pipeline job | [`projects.locations.jobs.create`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/create) (replacement job) [`projects.locations.jobs.update`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/update) (in-flight options) | `dataflow.jobs.updateContents` | [Update an existing pipeline](https://docs.cloud.google.com/dataflow/docs/guides/updating-a-pipeline) [`gcloud dataflow jobs update-options`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/update-options) |
| List pipeline jobs in a project | [`projects.locations.jobs.list`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/list) | `dataflow.jobs.list` | [Dataflow monitoring interface](https://docs.cloud.google.com/dataflow/docs/guides/using-monitoring-intf) [`gcloud dataflow jobs list`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/list) |
| View job details and status | [`projects.locations.jobs.get`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/get) | `dataflow.jobs.get` | [Dataflow monitoring interface](https://docs.cloud.google.com/dataflow/docs/guides/using-monitoring-intf) [`gcloud dataflow jobs describe`](https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/describe) |
| List job messages and logs | [`projects.locations.jobs.messages.list`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs.messages/list) | `dataflow.messages.list` | [View job logs](https://docs.cloud.google.com/dataflow/docs/guides/using-monitoring-intf#view-job-logs) |
| View job metrics | [`projects.locations.jobs.getMetrics`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/getMetrics) | `dataflow.metrics.get` | [View pipeline metrics](https://docs.cloud.google.com/dataflow/docs/guides/using-monitoring-intf#view-metrics) |

## Notes

- Service agent roles:
  - Cloud Dataflow Service Agent (`roles/dataflow.serviceAgent`): Gives Cloud Dataflow service account access to managed resources. Includes access to service accounts. Do not grant service agent roles to any principals except service agents. The source's permission list for this role is not copied here; view it with the command above.
- Key service roles:
  - `roles/dataflow.worker`: Permissions required by a Compute Engine worker VM to request and update work items for an Apache Beam pipeline. Assign to the worker service account.
  - `roles/dataflow.serviceAgent`: Used exclusively by the Dataflow service account (service agent); access to managed resources in your project to run Dataflow jobs. Assigned automatically when you enable the Dataflow API.
- Role assignment guidelines:
  - Pipeline developer, full job management: `roles/dataflow.admin` (run, monitor and cancel jobs)
  - Pipeline developer, detailed job creation: `roles/dataflow.developer` (instantiate and manage jobs); `roles/iam.serviceAccountUser` (run pipelines as the worker service account); `roles/compute.viewer` (view machine types and quota settings for debugging); `roles/storage.objectAdmin` or `roles/storage.objectUser` (stage pipeline files in Cloud Storage)
  - Worker service account: `roles/dataflow.worker` (communicate with the Dataflow service)
  - Worker service account, Cloud Storage: `roles/storage.objectAdmin` or `roles/storage.objectViewer`
  - Worker service account, BigQuery writes: `roles/bigquery.dataEditor`
  - Worker service account, Pub/Sub: `roles/pubsub.editor` (read from or write to topics and subscriptions)
  - Shared VPC: Share the Shared VPC subnetwork with the Dataflow service account; assign `roles/compute.networkUser` to the host project's Compute Engine service account, the service project's worker service account, and the service account used to submit the job
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/access-control (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dataflow/docs/concepts/security-and-permissions (the access-control page itself has no code block).
- Permission wildcard group entries shown in the source (for example `dataflow.*`, `cloudbuild.locations.*`) are expanded here to the member permissions the source lists under them. The full list per role is on the Roles page of the Google Cloud console.
- Permissive roles: `roles/dataflow.admin` also includes `storage.objects.create` and Cloud KMS key handle permissions; the source offers `roles/dataflow.developer` plus the listed roles as the way to restrict permissions instead of granting Admin.
- Grant Dataflow roles at the organization, folder or project level (see the IAM documentation for each).
- Related Shared VPC details are in the networking page of this category.

## Related

- [security-and-permissions.md](./security-and-permissions.md)
- [specifying-networks.md](./specifying-networks.md)
