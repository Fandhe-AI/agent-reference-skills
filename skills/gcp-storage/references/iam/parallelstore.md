---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/parallelstore
---

# Parallelstore IAM roles and permissions

## Signature / Usage

Predefined roles of `parallelstore` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `parallelstore.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/parallelstore.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Parallelstore Admin (`roles/parallelstore.admin`)

- Full access to Parallelstore resources.
- Permissions (15): `parallelstore.instances.create`, `parallelstore.instances.delete`, `parallelstore.instances.exportData`, `parallelstore.instances.get`, `parallelstore.instances.importData`, `parallelstore.instances.list`, `parallelstore.instances.update`, `parallelstore.locations.get`, `parallelstore.locations.list`, `parallelstore.operations.cancel`, `parallelstore.operations.delete`, `parallelstore.operations.get`, `parallelstore.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Parallelstore Viewer (`roles/parallelstore.viewer`)

- Readonly access to Parallelstore resources.
- Permissions (8): `parallelstore.instances.get`, `parallelstore.instances.list`, `parallelstore.locations.get`, `parallelstore.locations.list`, `parallelstore.operations.get`, `parallelstore.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Parallelstore Service Agent (`roles/parallelstore.serviceAgent`)

- Gives the Parallelstore service agent ability to access customer resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (2): `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/parallelstore.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `parallelstore.instances.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.instances.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.instances.exportData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` |
| `parallelstore.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `parallelstore.instances.importData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.instances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `parallelstore.instances.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `parallelstore.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `parallelstore.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/parallelstore.admin` (+1 service agent role) |
| `parallelstore.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `parallelstore.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/parallelstore.admin`, `roles/parallelstore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |

## Notes

- Roles and permissions of the `parallelstore` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/parallelstore (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
