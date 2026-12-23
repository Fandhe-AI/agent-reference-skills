---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/serviceextensions
---

# Service Extensions IAM roles and permissions

## Signature / Usage

Predefined roles of `serviceextensions` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `serviceextensions.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/serviceextensions.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Service Extensions Admin (`roles/serviceextensions.admin`)

- Launch stage: Beta
- Grants full access to Service Extensions resources.
- Permissions (5): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceextensions.callouts.invoke`, `serviceextensions.locations.get`, `serviceextensions.locations.list`

#### Service Extensions Editor (`roles/serviceextensions.editor`)

- Launch stage: Beta
- Grants access to edit Service Extensions resources.
- Permissions (5): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceextensions.callouts.invoke`, `serviceextensions.locations.get`, `serviceextensions.locations.list`

#### Service Extensions Viewer (`roles/serviceextensions.viewer`)

- Launch stage: Beta
- Grants read access to Service Extensions resources.
- Permissions (4): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceextensions.locations.get`, `serviceextensions.locations.list`

#### Network Actions Service Agent (`roles/networkactions.serviceAgent`)

- Gives Network Actions service account access to read required resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (2): `artifactregistry.files.download`, `artifactregistry.repositories.downloadArtifacts`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/serviceextensions.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `serviceextensions.callouts.invoke` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/serviceextensions.admin`, `roles/serviceextensions.editor` (+2 service agent roles) |
| `serviceextensions.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/serviceextensions.admin`, `roles/serviceextensions.editor`, `roles/serviceextensions.viewer`, `roles/iam.supportUser` |
| `serviceextensions.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/serviceextensions.admin`, `roles/serviceextensions.editor`, `roles/serviceextensions.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `serviceextensions` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/serviceextensions (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
