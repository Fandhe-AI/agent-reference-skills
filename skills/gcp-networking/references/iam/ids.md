---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/ids
---

# Cloud Intrusion Detection System IAM roles and permissions

## Signature / Usage

Predefined roles of `ids` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `ids.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/ids.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud IDS Admin (`roles/ids.admin`)

- Launch stage: Beta
- Full access to Cloud IDS all resources.
- Permissions (15): `ids.endpoints.create`, `ids.endpoints.delete`, `ids.endpoints.get`, `ids.endpoints.getIamPolicy`, `ids.endpoints.list`, `ids.endpoints.setIamPolicy`, `ids.endpoints.update`, `ids.locations.get`, `ids.locations.list`, `ids.operations.cancel`, `ids.operations.delete`, `ids.operations.get`, `ids.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud IDS Editor (`roles/ids.editor`)

- Launch stage: Beta
- Editor role for Cloud IDS
- Permissions (14): `ids.endpoints.create`, `ids.endpoints.delete`, `ids.endpoints.get`, `ids.endpoints.getIamPolicy`, `ids.endpoints.list`, `ids.endpoints.update`, `ids.locations.get`, `ids.locations.list`, `ids.operations.cancel`, `ids.operations.delete`, `ids.operations.get`, `ids.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud IDS Viewer (`roles/ids.viewer`)

- Launch stage: Beta
- Read-only access to Cloud IDS all resources.
- Permissions (9): `ids.endpoints.get`, `ids.endpoints.getIamPolicy`, `ids.endpoints.list`, `ids.locations.get`, `ids.locations.list`, `ids.operations.get`, `ids.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/ids.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `ids.endpoints.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ids.admin`, `roles/ids.editor` |
| `ids.endpoints.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ids.admin`, `roles/ids.editor` |
| `ids.endpoints.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.supportUser` |
| `ids.endpoints.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `ids.endpoints.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `ids.endpoints.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/ids.admin` |
| `ids.endpoints.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ids.admin`, `roles/ids.editor` |
| `ids.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.supportUser` |
| `ids.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `ids.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ids.admin`, `roles/ids.editor` |
| `ids.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ids.admin`, `roles/ids.editor` |
| `ids.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.supportUser` |
| `ids.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ids.admin`, `roles/ids.editor`, `roles/ids.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `ids` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/ids (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
