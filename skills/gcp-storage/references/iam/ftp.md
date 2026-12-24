---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/ftp
---

# Cloud FTP IAM roles and permissions

## Signature / Usage

Predefined roles of `ftp` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `ftp.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/ftp.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud FTP Admin (`roles/ftp.admin`)

- Full access to Cloud FTP resources.
- Permissions (20): `ftp.locations.get`, `ftp.locations.list`, `ftp.operations.cancel`, `ftp.operations.delete`, `ftp.operations.get`, `ftp.operations.list`, `ftp.servers.create`, `ftp.servers.delete`, `ftp.servers.get`, `ftp.servers.list`, `ftp.servers.start`, `ftp.servers.stop`, `ftp.servers.update`, `ftp.users.create`, `ftp.users.delete`, `ftp.users.get`, `ftp.users.list`, `ftp.users.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud FTP Viewer (`roles/ftp.viewer`)

- Readonly access to Cloud FTP resources.
- Permissions (10): `ftp.locations.get`, `ftp.locations.list`, `ftp.operations.get`, `ftp.operations.list`, `ftp.servers.get`, `ftp.servers.list`, `ftp.users.get`, `ftp.users.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/ftp.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `ftp.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.supportUser` |
| `ftp.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `ftp.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.supportUser` |
| `ftp.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `ftp.servers.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.servers.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.servers.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.supportUser` |
| `ftp.servers.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `ftp.servers.start` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.servers.stop` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.servers.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.users.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.users.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |
| `ftp.users.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.supportUser` |
| `ftp.users.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ftp.admin`, `roles/ftp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `ftp.users.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ftp.admin` |

## Notes

- Roles and permissions of the `ftp` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/ftp (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
