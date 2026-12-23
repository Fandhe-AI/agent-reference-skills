---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/storagebatchoperations
---

# Storage Batch Operations IAM roles and permissions

## Signature / Usage

Predefined roles of `storagebatchoperations` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `storagebatchoperations.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/storagebatchoperations.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Storage Batch Operations Admin (`roles/storagebatchoperations.admin`)

- Full access to Storage Batch Operations resources.
- Permissions (15): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storagebatchoperations.bucketOperations.get`, `storagebatchoperations.bucketOperations.list`, `storagebatchoperations.jobs.cancel`, `storagebatchoperations.jobs.create`, `storagebatchoperations.jobs.delete`, `storagebatchoperations.jobs.get`, `storagebatchoperations.jobs.list`, `storagebatchoperations.locations.get`, `storagebatchoperations.locations.list`, `storagebatchoperations.operations.cancel`, `storagebatchoperations.operations.delete`, `storagebatchoperations.operations.get`, `storagebatchoperations.operations.list`

#### Storage Batch Operations Viewer (`roles/storagebatchoperations.viewer`)

- Read-only access to Storage Batch Operations resources.
- Permissions (10): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storagebatchoperations.bucketOperations.get`, `storagebatchoperations.bucketOperations.list`, `storagebatchoperations.jobs.get`, `storagebatchoperations.jobs.list`, `storagebatchoperations.locations.get`, `storagebatchoperations.locations.list`, `storagebatchoperations.operations.get`, `storagebatchoperations.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/storagebatchoperations.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `storagebatchoperations.bucketOperations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.bucketOperations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.jobs.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin` (+9 service agent roles) |
| `storagebatchoperations.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin` (+9 service agent roles) |
| `storagebatchoperations.jobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin` (+9 service agent roles) |
| `storagebatchoperations.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin` (+9 service agent roles) |
| `storagebatchoperations.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin` (+9 service agent roles) |
| `storagebatchoperations.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.supportUser` (+9 service agent roles) |
| `storagebatchoperations.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/storage.admin`, `roles/storagebatchoperations.admin`, `roles/storagebatchoperations.viewer`, `roles/firebase.developAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+9 service agent roles) |

## Notes

- Roles and permissions of the `storagebatchoperations` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/storagebatchoperations (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
