---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/lustre
---

# Google Cloud Managed Lustre IAM roles and permissions

## Signature / Usage

Predefined roles of `lustre` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `lustre.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/lustre.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Google Cloud Managed Lustre Admin (`roles/lustre.admin`)

- Full access to Google Cloud Managed Lustre resources.
- Permissions (16): `lustre.instances.create`, `lustre.instances.delete`, `lustre.instances.exportData`, `lustre.instances.get`, `lustre.instances.importData`, `lustre.instances.list`, `lustre.instances.rescheduleMaintenance`, `lustre.instances.update`, `lustre.locations.get`, `lustre.locations.list`, `lustre.operations.cancel`, `lustre.operations.delete`, `lustre.operations.get`, `lustre.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Google Cloud Managed Lustre Viewer (`roles/lustre.viewer`)

- Readonly access to Google Cloud Managed Lustre resources.
- Permissions (8): `lustre.instances.get`, `lustre.instances.list`, `lustre.locations.get`, `lustre.locations.list`, `lustre.operations.get`, `lustre.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/lustre.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `lustre.instances.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+2 service agent roles) |
| `lustre.instances.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+2 service agent roles) |
| `lustre.instances.exportData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` |
| `lustre.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `lustre.instances.importData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+1 service agent role) |
| `lustre.instances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+2 service agent roles) |
| `lustre.instances.rescheduleMaintenance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` |
| `lustre.instances.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+2 service agent roles) |
| `lustre.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `lustre.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+2 service agent roles) |
| `lustre.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+1 service agent role) |
| `lustre.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/lustre.admin` (+1 service agent role) |
| `lustre.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `lustre.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/lustre.admin`, `roles/lustre.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |

## Notes

- Roles and permissions of the `lustre` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/lustre (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
