---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/ml
---

# AI Platform IAM roles and permissions

## Signature / Usage

Predefined roles of `ml` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `ml.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/ml.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### AI Platform Admin (`roles/ml.admin`)

- Provides full access to AI Platform resources, and its jobs, operations, models, and versions. Lowest-level resources where you can grant this role: - Project
- Permissions (40): `ml.jobs.cancel`, `ml.jobs.create`, `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.jobs.setIamPolicy`, `ml.jobs.update`, `ml.locations.get`, `ml.locations.list`, `ml.models.create`, `ml.models.delete`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.models.predict`, `ml.models.setIamPolicy`, `ml.models.update`, `ml.operations.cancel`, `ml.operations.get`, `ml.operations.list`, `ml.projects.getConfig`, `ml.studies.create`, `ml.studies.delete`, `ml.studies.get`, `ml.studies.getIamPolicy`, `ml.studies.list`, `ml.studies.setIamPolicy`, `ml.trials.create`, `ml.trials.delete`, `ml.trials.get`, `ml.trials.list`, `ml.trials.update`, `ml.versions.create`, `ml.versions.delete`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`, `ml.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### AI Platform Editor (`roles/ml.editor`)

- Editor role for AI Platform
- Permissions (37): `ml.jobs.cancel`, `ml.jobs.create`, `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.jobs.update`, `ml.locations.get`, `ml.locations.list`, `ml.models.create`, `ml.models.delete`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.models.predict`, `ml.models.update`, `ml.operations.cancel`, `ml.operations.get`, `ml.operations.list`, `ml.projects.getConfig`, `ml.studies.create`, `ml.studies.delete`, `ml.studies.get`, `ml.studies.getIamPolicy`, `ml.studies.list`, `ml.trials.create`, `ml.trials.delete`, `ml.trials.get`, `ml.trials.list`, `ml.trials.update`, `ml.versions.create`, `ml.versions.delete`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`, `ml.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### AI Platform Viewer (`roles/ml.viewer`)

- Provides read-only access to AI Platform resources. Lowest-level resources where you can grant this role: - Project
- Permissions (19): `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.locations.get`, `ml.locations.list`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.operations.get`, `ml.operations.list`, `ml.projects.getConfig`, `ml.studies.get`, `ml.studies.getIamPolicy`, `ml.studies.list`, `ml.trials.get`, `ml.trials.list`, `ml.versions.get`, `ml.versions.list`, `resourcemanager.projects.get`

#### AI Platform Developer (`roles/ml.developer`)

- Provides ability to use AI Platform resources for creating models, versions, jobs for training and prediction, and sending online prediction requests. Lowest-level resources where you can grant this role: - Project
- Permissions (29): `ml.jobs.create`, `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.locations.get`, `ml.locations.list`, `ml.models.create`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.models.predict`, `ml.operations.get`, `ml.operations.list`, `ml.projects.getConfig`, `ml.studies.create`, `ml.studies.delete`, `ml.studies.get`, `ml.studies.getIamPolicy`, `ml.studies.list`, `ml.studies.setIamPolicy`, `ml.trials.create`, `ml.trials.delete`, `ml.trials.get`, `ml.trials.list`, `ml.trials.update`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`, `resourcemanager.projects.get`

#### AI Platform Job Owner (`roles/ml.jobOwner`)

- Provides full access to all permissions for a particular job resource. This role is automatically granted to the user who creates the job. Lowest-level resources where you can grant this role: - Job
- Permissions (7): `ml.jobs.cancel`, `ml.jobs.create`, `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.jobs.setIamPolicy`, `ml.jobs.update`

#### AI Platform Model Owner (`roles/ml.modelOwner`)

- Provides full access to the model and its versions. This role is automatically granted to the user who creates the model. Lowest-level resources where you can grant this role: - Model
- Permissions (14): `ml.models.create`, `ml.models.delete`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.models.predict`, `ml.models.setIamPolicy`, `ml.models.update`, `ml.versions.create`, `ml.versions.delete`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`, `ml.versions.update`

#### AI Platform Model User (`roles/ml.modelUser`)

