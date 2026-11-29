---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtranslate
---

# Translation IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudtranslate` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudtranslate.*` namespace). Roles can also include permissions of other services (for example `automl.models.get` in `roles/cloudtranslate.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Translation API Admin (`roles/cloudtranslate.admin`)

- Full access to all Cloud Translation resources
- Permissions (52): `automl.models.get`, `automl.models.predict`, `cloudtranslate.adaptiveMtDatasets.create`, `cloudtranslate.adaptiveMtDatasets.delete`, `cloudtranslate.adaptiveMtDatasets.get`, `cloudtranslate.adaptiveMtDatasets.import`, `cloudtranslate.adaptiveMtDatasets.list`, `cloudtranslate.adaptiveMtDatasets.predict`, `cloudtranslate.adaptiveMtFiles.delete`, `cloudtranslate.adaptiveMtFiles.get`, `cloudtranslate.adaptiveMtFiles.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.create`, `cloudtranslate.customModels.delete`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.customModels.predict`, `cloudtranslate.datasets.create`, `cloudtranslate.datasets.delete`, `cloudtranslate.datasets.export`, `cloudtranslate.datasets.get`, `cloudtranslate.datasets.import`, `cloudtranslate.datasets.list`, `cloudtranslate.generalModels.batchDocPredict`, `cloudtranslate.generalModels.batchPredict`, `cloudtranslate.generalModels.docPredict`, `cloudtranslate.generalModels.get`, `cloudtranslate.generalModels.predict`, `cloudtranslate.glossaries.batchDocPredict`, `cloudtranslate.glossaries.batchPredict`, `cloudtranslate.glossaries.create`, `cloudtranslate.glossaries.delete`, `cloudtranslate.glossaries.docPredict`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaries.predict`, `cloudtranslate.glossaries.update`, `cloudtranslate.glossaryentries.create`, `cloudtranslate.glossaryentries.delete`, `cloudtranslate.glossaryentries.get`, `cloudtranslate.glossaryentries.list`, `cloudtranslate.glossaryentries.update`, `cloudtranslate.languageDetectionModels.predict`, `cloudtranslate.locations.get`, `cloudtranslate.locations.list`, `cloudtranslate.operations.cancel`, `cloudtranslate.operations.delete`, `cloudtranslate.operations.get`, `cloudtranslate.operations.list`, `cloudtranslate.operations.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Translation API Editor (`roles/cloudtranslate.editor`)

- Editor of all Cloud Translation resources
- Permissions (52): `automl.models.get`, `automl.models.predict`, `cloudtranslate.adaptiveMtDatasets.create`, `cloudtranslate.adaptiveMtDatasets.delete`, `cloudtranslate.adaptiveMtDatasets.get`, `cloudtranslate.adaptiveMtDatasets.import`, `cloudtranslate.adaptiveMtDatasets.list`, `cloudtranslate.adaptiveMtDatasets.predict`, `cloudtranslate.adaptiveMtFiles.delete`, `cloudtranslate.adaptiveMtFiles.get`, `cloudtranslate.adaptiveMtFiles.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.create`, `cloudtranslate.customModels.delete`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.customModels.predict`, `cloudtranslate.datasets.create`, `cloudtranslate.datasets.delete`, `cloudtranslate.datasets.export`, `cloudtranslate.datasets.get`, `cloudtranslate.datasets.import`, `cloudtranslate.datasets.list`, `cloudtranslate.generalModels.batchDocPredict`, `cloudtranslate.generalModels.batchPredict`, `cloudtranslate.generalModels.docPredict`, `cloudtranslate.generalModels.get`, `cloudtranslate.generalModels.predict`, `cloudtranslate.glossaries.batchDocPredict`, `cloudtranslate.glossaries.batchPredict`, `cloudtranslate.glossaries.create`, `cloudtranslate.glossaries.delete`, `cloudtranslate.glossaries.docPredict`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaries.predict`, `cloudtranslate.glossaries.update`, `cloudtranslate.glossaryentries.create`, `cloudtranslate.glossaryentries.delete`, `cloudtranslate.glossaryentries.get`, `cloudtranslate.glossaryentries.list`, `cloudtranslate.glossaryentries.update`, `cloudtranslate.languageDetectionModels.predict`, `cloudtranslate.locations.get`, `cloudtranslate.locations.list`, `cloudtranslate.operations.cancel`, `cloudtranslate.operations.delete`, `cloudtranslate.operations.get`, `cloudtranslate.operations.list`, `cloudtranslate.operations.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Translation API User (`roles/cloudtranslate.user`)

