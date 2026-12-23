---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudapiregistry
---

# Cloud API Registry IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudapiregistry` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudapiregistry.*` namespace). Roles can also include permissions of other services (for example `serviceusage.effectivemcppolicy.get` in `roles/cloudapiregistry.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud API Registry Admin (`roles/cloudapiregistry.admin`)

- Launch stage: Beta
- Read/write access to Cloud API Registry resources.
- Permissions (7): `cloudapiregistry.locations.get`, `cloudapiregistry.locations.list`, `cloudapiregistry.mcpServers.get`, `cloudapiregistry.mcpServers.list`, `cloudapiregistry.mcpTools.get`, `cloudapiregistry.mcpTools.list`, `serviceusage.effectivemcppolicy.get`

#### Cloud API Registry Viewer (`roles/cloudapiregistry.viewer`)

- Launch stage: Beta
- Read-only access to Cloud API Registry resources.
- Permissions (7): `cloudapiregistry.locations.get`, `cloudapiregistry.locations.list`, `cloudapiregistry.mcpServers.get`, `cloudapiregistry.mcpServers.list`, `cloudapiregistry.mcpTools.get`, `cloudapiregistry.mcpTools.list`, `serviceusage.effectivemcppolicy.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudapiregistry.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudapiregistry.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `cloudapiregistry.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `cloudapiregistry.mcpServers.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `cloudapiregistry.mcpServers.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `cloudapiregistry.mcpTools.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `cloudapiregistry.mcpTools.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudapiregistry.admin`, `roles/cloudapiregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |

## Notes

- Roles and permissions of the `cloudapiregistry` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudapiregistry (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