- Provides permissions to read the model and its versions, and use them for prediction. Lowest-level resources where you can grant this role: - Model
- Permissions (5): `ml.models.get`, `ml.models.predict`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`

#### AI Platform Operation Owner (`roles/ml.operationOwner`)

- Provides full access to all permissions for a particular operation resource. Lowest-level resources where you can grant this role: - Operation
- Permissions (3): `ml.operations.cancel`, `ml.operations.get`, `ml.operations.list`

#### AI Platform Service Agent (`roles/ml.serviceAgent`)

- AI Platform service agent can act as log writer, Cloud Storage admin, Artifact Registry Reader, BigQuery writer, and service account access token creator.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (160): `artifactregistry.attachments.get`, `artifactregistry.attachments.list`, `artifactregistry.dockerimages.get`, `artifactregistry.dockerimages.list`, `artifactregistry.files.download`, `artifactregistry.files.get`, `artifactregistry.files.list`, `artifactregistry.locations.get`, `artifactregistry.locations.list`, `artifactregistry.mavenartifacts.get`, `artifactregistry.mavenartifacts.list`, `artifactregistry.npmpackages.get`, `artifactregistry.npmpackages.list`, `artifactregistry.packages.get`, `artifactregistry.packages.list`, `artifactregistry.projectconfigs.get`, `artifactregistry.projectsettings.get`, `artifactregistry.pythonpackages.get`, `artifactregistry.pythonpackages.list`, `artifactregistry.repositories.downloadArtifacts`, `artifactregistry.repositories.exportArtifacts`, `artifactregistry.repositories.get`, `artifactregistry.repositories.list`, `artifactregistry.repositories.listEffectiveTags`, `artifactregistry.repositories.listTagBindings`, `artifactregistry.repositories.readViaVirtualRepository`, `artifactregistry.rules.get`, `artifactregistry.rules.list`, `artifactregistry.tags.get`, `artifactregistry.tags.list`, `artifactregistry.versions.get`, `artifactregistry.versions.list`, `bigquery.datasets.create`, `bigquery.datasets.get`, `bigquery.jobs.create`, `bigquery.jobs.get`, `bigquery.jobs.list`, `bigquery.jobs.update`, `bigquery.tables.create`, `bigquery.tables.get`, `bigquery.tables.getData`, `bigquery.tables.list`, `bigquery.tables.updateData`, `cloudaicompanion.instances.completeTask`, `firebase.projects.get`, `iam.serviceAccounts.get`, `iam.serviceAccounts.getAccessToken`, `iam.serviceAccounts.getOpenIdToken`, `iam.serviceAccounts.implicitDelegation`, `iam.serviceAccounts.list`, `iam.serviceAccounts.signBlob`, `iam.serviceAccounts.signJwt`, `logging.logEntries.create`, `logging.logEntries.route`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.groups.get`, `monitoring.groups.list`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `monitoring.timeSeries.list`, `orgpolicy.policy.get`, `recommender.iamPolicyInsights.get`, `recommender.iamPolicyInsights.list`, `recommender.iamPolicyInsights.update`, `recommender.iamPolicyRecommendations.get`, `recommender.iamPolicyRecommendations.list`, `recommender.iamPolicyRecommendations.update`, `recommender.storageBucketSoftDeleteInsights.get`, `recommender.storageBucketSoftDeleteInsights.list`, `recommender.storageBucketSoftDeleteInsights.update`, `recommender.storageBucketSoftDeleteRecommendations.get`, `recommender.storageBucketSoftDeleteRecommendations.list`, `recommender.storageBucketSoftDeleteRecommendations.update`, `resourcemanager.hierarchyNodes.listEffectiveTags`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`, `stackdriver.resourceMetadata.list`, `storage.anywhereCaches.create`, `storage.anywhereCaches.disable`, `storage.anywhereCaches.get`, `storage.anywhereCaches.list`, `storage.anywhereCaches.pause`, `storage.anywhereCaches.resume`, `storage.anywhereCaches.update`, `storage.bucketOperations.cancel`, `storage.bucketOperations.get`, `storage.bucketOperations.list`, `storage.buckets.create`, `storage.buckets.createTagBinding`, `storage.buckets.delete`, `storage.buckets.deleteTagBinding`, `storage.buckets.enableObjectRetention`, `storage.buckets.get`, `storage.buckets.getIamPolicy`, `storage.buckets.getIpFilter`, `storage.buckets.getObjectInsights`, `storage.buckets.list`, `storage.buckets.listEffectiveTags`, `storage.buckets.listTagBindings`, `storage.buckets.relocate`, `storage.buckets.restore`, `storage.buckets.setIamPolicy`, `storage.buckets.setIpFilter`, `storage.buckets.update`, `storage.buckets.viewIntelligenceDetails`, `storage.buckets.viewSecurityIntelligenceDetails`, `storage.featureConfigs.create`, `storage.featureConfigs.delete`, `storage.featureConfigs.get`, `storage.featureConfigs.list`, `storage.featureConfigs.update`, `storage.folders.create`, `storage.folders.delete`, `storage.folders.get`, `storage.folders.list`, `storage.folders.rename`, `storage.intelligenceConfigs.get`, `storage.intelligenceConfigs.update`, `storage.managedFolders.create`, `storage.managedFolders.delete`, `storage.managedFolders.get`, `storage.managedFolders.getIamPolicy`, `storage.managedFolders.list`, `storage.managedFolders.setIamPolicy`, `storage.managedFolders.update`, `storage.multipartUploads.abort`, `storage.multipartUploads.create`, `storage.multipartUploads.list`, `storage.multipartUploads.listParts`, `storage.objects.create`, `storage.objects.createContext`, `storage.objects.delete`, `storage.objects.deleteContext`, `storage.objects.get`, `storage.objects.getIamPolicy`, `storage.objects.list`, `storage.objects.move`, `storage.objects.overrideUnlockedRetention`, `storage.objects.restore`, `storage.objects.setIamPolicy`, `storage.objects.setRetention`, `storage.objects.update`, `storage.objects.updateContext`, `storagebatchoperations.bucketOperations.get`, `storagebatchoperations.bucketOperations.list`, `storagebatchoperations.jobs.cancel`, `storagebatchoperations.jobs.create`, `storagebatchoperations.jobs.delete`, `storagebatchoperations.jobs.get`, `storagebatchoperations.jobs.list`, `storagebatchoperations.locations.get`, `storagebatchoperations.locations.list`, `storagebatchoperations.operations.cancel`, `storagebatchoperations.operations.delete`, `storagebatchoperations.operations.get`, `storagebatchoperations.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/ml.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it at its lowest-level resource (Project) with `gcloud projects add-iam-policy-binding`. To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `ml.jobs.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.jobOwner` |
| `ml.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer`, `roles/ml.jobOwner` (+2 service agent roles) |
| `ml.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.jobOwner` (+2 service agent roles) |
| `ml.jobs.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.jobOwner` (+1 service agent role) |
| `ml.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.jobOwner` (+2 service agent roles) |
| `ml.jobs.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/ml.admin`, `roles/ml.jobOwner` |
| `ml.jobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.jobOwner` |
| `ml.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.models.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.models.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.models.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner`, `roles/ml.modelUser` (+1 service agent role) |
| `ml.models.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.models.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner` (+2 service agent roles) |
| `ml.models.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner`, `roles/ml.modelUser` (+1 service agent role) |
| `ml.models.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/ml.admin`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.models.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.operationOwner` |
| `ml.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.operationOwner` (+2 service agent roles) |
| `ml.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.operationOwner` (+1 service agent role) |
| `ml.projects.getConfig` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.studies.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/ml.admin`, `roles/ml.developer` (+1 service agent role) |
| `ml.trials.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer` (+1 service agent role) |
| `ml.trials.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer` (+1 service agent role) |
| `ml.trials.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.trials.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer` (+1 service agent role) |
| `ml.trials.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.developer` (+1 service agent role) |
| `ml.versions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.versions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.modelOwner` (+1 service agent role) |
| `ml.versions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner`, `roles/ml.modelUser` (+2 service agent roles) |
| `ml.versions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner`, `roles/ml.modelUser` (+2 service agent roles) |
| `ml.versions.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ml.admin`, `roles/ml.editor`, `roles/iam.supportUser`, `roles/ml.developer`, `roles/ml.modelOwner`, `roles/ml.modelUser` (+1 service agent role) |
| `ml.versions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ml.admin`, `roles/ml.editor`, `roles/ml.modelOwner` (+1 service agent role) |

## Notes

- Roles and permissions of the `ml` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Shut down product: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The roles on this page are kept only for auditing existing IAM policies that still grant them; for the current service, see the Agent Platform (`aiplatform`) roles in [aiplatform-1.md](./aiplatform-1.md) to [aiplatform-6.md](./aiplatform-6.md).
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/ml (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
