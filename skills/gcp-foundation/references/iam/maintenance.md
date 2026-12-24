---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/maintenance
---

# Maintenance API IAM roles and permissions

## Signature / Usage

Predefined roles of `maintenance` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `maintenance.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/maintenance.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Maintenance API Admin (`roles/maintenance.admin`)

- Full access to Maintenance API resources.
- Permissions (7): `maintenance.locations.get`, `maintenance.locations.list`, `maintenance.resourceMaintenances.aggregate`, `maintenance.resourceMaintenances.get`, `maintenance.resourceMaintenances.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Maintenance API Viewer (`roles/maintenance.viewer`)

- Readonly access to Maintenance API resources.
- Permissions (6): `maintenance.locations.get`, `maintenance.locations.list`, `maintenance.resourceMaintenances.get`, `maintenance.resourceMaintenances.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/maintenance.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `maintenance.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/maintenance.admin`, `roles/maintenance.viewer`, `roles/cloudhub.operator`, `roles/iam.supportUser` |
| `maintenance.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/maintenance.admin`, `roles/maintenance.viewer`, `roles/cloudhub.operator`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `maintenance.resourceMaintenances.aggregate` | `roles/admin`, `roles/owner`, `roles/maintenance.admin` |
| `maintenance.resourceMaintenances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/maintenance.admin`, `roles/maintenance.viewer`, `roles/cloudhub.operator`, `roles/iam.supportUser` |
| `maintenance.resourceMaintenances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/maintenance.admin`, `roles/maintenance.viewer`, `roles/cloudhub.operator`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `maintenance` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/maintenance (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
