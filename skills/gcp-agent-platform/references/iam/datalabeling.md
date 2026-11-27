---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/datalabeling
---

# AI Platform Data Labeling Service IAM roles and permissions

## Signature / Usage

Predefined roles of `datalabeling` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `datalabeling.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/datalabeling.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Data Labeling Service Admin (`roles/datalabeling.admin`)

- Launch stage: Beta
- Full access to all Data Labeling resources
- Permissions (27): `datalabeling.annotateddatasets.delete`, `datalabeling.annotateddatasets.get`, `datalabeling.annotateddatasets.label`, `datalabeling.annotateddatasets.list`, `datalabeling.annotationspecsets.create`, `datalabeling.annotationspecsets.delete`, `datalabeling.annotationspecsets.get`, `datalabeling.annotationspecsets.list`, `datalabeling.dataitems.get`, `datalabeling.dataitems.list`, `datalabeling.datasets.create`, `datalabeling.datasets.delete`, `datalabeling.datasets.export`, `datalabeling.datasets.get`, `datalabeling.datasets.import`, `datalabeling.datasets.list`, `datalabeling.examples.get`, `datalabeling.examples.list`, `datalabeling.instructions.create`, `datalabeling.instructions.delete`, `datalabeling.instructions.get`, `datalabeling.instructions.list`, `datalabeling.operations.cancel`, `datalabeling.operations.get`, `datalabeling.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Labeling Service Editor (`roles/datalabeling.editor`)

- Launch stage: Beta
- Editor of all Data Labeling resources
- Permissions (27): `datalabeling.annotateddatasets.delete`, `datalabeling.annotateddatasets.get`, `datalabeling.annotateddatasets.label`, `datalabeling.annotateddatasets.list`, `datalabeling.annotationspecsets.create`, `datalabeling.annotationspecsets.delete`, `datalabeling.annotationspecsets.get`, `datalabeling.annotationspecsets.list`, `datalabeling.dataitems.get`, `datalabeling.dataitems.list`, `datalabeling.datasets.create`, `datalabeling.datasets.delete`, `datalabeling.datasets.export`, `datalabeling.datasets.get`, `datalabeling.datasets.import`, `datalabeling.datasets.list`, `datalabeling.examples.get`, `datalabeling.examples.list`, `datalabeling.instructions.create`, `datalabeling.instructions.delete`, `datalabeling.instructions.get`, `datalabeling.instructions.list`, `datalabeling.operations.cancel`, `datalabeling.operations.get`, `datalabeling.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Labeling Service Viewer (`roles/datalabeling.viewer`)

- Launch stage: Beta
- Viewer of all Data Labeling resources
- Permissions (16): `datalabeling.annotateddatasets.get`, `datalabeling.annotateddatasets.list`, `datalabeling.annotationspecsets.get`, `datalabeling.annotationspecsets.list`, `datalabeling.dataitems.get`, `datalabeling.dataitems.list`, `datalabeling.datasets.get`, `datalabeling.datasets.list`, `datalabeling.examples.get`, `datalabeling.examples.list`, `datalabeling.instructions.get`, `datalabeling.instructions.list`, `datalabeling.operations.get`, `datalabeling.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Labeling Service Agent (`roles/datalabeling.serviceAgent`)

- Gives Data Labeling service account read/write access to Cloud Storage, read/write BigQuery, update CMLE model versions, editor access to Annotation service and AutoML service.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (110): `automl.annotationSpecs.create`, `automl.annotationSpecs.delete`, `automl.annotationSpecs.get`, `automl.annotationSpecs.list`, `automl.annotationSpecs.update`, `automl.annotations.approve`, `automl.annotations.create`, `automl.annotations.list`, `automl.annotations.manipulate`, `automl.annotations.reject`, `automl.columnSpecs.get`, `automl.columnSpecs.list`, `automl.columnSpecs.update`, `automl.datasets.create`, `automl.datasets.delete`, `automl.datasets.export`, `automl.datasets.get`, `automl.datasets.import`, `automl.datasets.list`, `automl.datasets.update`, `automl.examples.delete`, `automl.examples.get`, `automl.examples.list`, `automl.examples.update`, `automl.files.delete`, `automl.files.list`, `automl.humanAnnotationTasks.create`, `automl.humanAnnotationTasks.delete`, `automl.humanAnnotationTasks.get`, `automl.humanAnnotationTasks.list`, `automl.locations.get`, `automl.locations.list`, `automl.modelEvaluations.create`, `automl.modelEvaluations.get`, `automl.modelEvaluations.list`, `automl.models.create`, `automl.models.delete`, `automl.models.deploy`, `automl.models.export`, `automl.models.get`, `automl.models.list`, `automl.models.predict`, `automl.models.undeploy`, `automl.operations.cancel`, `automl.operations.delete`, `automl.operations.get`, `automl.operations.list`, `automl.tableSpecs.get`, `automl.tableSpecs.list`, `automl.tableSpecs.update`, `bigquery.datasets.create`, `bigquery.datasets.get`, `bigquery.jobs.create`, `bigquery.jobs.get`, `bigquery.tables.create`, `bigquery.tables.get`, `bigquery.tables.getData`, `ml.jobs.create`, `ml.jobs.get`, `ml.jobs.getIamPolicy`, `ml.jobs.list`, `ml.locations.get`, `ml.locations.list`, `ml.models.create`, `ml.models.delete`, `ml.models.get`, `ml.models.getIamPolicy`, `ml.models.list`, `ml.models.predict`, `ml.models.setIamPolicy`, `ml.models.update`, `ml.operations.get`, `ml.operations.list`, `ml.projects.getConfig`, `ml.studies.create`, `ml.studies.delete`, `ml.studies.get`, `ml.studies.getIamPolicy`, `ml.studies.list`, `ml.studies.setIamPolicy`, `ml.trials.create`, `ml.trials.delete`, `ml.trials.get`, `ml.trials.list`, `ml.trials.update`, `ml.versions.create`, `ml.versions.delete`, `ml.versions.get`, `ml.versions.list`, `ml.versions.predict`, `ml.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/datalabeling.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `datalabeling.annotateddatasets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.annotateddatasets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `datalabeling.annotateddatasets.label` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/iam.supportUser` |
| `datalabeling.annotateddatasets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datalabeling.annotationspecsets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.annotationspecsets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.annotationspecsets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` |
| `datalabeling.annotationspecsets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datalabeling.dataitems.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `datalabeling.dataitems.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `datalabeling.datasets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` (+1 service agent role) |
| `datalabeling.datasets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` (+1 service agent role) |
| `datalabeling.datasets.export` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/iam.supportUser` (+2 service agent roles) |
| `datalabeling.datasets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `datalabeling.datasets.import` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` (+1 service agent role) |
| `datalabeling.datasets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `datalabeling.examples.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` |
| `datalabeling.examples.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datalabeling.instructions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.instructions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.instructions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` |
| `datalabeling.instructions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `datalabeling.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/datalabeling.admin`, `roles/datalabeling.editor` |
| `datalabeling.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `datalabeling.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/datalabeling.admin`, `roles/datalabeling.editor`, `roles/datalabeling.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |

## Notes

- Roles and permissions of the `datalabeling` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/datalabeling (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
