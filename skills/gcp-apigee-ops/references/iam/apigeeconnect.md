---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigeeconnect
---

# Apigee Connect IAM roles and permissions

## Signature / Usage

Predefined roles of `apigeeconnect` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `apigeeconnect.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/apigeeconnect.viewer`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Apigee Connect Admin (`roles/apigeeconnect.Admin`)

- Admin of Apigee Connect
- Permissions (2): `apigeeconnect.connections.list`, `apigeeconnect.endpoints.connect`

#### Apigeeconnect Viewer (`roles/apigeeconnect.viewer`)

- Viewer role for apigeeconnect
- Permissions (3): `apigeeconnect.connections.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Apigee Connect Agent (`roles/apigeeconnect.Agent`)

- Ability to set up Apigee Connect agent between external clusters and Google.
- Permissions (1): `apigeeconnect.endpoints.connect`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/apigeeconnect.Admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `apigeeconnect.connections.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeconnect.Admin`, `roles/apigeeconnect.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeconnect.endpoints.connect` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeconnect.Admin`, `roles/apigeeconnect.Agent` |

## Notes

- Roles and permissions of the `apigeeconnect` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigeeconnect (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