- User of Cloud Translation and AutoML models
- Permissions (34): `automl.models.get`, `automl.models.predict`, `cloudtranslate.adaptiveMtDatasets.get`, `cloudtranslate.adaptiveMtDatasets.list`, `cloudtranslate.adaptiveMtDatasets.predict`, `cloudtranslate.adaptiveMtFiles.get`, `cloudtranslate.adaptiveMtFiles.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.customModels.predict`, `cloudtranslate.datasets.get`, `cloudtranslate.datasets.list`, `cloudtranslate.generalModels.batchDocPredict`, `cloudtranslate.generalModels.batchPredict`, `cloudtranslate.generalModels.docPredict`, `cloudtranslate.generalModels.get`, `cloudtranslate.generalModels.predict`, `cloudtranslate.glossaries.batchDocPredict`, `cloudtranslate.glossaries.batchPredict`, `cloudtranslate.glossaries.docPredict`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaries.predict`, `cloudtranslate.glossaryentries.get`, `cloudtranslate.glossaryentries.list`, `cloudtranslate.languageDetectionModels.predict`, `cloudtranslate.locations.get`, `cloudtranslate.locations.list`, `cloudtranslate.operations.get`, `cloudtranslate.operations.list`, `cloudtranslate.operations.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Translation API Viewer (`roles/cloudtranslate.viewer`)

- Viewer of all Translation resources
- Permissions (22): `automl.models.get`, `cloudtranslate.adaptiveMtDatasets.get`, `cloudtranslate.adaptiveMtDatasets.list`, `cloudtranslate.adaptiveMtFiles.get`, `cloudtranslate.adaptiveMtFiles.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.datasets.get`, `cloudtranslate.datasets.list`, `cloudtranslate.generalModels.get`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaryentries.get`, `cloudtranslate.glossaryentries.list`, `cloudtranslate.locations.get`, `cloudtranslate.locations.list`, `cloudtranslate.operations.get`, `cloudtranslate.operations.list`, `cloudtranslate.operations.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Translation API Service Agent (`roles/cloudtranslate.serviceAgent`)

- Gives Cloud Translation Service Account access to consumer resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (10): `automl.datasets.export`, `automl.datasets.get`, `automl.datasets.list`, `automl.models.get`, `automl.models.list`, `automl.operations.get`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudtranslate.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudtranslate.adaptiveMtDatasets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.adaptiveMtDatasets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.adaptiveMtDatasets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.adaptiveMtDatasets.import` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.adaptiveMtDatasets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudtranslate.adaptiveMtDatasets.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.adaptiveMtFiles.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.adaptiveMtFiles.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.adaptiveMtFiles.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudtranslate.adaptiveMtSentences.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudtranslate.customModels.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.customModels.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.customModels.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/translationhub.admin`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `cloudtranslate.customModels.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/translationhub.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/translationhub.portalUser`, `roles/wiz.cloudInventoryViewer` |
| `cloudtranslate.customModels.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/translationhub.admin`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `cloudtranslate.datasets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.datasets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.datasets.export` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/iam.supportUser` |
| `cloudtranslate.datasets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.datasets.import` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.datasets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `cloudtranslate.generalModels.batchDocPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.generalModels.batchPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.generalModels.docPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.generalModels.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.generalModels.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.glossaries.batchDocPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.glossaries.batchPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.glossaries.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/translationhub.admin` |
| `cloudtranslate.glossaries.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/translationhub.admin` |
| `cloudtranslate.glossaries.docPredict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.glossaries.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/translationhub.admin`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `cloudtranslate.glossaries.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/translationhub.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/translationhub.portalUser`, `roles/wiz.cloudInventoryViewer` |
| `cloudtranslate.glossaries.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/translationhub.admin`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `cloudtranslate.glossaries.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.glossaryentries.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.glossaryentries.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.glossaryentries.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.glossaryentries.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudtranslate.glossaryentries.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.languageDetectionModels.predict` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/iam.supportUser` |
| `cloudtranslate.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `cloudtranslate.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor` |
| `cloudtranslate.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |
| `cloudtranslate.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudtranslate.operations.wait` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudtranslate.admin`, `roles/cloudtranslate.editor`, `roles/cloudtranslate.user`, `roles/cloudtranslate.viewer`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `cloudtranslate` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtranslate (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
