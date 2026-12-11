---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/advisorynotifications
---

# Advisory Notifications IAM roles and permissions

## Signature / Usage

Predefined roles of `advisorynotifications` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `advisorynotifications.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.organizations.get` in `roles/advisorynotifications.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Advisory Notifications Admin (`roles/advisorynotifications.admin`)

- Grants write access to settings in Advisory Notifications
- Permissions (6): `advisorynotifications.notifications.get`, `advisorynotifications.notifications.list`, `advisorynotifications.settings.get`, `advisorynotifications.settings.update`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`

#### Advisory Notifications Viewer (`roles/advisorynotifications.viewer`)

- Grants view access in Advisory Notifications
- Permissions (5): `advisorynotifications.notifications.get`, `advisorynotifications.notifications.list`, `advisorynotifications.settings.get`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/advisorynotifications.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `advisorynotifications.notifications.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/advisorynotifications.admin`, `roles/advisorynotifications.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `advisorynotifications.notifications.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/advisorynotifications.admin`, `roles/advisorynotifications.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `advisorynotifications.settings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/advisorynotifications.admin`, `roles/advisorynotifications.viewer`, `roles/iam.supportUser` |
| `advisorynotifications.settings.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/advisorynotifications.admin` |

## Notes

- Roles and permissions of the `advisorynotifications` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/advisorynotifications (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
