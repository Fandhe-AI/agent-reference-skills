---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/workspacekeyaccess
---

# Workspace Key Access IAM roles and permissions

## Signature / Usage

Predefined roles of `workspacekeyaccess` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `workspacekeyaccess.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/workspacekeyaccess.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Workspace Key Access API Admin (`roles/workspacekeyaccess.admin`)

- Launch stage: Beta
- Admin role for Workspace Key Access.
- Permissions (17): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `workspacekeyaccess.configs.create`, `workspacekeyaccess.configs.delete`, `workspacekeyaccess.configs.get`, `workspacekeyaccess.configs.list`, `workspacekeyaccess.configs.update`, `workspacekeyaccess.endpoints.create`, `workspacekeyaccess.endpoints.get`, `workspacekeyaccess.endpoints.list`, `workspacekeyaccess.endpoints.update`, `workspacekeyaccess.locations.get`, `workspacekeyaccess.locations.list`, `workspacekeyaccess.operations.cancel`, `workspacekeyaccess.operations.delete`, `workspacekeyaccess.operations.get`, `workspacekeyaccess.operations.list`

#### Workspace Key Access API Editor (`roles/workspacekeyaccess.editor`)

- Launch stage: Beta
- Editor role for Workspace Key Access.
- Permissions (17): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `workspacekeyaccess.configs.create`, `workspacekeyaccess.configs.delete`, `workspacekeyaccess.configs.get`, `workspacekeyaccess.configs.list`, `workspacekeyaccess.configs.update`, `workspacekeyaccess.endpoints.create`, `workspacekeyaccess.endpoints.get`, `workspacekeyaccess.endpoints.list`, `workspacekeyaccess.endpoints.update`, `workspacekeyaccess.locations.get`, `workspacekeyaccess.locations.list`, `workspacekeyaccess.operations.cancel`, `workspacekeyaccess.operations.delete`, `workspacekeyaccess.operations.get`, `workspacekeyaccess.operations.list`

#### Workspace Key Access API Viewer (`roles/workspacekeyaccess.viewer`)

- Launch stage: Beta
- Viewer role for Workspace Key Access.
- Permissions (10): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `workspacekeyaccess.configs.get`, `workspacekeyaccess.configs.list`, `workspacekeyaccess.endpoints.get`, `workspacekeyaccess.endpoints.list`, `workspacekeyaccess.locations.get`, `workspacekeyaccess.locations.list`, `workspacekeyaccess.operations.get`, `workspacekeyaccess.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/workspacekeyaccess.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `workspacekeyaccess.configs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.configs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.configs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.supportUser` |
| `workspacekeyaccess.configs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `workspacekeyaccess.configs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.endpoints.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.endpoints.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.supportUser` |
| `workspacekeyaccess.endpoints.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `workspacekeyaccess.endpoints.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.supportUser` |
| `workspacekeyaccess.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `workspacekeyaccess.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor` |
| `workspacekeyaccess.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.supportUser` |
| `workspacekeyaccess.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workspacekeyaccess.admin`, `roles/workspacekeyaccess.editor`, `roles/workspacekeyaccess.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `workspacekeyaccess` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `workspacekeyaccess` belongs to the scope of the `gcp-security-compliance` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/workspacekeyaccess (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
