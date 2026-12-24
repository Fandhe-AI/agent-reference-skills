---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/biglake
---

# BigLake IAM roles and permissions

## Signature / Usage

Predefined roles of `biglake` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `biglake.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/biglake.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### BigLake Admin (`roles/biglake.admin`)

- Provides full access to all BigLake resources.
- Permissions (55): `biglake.catalogs.create`, `biglake.catalogs.delete`, `biglake.catalogs.get`, `biglake.catalogs.getIamPolicy`, `biglake.catalogs.list`, `biglake.catalogs.setIamPolicy`, `biglake.catalogs.update`, `biglake.databases.create`, `biglake.databases.delete`, `biglake.databases.get`, `biglake.databases.list`, `biglake.databases.update`, `biglake.locks.check`, `biglake.locks.create`, `biglake.locks.delete`, `biglake.locks.list`, `biglake.namespaces.create`, `biglake.namespaces.delete`, `biglake.namespaces.get`, `biglake.namespaces.getIamPolicy`, `biglake.namespaces.list`, `biglake.namespaces.setIamPolicy`, `biglake.namespaces.update`, `biglake.rowAccessPolicies.create`, `biglake.rowAccessPolicies.delete`, `biglake.rowAccessPolicies.get`, `biglake.rowAccessPolicies.getIamPolicy`, `biglake.rowAccessPolicies.list`, `biglake.rowAccessPolicies.setIamPolicy`, `biglake.rowAccessPolicies.update`, `biglake.tables.create`, `biglake.tables.createPartitions`, `biglake.tables.delete`, `biglake.tables.deletePartitions`, `biglake.tables.get`, `biglake.tables.getData`, `biglake.tables.getIamPolicy`, `biglake.tables.list`, `biglake.tables.listPartitions`, `biglake.tables.lock`, `biglake.tables.register`, `biglake.tables.setColumnDataPolicy`, `biglake.tables.setIamPolicy`, `biglake.tables.update`, `biglake.tables.updateData`, `biglake.tables.updatePartitions`, `biglake.views.create`, `biglake.views.delete`, `biglake.views.get`, `biglake.views.getIamPolicy`, `biglake.views.list`, `biglake.views.setIamPolicy`, `biglake.views.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### BigLake Editor (`roles/biglake.editor`)

- Launch stage: Beta
- Provides read and write access to all BigLake resources.
- Permissions (42): `biglake.catalogs.create`, `biglake.catalogs.delete`, `biglake.catalogs.get`, `biglake.catalogs.getIamPolicy`, `biglake.catalogs.list`, `biglake.catalogs.update`, `biglake.databases.create`, `biglake.databases.delete`, `biglake.databases.get`, `biglake.databases.list`, `biglake.databases.update`, `biglake.locks.check`, `biglake.locks.create`, `biglake.locks.delete`, `biglake.locks.list`, `biglake.namespaces.create`, `biglake.namespaces.delete`, `biglake.namespaces.get`, `biglake.namespaces.getIamPolicy`, `biglake.namespaces.list`, `biglake.namespaces.update`, `biglake.tables.create`, `biglake.tables.createPartitions`, `biglake.tables.delete`, `biglake.tables.deletePartitions`, `biglake.tables.get`, `biglake.tables.getData`, `biglake.tables.getIamPolicy`, `biglake.tables.list`, `biglake.tables.listPartitions`, `biglake.tables.lock`, `biglake.tables.update`, `biglake.tables.updateData`, `biglake.tables.updatePartitions`, `biglake.views.create`, `biglake.views.delete`, `biglake.views.get`, `biglake.views.getIamPolicy`, `biglake.views.list`, `biglake.views.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### BigLake Viewer (`roles/biglake.viewer`)

- Provides read-only access to all BigLake resources.
- Permissions (19): `biglake.catalogs.get`, `biglake.catalogs.getIamPolicy`, `biglake.catalogs.list`, `biglake.databases.get`, `biglake.databases.list`, `biglake.locks.list`, `biglake.namespaces.get`, `biglake.namespaces.getIamPolicy`, `biglake.namespaces.list`, `biglake.tables.get`, `biglake.tables.getData`, `biglake.tables.getIamPolicy`, `biglake.tables.list`, `biglake.tables.listPartitions`, `biglake.views.get`, `biglake.views.getIamPolicy`, `biglake.views.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### BigLake Metadata Viewer (`roles/biglake.metadataViewer`)

- Launch stage: Beta
- Provides read-only metadata access to all BigLake resources.
- Permissions (15): `biglake.catalogs.get`, `biglake.catalogs.getIamPolicy`, `biglake.catalogs.list`, `biglake.namespaces.get`, `biglake.namespaces.getIamPolicy`, `biglake.namespaces.list`, `biglake.tables.get`, `biglake.tables.getIamPolicy`, `biglake.tables.list`, `biglake.tables.listPartitions`, `biglake.views.get`, `biglake.views.getIamPolicy`, `biglake.views.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/biglake.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `biglake.catalogs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+2 service agent roles) |
| `biglake.catalogs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.catalogs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+3 service agent roles) |
| `biglake.catalogs.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.catalogs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.catalogs.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.databasesAdmin` |
| `biglake.catalogs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.databases.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.databases.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.databases.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` |
| `biglake.databases.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.databases.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.locks.check` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.locks.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.locks.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.locks.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.namespaces.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.namespaces.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.namespaces.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+2 service agent roles) |
| `biglake.namespaces.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.namespaces.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `biglake.namespaces.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.databasesAdmin` |
| `biglake.namespaces.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.rowAccessPolicies.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/iam.databasesAdmin` |
| `biglake.rowAccessPolicies.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/iam.databasesAdmin` |
| `biglake.rowAccessPolicies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` |
| `biglake.rowAccessPolicies.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.rowAccessPolicies.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.rowAccessPolicies.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.databasesAdmin` |
| `biglake.rowAccessPolicies.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/iam.databasesAdmin` |
| `biglake.tables.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.tables.createPartitions` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.tables.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.tables.deletePartitions` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.tables.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+2 service agent roles) |
| `biglake.tables.getData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+2 service agent roles) |
| `biglake.tables.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.tables.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `biglake.tables.listPartitions` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` |
| `biglake.tables.lock` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.tables.register` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.tables.setColumnDataPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/iam.databasesAdmin` |
| `biglake.tables.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.databasesAdmin` |
| `biglake.tables.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.tables.updateData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` (+1 service agent role) |
| `biglake.tables.updatePartitions` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.views.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.views.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |
| `biglake.views.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` |
| `biglake.views.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.views.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/biglake.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/biglake.metadataViewer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `biglake.views.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/biglake.admin`, `roles/iam.securityAdmin`, `roles/iam.databasesAdmin` |
| `biglake.views.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/biglake.admin`, `roles/biglake.editor`, `roles/iam.databasesAdmin` |

## Notes

- Roles and permissions of the `biglake` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/biglake (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
