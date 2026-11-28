---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataflow
---

# Dataflow IAM roles and permissions (part 1/3)

## Signature / Usage

Predefined roles of `dataflow` (role ID, description, included permissions). The index of permissions and the roles that contain them is on [dataflow-3.md](./dataflow-3.md). The permissions table covers only the permissions the official page lists for this service (the `dataflow.*` namespace). Roles can also include permissions of other services (for example `cloudbuild.builds.create` in `roles/dataflow.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Dataflow Admin (`roles/dataflow.admin`)

- Minimal role for creating and managing dataflow jobs.
- Permissions (56): `cloudbuild.builds.create`, `cloudbuild.builds.get`, `cloudbuild.builds.list`, `cloudbuild.builds.update`, `cloudbuild.locations.get`, `cloudbuild.locations.list`, `cloudbuild.operations.get`, `cloudbuild.operations.list`, `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `compute.machineTypes.get`, `compute.projects.get`, `compute.regions.list`, `compute.zones.list`, `dataflow.jobs.cancel`, `dataflow.jobs.create`, `dataflow.jobs.createTagBinding`, `dataflow.jobs.deleteTagBinding`, `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.jobs.snapshot`, `dataflow.jobs.updateContents`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.shuffle.read`, `dataflow.shuffle.write`, `dataflow.snapshots.createTagBinding`, `dataflow.snapshots.delete`, `dataflow.snapshots.deleteTagBinding`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `dataflow.streamingWorkItems.ImportState`, `dataflow.streamingWorkItems.commitWork`, `dataflow.streamingWorkItems.getData`, `dataflow.streamingWorkItems.getWork`, `dataflow.streamingWorkItems.getWorkerMetadata`, `dataflow.workItems.lease`, `dataflow.workItems.sendMessage`, `dataflow.workItems.update`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `recommender.dataflowDiagnosticsInsights.update`, `remotebuildexecution.blobs.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list`

#### Dataflow Viewer (`roles/dataflow.viewer`)

- Provides read-only access to all Dataflow-related resources. Lowest-level resources where you can grant this role: - Project
- Permissions (14): `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataflow Developer (`roles/dataflow.developer`)

- Provides the permissions necessary to execute and manipulate Dataflow jobs. Lowest-level resources where you can grant this role: - Project
- Permissions (41): `cloudbuild.builds.create`, `cloudbuild.builds.get`, `cloudbuild.builds.list`, `cloudbuild.builds.update`, `cloudbuild.locations.get`, `cloudbuild.locations.list`, `cloudbuild.operations.get`, `cloudbuild.operations.list`, `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `compute.projects.get`, `compute.regions.list`, `compute.zones.list`, `dataflow.jobs.cancel`, `dataflow.jobs.create`, `dataflow.jobs.createTagBinding`, `dataflow.jobs.deleteTagBinding`, `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.jobs.snapshot`, `dataflow.jobs.updateContents`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.snapshots.createTagBinding`, `dataflow.snapshots.delete`, `dataflow.snapshots.deleteTagBinding`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `recommender.dataflowDiagnosticsInsights.update`, `remotebuildexecution.blobs.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataflow Worker (`roles/dataflow.worker`)

- Provides the permissions necessary for a Compute Engine service account to execute work units for a Dataflow pipeline. Lowest-level resources where you can grant this role: - Project
- Permissions (23): `autoscaling.sites.readRecommendations`, `autoscaling.sites.writeMetrics`, `autoscaling.sites.writeState`, `compute.instanceGroupManagers.update`, `compute.instances.delete`, `compute.instances.setDiskAutoDelete`, `dataflow.jobs.get`, `dataflow.shuffle.read`, `dataflow.shuffle.write`, `dataflow.streamingWorkItems.ImportState`, `dataflow.streamingWorkItems.commitWork`, `dataflow.streamingWorkItems.getData`, `dataflow.streamingWorkItems.getWork`, `dataflow.streamingWorkItems.getWorkerMetadata`, `dataflow.workItems.lease`, `dataflow.workItems.sendMessage`, `dataflow.workItems.update`, `logging.logEntries.create`, `logging.logEntries.route`, `monitoring.timeSeries.create`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dataflow.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Notes

- Roles and permissions of the `dataflow` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataflow (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
