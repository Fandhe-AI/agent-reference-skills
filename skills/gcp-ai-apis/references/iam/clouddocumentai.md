---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/clouddocumentai
---

# Document AI IAM roles and permissions

## Signature / Usage

Predefined roles of `clouddocumentai` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `documentai.*` namespace). Roles can also include permissions of other services (for example `cloudkms.keyHandles.create` in `roles/documentai.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Document AI Administrator (`roles/documentai.admin`)

- Launch stage: Beta
- Grants full access to all resources in Document AI
- Permissions (71): `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `documentai.datasetSchemas.get`, `documentai.datasetSchemas.update`, `documentai.datasets.createDocuments`, `documentai.datasets.deleteDocuments`, `documentai.datasets.get`, `documentai.datasets.getDocuments`, `documentai.datasets.listDocuments`, `documentai.datasets.update`, `documentai.datasets.updateDocuments`, `documentai.evaluationDocuments.get`, `documentai.evaluations.create`, `documentai.evaluations.get`, `documentai.evaluations.list`, `documentai.humanReviewConfigs.get`, `documentai.humanReviewConfigs.review`, `documentai.humanReviewConfigs.update`, `documentai.labelerPools.create`, `documentai.labelerPools.delete`, `documentai.labelerPools.get`, `documentai.labelerPools.list`, `documentai.locations.get`, `documentai.locations.list`, `documentai.operations.getLegacy`, `documentai.processedDocumentsSets.get`, `documentai.processedDocumentsSets.getDocuments`, `documentai.processedDocumentsSets.listDocuments`, `documentai.processorTypes.get`, `documentai.processorTypes.list`, `documentai.processorVersions.create`, `documentai.processorVersions.delete`, `documentai.processorVersions.get`, `documentai.processorVersions.list`, `documentai.processorVersions.processBatch`, `documentai.processorVersions.processOnline`, `documentai.processorVersions.update`, `documentai.processors.create`, `documentai.processors.delete`, `documentai.processors.fetchHumanReviewDetails`, `documentai.processors.get`, `documentai.processors.list`, `documentai.processors.processBatch`, `documentai.processors.processOnline`, `documentai.processors.update`, `documentai.rules.create`, `documentai.rules.delete`, `documentai.rules.generate`, `documentai.rules.get`, `documentai.rules.list`, `documentai.rules.update`, `documentai.schemaVersions.create`, `documentai.schemaVersions.delete`, `documentai.schemaVersions.get`, `documentai.schemaVersions.list`, `documentai.schemaVersions.update`, `documentai.schemas.create`, `documentai.schemas.delete`, `documentai.schemas.get`, `documentai.schemas.list`, `documentai.schemas.update`, `documentai.validators.create`, `documentai.validators.delete`, `documentai.validators.get`, `documentai.validators.list`, `documentai.validators.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Document AI Editor (`roles/documentai.editor`)

- Launch stage: Beta
- Grants access to use all resources in Document AI
- Permissions (71): `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `documentai.datasetSchemas.get`, `documentai.datasetSchemas.update`, `documentai.datasets.createDocuments`, `documentai.datasets.deleteDocuments`, `documentai.datasets.get`, `documentai.datasets.getDocuments`, `documentai.datasets.listDocuments`, `documentai.datasets.update`, `documentai.datasets.updateDocuments`, `documentai.evaluationDocuments.get`, `documentai.evaluations.create`, `documentai.evaluations.get`, `documentai.evaluations.list`, `documentai.humanReviewConfigs.get`, `documentai.humanReviewConfigs.review`, `documentai.humanReviewConfigs.update`, `documentai.labelerPools.create`, `documentai.labelerPools.delete`, `documentai.labelerPools.get`, `documentai.labelerPools.list`, `documentai.locations.get`, `documentai.locations.list`, `documentai.operations.getLegacy`, `documentai.processedDocumentsSets.get`, `documentai.processedDocumentsSets.getDocuments`, `documentai.processedDocumentsSets.listDocuments`, `documentai.processorTypes.get`, `documentai.processorTypes.list`, `documentai.processorVersions.create`, `documentai.processorVersions.delete`, `documentai.processorVersions.get`, `documentai.processorVersions.list`, `documentai.processorVersions.processBatch`, `documentai.processorVersions.processOnline`, `documentai.processorVersions.update`, `documentai.processors.create`, `documentai.processors.delete`, `documentai.processors.fetchHumanReviewDetails`, `documentai.processors.get`, `documentai.processors.list`, `documentai.processors.processBatch`, `documentai.processors.processOnline`, `documentai.processors.update`, `documentai.rules.create`, `documentai.rules.delete`, `documentai.rules.generate`, `documentai.rules.get`, `documentai.rules.list`, `documentai.rules.update`, `documentai.schemaVersions.create`, `documentai.schemaVersions.delete`, `documentai.schemaVersions.get`, `documentai.schemaVersions.list`, `documentai.schemaVersions.update`, `documentai.schemas.create`, `documentai.schemas.delete`, `documentai.schemas.get`, `documentai.schemas.list`, `documentai.schemas.update`, `documentai.validators.create`, `documentai.validators.delete`, `documentai.validators.get`, `documentai.validators.list`, `documentai.validators.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Document AI Viewer (`roles/documentai.viewer`)

- Launch stage: Beta
- Grants access to view all resources and process documents in Document AI
- Permissions (38): `documentai.datasetSchemas.get`, `documentai.datasets.get`, `documentai.datasets.getDocuments`, `documentai.datasets.listDocuments`, `documentai.evaluationDocuments.get`, `documentai.evaluations.get`, `documentai.evaluations.list`, `documentai.humanReviewConfigs.get`, `documentai.humanReviewConfigs.review`, `documentai.labelerPools.get`, `documentai.labelerPools.list`, `documentai.locations.get`, `documentai.locations.list`, `documentai.operations.getLegacy`, `documentai.processedDocumentsSets.get`, `documentai.processedDocumentsSets.getDocuments`, `documentai.processedDocumentsSets.listDocuments`, `documentai.processorTypes.get`, `documentai.processorTypes.list`, `documentai.processorVersions.get`, `documentai.processorVersions.list`, `documentai.processorVersions.processBatch`, `documentai.processorVersions.processOnline`, `documentai.processors.fetchHumanReviewDetails`, `documentai.processors.get`, `documentai.processors.list`, `documentai.processors.processBatch`, `documentai.processors.processOnline`, `documentai.rules.get`, `documentai.rules.list`, `documentai.schemaVersions.get`, `documentai.schemaVersions.list`, `documentai.schemas.get`, `documentai.schemas.list`, `documentai.validators.get`, `documentai.validators.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Document AI API User (`roles/documentai.apiUser`)

- Launch stage: Beta
- Grants access to process documents in Document AI
- Permissions (6): `documentai.humanReviewConfigs.review`, `documentai.operations.getLegacy`, `documentai.processorVersions.processBatch`, `documentai.processorVersions.processOnline`, `documentai.processors.processBatch`, `documentai.processors.processOnline`

#### DocumentAI Core Service Agent (`roles/documentaicore.serviceAgent`)

- Gives DocumentAI Core Service Account access to consumer resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (8): `automl.models.predict`, `documentai.humanReviewConfigs.review`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/documentai.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `documentai.datasetSchemas.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.datasetSchemas.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.datasets.createDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` (+1 service agent role) |
| `documentai.datasets.deleteDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.datasets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.datasets.getDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.datasets.listDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.datasets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.datasets.updateDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.evaluationDocuments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.evaluations.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.evaluations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.evaluations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.humanReviewConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.humanReviewConfigs.review` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` (+1 service agent role) |
| `documentai.humanReviewConfigs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.labelerPools.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.labelerPools.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.labelerPools.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.labelerPools.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.operations.getLegacy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` |
| `documentai.processedDocumentsSets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processedDocumentsSets.getDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processedDocumentsSets.listDocuments` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processorTypes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processorTypes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.processorVersions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.processorVersions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.processorVersions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processorVersions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.processorVersions.processBatch` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` |
| `documentai.processorVersions.processOnline` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` (+1 service agent role) |
| `documentai.processorVersions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.processors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.processors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.processors.fetchHumanReviewDetails` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.processors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `documentai.processors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.processors.processBatch` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` (+1 service agent role) |
| `documentai.processors.processOnline` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/documentai.apiUser`, `roles/iam.supportUser` (+1 service agent role) |
| `documentai.processors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.rules.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.rules.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.rules.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.rules.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.rules.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.rules.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemaVersions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemaVersions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemaVersions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.schemaVersions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.schemaVersions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemas.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemas.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.schemas.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.schemas.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.schemas.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.validators.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.validators.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |
| `documentai.validators.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.supportUser` |
| `documentai.validators.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/documentai.admin`, `roles/documentai.editor`, `roles/documentai.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `documentai.validators.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/documentai.admin`, `roles/documentai.editor` |

## Notes

- Roles and permissions of the `clouddocumentai` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/clouddocumentai (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
