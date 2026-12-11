---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/riscconfigurationservice
---

# RISC Configuration Service IAM roles and permissions

## Signature / Usage

Predefined roles of `riscconfigurationservice` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `riscconfigurationservice.*` namespace). Roles can also include permissions of other services (for example `clientauthconfig.clients.list` in `roles/riscconfigs.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### RISC Configuration Admin (`roles/riscconfigs.admin`)

- Launch stage: Beta
- Read/write access to RISC config resources.
- Permissions (4): `clientauthconfig.clients.list`, `riscconfigurationservice.riscconfigs.createOrUpdate`, `riscconfigurationservice.riscconfigs.delete`, `riscconfigurationservice.riscconfigs.get`

#### RISC Configuration Viewer (`roles/riscconfigs.viewer`)

- Launch stage: Beta
- Read-only access to RISC config resources.
- Permissions (2): `clientauthconfig.clients.list`, `riscconfigurationservice.riscconfigs.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/riscconfigs.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `riscconfigurationservice.riscconfigs.createOrUpdate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/riscconfigs.admin` |
| `riscconfigurationservice.riscconfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/riscconfigs.admin` |
| `riscconfigurationservice.riscconfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/riscconfigs.admin`, `roles/riscconfigs.viewer`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `riscconfigurationservice` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/riscconfigurationservice (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
