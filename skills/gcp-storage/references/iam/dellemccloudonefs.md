---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dellemccloudonefs
---

# Dell EMC Cloud OneFS IAM roles and permissions

## Signature / Usage

Predefined roles of `dellemccloudonefs` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudonefs.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/dellemccloudonefs.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Dell EMC Cloud OneFS Admin (`roles/dellemccloudonefs.admin`)

- Launch stage: Beta
- This role is managed by Dell EMC, not Google.
- Permissions (14): `cloudonefs.isiloncloud.com/*`, `cloudonefs.isiloncloud.com/clusters.create`, `cloudonefs.isiloncloud.com/clusters.delete`, `cloudonefs.isiloncloud.com/clusters.get`, `cloudonefs.isiloncloud.com/clusters.list`, `cloudonefs.isiloncloud.com/clusters.update`, `cloudonefs.isiloncloud.com/clusters.updateAdvancedSettings`, `cloudonefs.isiloncloud.com/fileshares.create`, `cloudonefs.isiloncloud.com/fileshares.delete`, `cloudonefs.isiloncloud.com/fileshares.get`, `cloudonefs.isiloncloud.com/fileshares.list`, `cloudonefs.isiloncloud.com/fileshares.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dell EMC Cloud OneFS Viewer (`roles/dellemccloudonefs.viewer`)

- Launch stage: Beta
- This role is managed by Dell EMC, not Google.
- Permissions (6): `cloudonefs.isiloncloud.com/clusters.get`, `cloudonefs.isiloncloud.com/clusters.list`, `cloudonefs.isiloncloud.com/fileshares.get`, `cloudonefs.isiloncloud.com/fileshares.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dell EMC Cloud OneFS User (`roles/dellemccloudonefs.user`)

- Launch stage: Beta
- This role is managed by Dell EMC, not Google.
- Permissions (12): `cloudonefs.isiloncloud.com/clusters.create`, `cloudonefs.isiloncloud.com/clusters.delete`, `cloudonefs.isiloncloud.com/clusters.get`, `cloudonefs.isiloncloud.com/clusters.list`, `cloudonefs.isiloncloud.com/clusters.update`, `cloudonefs.isiloncloud.com/fileshares.create`, `cloudonefs.isiloncloud.com/fileshares.delete`, `cloudonefs.isiloncloud.com/fileshares.get`, `cloudonefs.isiloncloud.com/fileshares.list`, `cloudonefs.isiloncloud.com/fileshares.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dellemccloudonefs.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudonefs.isiloncloud.com/clusters.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |
| `cloudonefs.isiloncloud.com/clusters.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |
| `cloudonefs.isiloncloud.com/clusters.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.viewer`, `roles/dellemccloudonefs.user`, `roles/iam.supportUser` |
| `cloudonefs.isiloncloud.com/clusters.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dellemccloudonefs.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudonefs.isiloncloud.com/clusters.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |
| `cloudonefs.isiloncloud.com/clusters.updateAdvancedSettings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin` |
| `cloudonefs.isiloncloud.com/fileshares.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |
| `cloudonefs.isiloncloud.com/fileshares.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |
| `cloudonefs.isiloncloud.com/fileshares.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.viewer`, `roles/dellemccloudonefs.user`, `roles/iam.supportUser` |
| `cloudonefs.isiloncloud.com/fileshares.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dellemccloudonefs.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudonefs.isiloncloud.com/fileshares.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dellemccloudonefs.admin`, `roles/dellemccloudonefs.user` |

## Notes

- Roles and permissions of the `dellemccloudonefs` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dellemccloudonefs (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
