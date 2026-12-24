---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/axt
---

# Access Transparency IAM roles and permissions

## Signature / Usage

Predefined roles of `axt` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `axt.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.organizations.get` in `roles/axt.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Access Transparency Admin (`roles/axt.admin`)

- Enable Access Transparency for Organization Lowest-level resources where you can grant this role: - Project
- Permissions (5): `axt.labels.get`, `axt.labels.set`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/axt.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the organization (Access Transparency is enabled and checked for the organization, and `access-approval-transparency-kaj/enable-access-transparency.md` requires `roles/axt.admin` to be listed for your principal under the organization; the role page also allows narrower grants down to a project) with `gcloud organizations add-iam-policy-binding`. To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `axt.labels.get` | `roles/axt.admin` (+2 service agent roles) |
| `axt.labels.set` | `roles/assuredworkloads.admin`, `roles/assuredworkloads.editor`, `roles/axt.admin` |

## Notes

- Roles and permissions of the `axt` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/axt (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
