---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/datapipelines
---

# Data Pipelines IAM roles and permissions

## Signature / Usage

Predefined roles of `datapipelines` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `datapipelines.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/datapipelines.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Data pipelines Admin (`roles/datapipelines.admin`)

- Administrator of Data pipelines resources
- Permissions (10): `datapipelines.jobs.list`, `datapipelines.pipelines.create`, `datapipelines.pipelines.delete`, `datapipelines.pipelines.get`, `datapipelines.pipelines.list`, `datapipelines.pipelines.run`, `datapipelines.pipelines.stop`, `datapipelines.pipelines.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data pipelines Viewer (`roles/datapipelines.viewer`)

- Viewer of Data pipelines resources
- Permissions (5): `datapipelines.jobs.list`, `datapipelines.pipelines.get`, `datapipelines.pipelines.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data pipelines Invoker (`roles/datapipelines.invoker`)

- Lets you trigger runs of existing Data Pipelines batch pipelines. Triggered jobs run as the Dataflow worker service account configured on the pipeline, even if the caller doesn't have the `iam.serviceAccounts.actAs` permission on that service account. Grant this role only to principals who should be allowed to run pipelines using the worker service accounts configured on those pipelines.
- Permissions (3): `datapipelines.pipelines.run`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Datapipelines Service Agent (`roles/datapipelines.serviceAgent`)

- Gives Datapipelines service permissions to create Dataflow \& Cloud Scheduler jobs in the user project.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (180): `appengine.applications.get`, `bigquery.tables.get`, `bigtable.tables.get`, `cloudaicompanion.instances.completeTask`, `cloudbuild.builds.create`, `cloudbuild.builds.get`, `cloudbuild.builds.list`, `cloudbuild.builds.update`, `cloudbuild.locations.get`, `cloudbuild.locations.list`, `cloudbuild.operations.get`, `cloudbuild.operations.list`, `cloudscheduler.jobs.create`, `cloudscheduler.jobs.delete`, `cloudscheduler.jobs.enable`, `cloudscheduler.jobs.fullView`, `cloudscheduler.jobs.get`, `cloudscheduler.jobs.list`, `cloudscheduler.jobs.pause`, `cloudscheduler.jobs.run`, `cloudscheduler.jobs.update`, `cloudscheduler.locations.get`, `cloudscheduler.locations.list`, `compute.machineTypes.get`, `compute.projects.get`, `compute.regions.list`, `compute.zones.list`, `dataflow.jobs.cancel`, `dataflow.jobs.create`, `dataflow.jobs.get`, `dataflow.jobs.list`, `dataflow.jobs.listEffectiveTags`, `dataflow.jobs.listTagBindings`, `dataflow.jobs.snapshot`, `dataflow.jobs.updateContents`, `dataflow.messages.list`, `dataflow.metrics.get`, `dataflow.shuffle.read`, `dataflow.shuffle.write`, `dataflow.snapshots.delete`, `dataflow.snapshots.get`, `dataflow.snapshots.list`, `dataflow.snapshots.listEffectiveTags`, `dataflow.snapshots.listTagBindings`, `dataflow.streamingWorkItems.ImportState`, `dataflow.streamingWorkItems.commitWork`, `dataflow.streamingWorkItems.getData`, `dataflow.streamingWorkItems.getWork`, `dataflow.streamingWorkItems.getWorkerMetadata`, `dataflow.workItems.lease`, `dataflow.workItems.sendMessage`, `dataflow.workItems.update`, `firebase.projects.get`, `iam.serviceAccounts.actAs`, `iam.serviceAccounts.get`, `iam.serviceAccounts.list`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.groups.get`, `monitoring.groups.list`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `monitoring.timeSeries.list`, `orgpolicy.policy.get`, `pubsub.schemas.get`, `pubsub.topics.get`, `recommender.dataflowDiagnosticsInsights.get`, `recommender.dataflowDiagnosticsInsights.list`, `recommender.dataflowDiagnosticsInsights.update`, `recommender.iamPolicyInsights.get`, `recommender.iamPolicyInsights.list`, `recommender.iamPolicyInsights.update`, `recommender.iamPolicyRecommendations.get`, `recommender.iamPolicyRecommendations.list`, `recommender.iamPolicyRecommendations.update`, `recommender.storageBucketSoftDeleteInsights.get`, `recommender.storageBucketSoftDeleteInsights.list`, `recommender.storageBucketSoftDeleteInsights.update`, `recommender.storageBucketSoftDeleteRecommendations.get`, `recommender.storageBucketSoftDeleteRecommendations.list`, `recommender.storageBucketSoftDeleteRecommendations.update`, `remotebuildexecution.blobs.get`, `resourcemanager.hierarchyNodes.listEffectiveTags`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`, `stackdriver.projects.get`, `stackdriver.resourceMetadata.list`, `storage.anywhereCaches.create`, `storage.anywhereCaches.disable`, `storage.anywhereCaches.get`, `storage.anywhereCaches.list`, `storage.anywhereCaches.pause`, `storage.anywhereCaches.resume`, `storage.anywhereCaches.update`, `storage.bucketOperations.cancel`, `storage.bucketOperations.get`, `storage.bucketOperations.list`, `storage.buckets.create`, `storage.buckets.createTagBinding`, `storage.buckets.delete`, `storage.buckets.deleteTagBinding`, `storage.buckets.enableObjectRetention`, `storage.buckets.get`, `storage.buckets.getIamPolicy`, `storage.buckets.getIpFilter`, `storage.buckets.getObjectInsights`, `storage.buckets.list`, `storage.buckets.listEffectiveTags`, `storage.buckets.listTagBindings`, `storage.buckets.relocate`, `storage.buckets.restore`, `storage.buckets.setIamPolicy`, `storage.buckets.setIpFilter`, `storage.buckets.update`, `storage.buckets.viewIntelligenceDetails`, `storage.buckets.viewSecurityIntelligenceDetails`, `storage.featureConfigs.create`, `storage.featureConfigs.delete`, `storage.featureConfigs.get`, `storage.featureConfigs.list`, `storage.featureConfigs.update`, `storage.folders.create`, `storage.folders.delete`, `storage.folders.get`, `storage.folders.list`, `storage.folders.rename`, `storage.intelligenceConfigs.get`, `storage.intelligenceConfigs.update`, `storage.managedFolders.create`, `storage.managedFolders.delete`, `storage.managedFolders.get`, `storage.managedFolders.getIamPolicy`, `storage.managedFolders.list`, `storage.managedFolders.setIamPolicy`, `storage.managedFolders.update`, `storage.multipartUploads.abort`, `storage.multipartUploads.create`, `storage.multipartUploads.list`, `storage.multipartUploads.listParts`, `storage.objects.create`, `storage.objects.createContext`, `storage.objects.delete`, `storage.objects.deleteContext`, `storage.objects.get`, `storage.objects.getIamPolicy`, `storage.objects.list`, `storage.objects.move`, `storage.objects.overrideUnlockedRetention`, `storage.objects.restore`, `storage.objects.setIamPolicy`, `storage.objects.setRetention`, `storage.objects.update`, `storage.objects.updateContext`, `storagebatchoperations.bucketOperations.get`, `storagebatchoperations.bucketOperations.list`, `storagebatchoperations.jobs.cancel`, `storagebatchoperations.jobs.create`, `storagebatchoperations.jobs.delete`, `storagebatchoperations.jobs.get`, `storagebatchoperations.jobs.list`, `storagebatchoperations.locations.get`, `storagebatchoperations.locations.list`, `storagebatchoperations.operations.cancel`, `storagebatchoperations.operations.delete`, `storagebatchoperations.operations.get`, `storagebatchoperations.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/datapipelines.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `datapipelines.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datapipelines.admin`, `roles/datapipelines.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datapipelines.pipelines.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datapipelines.admin` |
| `datapipelines.pipelines.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datapipelines.admin` |
| `datapipelines.pipelines.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datapipelines.admin`, `roles/datapipelines.viewer`, `roles/iam.supportUser` |
| `datapipelines.pipelines.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datapipelines.admin`, `roles/datapipelines.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datapipelines.pipelines.run` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datapipelines.admin`, `roles/datapipelines.invoker` |
| `datapipelines.pipelines.stop` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datapipelines.admin` |
| `datapipelines.pipelines.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datapipelines.admin` |

## Notes

- Roles and permissions of the `datapipelines` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/datapipelines (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
