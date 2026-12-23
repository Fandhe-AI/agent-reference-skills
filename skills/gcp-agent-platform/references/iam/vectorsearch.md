---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch
---

# Vector Search IAM roles and permissions

## Signature / Usage

Predefined roles of `vectorsearch` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `vectorsearch.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/vectorsearch.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Vector Search Admin (`roles/vectorsearch.admin`)

- Grants full access to all vectorsearch resources.
- Permissions (26): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vectorsearch.collections.create`, `vectorsearch.collections.delete`, `vectorsearch.collections.get`, `vectorsearch.collections.list`, `vectorsearch.collections.update`, `vectorsearch.dataObjects.create`, `vectorsearch.dataObjects.delete`, `vectorsearch.dataObjects.export`, `vectorsearch.dataObjects.get`, `vectorsearch.dataObjects.import`, `vectorsearch.dataObjects.query`, `vectorsearch.dataObjects.search`, `vectorsearch.dataObjects.update`, `vectorsearch.indexes.create`, `vectorsearch.indexes.delete`, `vectorsearch.indexes.get`, `vectorsearch.indexes.list`, `vectorsearch.indexes.update`, `vectorsearch.locations.get`, `vectorsearch.locations.list`, `vectorsearch.operations.cancel`, `vectorsearch.operations.delete`, `vectorsearch.operations.get`, `vectorsearch.operations.list`

#### Vector Search Viewer (`roles/vectorsearch.viewer`)

- Grants read access to all vectorsearch resources.
- Permissions (14): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vectorsearch.collections.get`, `vectorsearch.collections.list`, `vectorsearch.dataObjects.export`, `vectorsearch.dataObjects.get`, `vectorsearch.dataObjects.query`, `vectorsearch.dataObjects.search`, `vectorsearch.indexes.get`, `vectorsearch.indexes.list`, `vectorsearch.locations.get`, `vectorsearch.locations.list`, `vectorsearch.operations.get`, `vectorsearch.operations.list`

#### Vector Search Collection Writer (`roles/vectorsearch.collectionWriter`)

- Grants read-write access to Collections.
- Permissions (13): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vectorsearch.collections.create`, `vectorsearch.collections.delete`, `vectorsearch.collections.get`, `vectorsearch.collections.list`, `vectorsearch.collections.update`, `vectorsearch.locations.get`, `vectorsearch.locations.list`, `vectorsearch.operations.cancel`, `vectorsearch.operations.delete`, `vectorsearch.operations.get`, `vectorsearch.operations.list`

#### Vector Search DataObject Writer (`roles/vectorsearch.dataObjectWriter`)

- Grants read-write access to DataObjects and read access to parent Collections.
- Permissions (14): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vectorsearch.collections.get`, `vectorsearch.collections.list`, `vectorsearch.dataObjects.create`, `vectorsearch.dataObjects.delete`, `vectorsearch.dataObjects.export`, `vectorsearch.dataObjects.get`, `vectorsearch.dataObjects.import`, `vectorsearch.dataObjects.query`, `vectorsearch.dataObjects.search`, `vectorsearch.dataObjects.update`, `vectorsearch.locations.get`, `vectorsearch.locations.list`

#### Vector Search Index Writer (`roles/vectorsearch.indexWriter`)

- Grants read-write access to Indexes and read access to parent Collections.
- Permissions (15): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vectorsearch.collections.get`, `vectorsearch.collections.list`, `vectorsearch.indexes.create`, `vectorsearch.indexes.delete`, `vectorsearch.indexes.get`, `vectorsearch.indexes.list`, `vectorsearch.indexes.update`, `vectorsearch.locations.get`, `vectorsearch.locations.list`, `vectorsearch.operations.cancel`, `vectorsearch.operations.delete`, `vectorsearch.operations.get`, `vectorsearch.operations.list`

#### Vector Search Service Agent (`roles/vectorsearch.serviceAgent`)

- Gives Vector Search access to read Cloud Storage buckets, read/create objects, use Vertex Models, and call Discovery Engine RankService.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (16): `aiplatform.batchPredictionJobs.create`, `aiplatform.batchPredictionJobs.get`, `aiplatform.endpoints.predict`, `cloudquotas.quotas.get`, `discoveryengine.rankingConfigs.rank`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list`, `vectorsearch.collections.create`, `vectorsearch.collections.delete`, `vectorsearch.dataObjects.create`, `vectorsearch.dataObjects.delete`, `vectorsearch.dataObjects.import`, `vectorsearch.dataObjects.update`, `vectorsearch.indexes.delete`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/vectorsearch.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `vectorsearch.collections.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.collectionWriter` (+2 service agent roles) |
| `vectorsearch.collections.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.collectionWriter` (+3 service agent roles) |
| `vectorsearch.collections.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.dataObjectWriter`, `roles/vectorsearch.indexWriter` (+1 service agent role) |
| `vectorsearch.collections.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.dataObjectWriter`, `roles/vectorsearch.indexWriter`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `vectorsearch.collections.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.collectionWriter` (+1 service agent role) |
| `vectorsearch.dataObjects.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.dataObjectWriter` (+2 service agent roles) |
| `vectorsearch.dataObjects.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.dataObjectWriter` (+3 service agent roles) |
| `vectorsearch.dataObjects.export` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.dataObjectWriter` |
| `vectorsearch.dataObjects.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.dataObjectWriter` (+1 service agent role) |
| `vectorsearch.dataObjects.import` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.dataObjectWriter` (+2 service agent roles) |
| `vectorsearch.dataObjects.query` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.dataObjectWriter` (+1 service agent role) |
| `vectorsearch.dataObjects.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.dataObjectWriter` (+1 service agent role) |
| `vectorsearch.dataObjects.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.dataObjectWriter` (+2 service agent roles) |
| `vectorsearch.indexes.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.indexWriter` (+1 service agent role) |
| `vectorsearch.indexes.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.indexWriter` (+3 service agent roles) |
| `vectorsearch.indexes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.indexWriter` (+1 service agent role) |
| `vectorsearch.indexes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vectorsearch.indexWriter`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `vectorsearch.indexes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.indexWriter` |
| `vectorsearch.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.dataObjectWriter`, `roles/vectorsearch.indexWriter` |
| `vectorsearch.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.dataObjectWriter`, `roles/vectorsearch.indexWriter`, `roles/wiz.cloudInventoryViewer` |
| `vectorsearch.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.indexWriter` |
| `vectorsearch.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vectorsearch.admin`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.indexWriter` |
| `vectorsearch.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.indexWriter` (+2 service agent roles) |
| `vectorsearch.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vectorsearch.admin`, `roles/vectorsearch.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vectorsearch.collectionWriter`, `roles/vectorsearch.indexWriter` (+1 service agent role) |

## Notes

- Roles and permissions of the `vectorsearch` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
