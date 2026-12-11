---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/licensemanager
---

# Cloud License Manager IAM roles and permissions

## Signature / Usage

Predefined roles of `licensemanager` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `licensemanager.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/licensemanager.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud License Manager Admin (`roles/licensemanager.admin`)

- Full access to Cloud License Manager resources.
- Permissions (19): `licensemanager.configurations.aggregateUsage`, `licensemanager.configurations.create`, `licensemanager.configurations.delete`, `licensemanager.configurations.get`, `licensemanager.configurations.list`, `licensemanager.configurations.queryLicenseUsage`, `licensemanager.configurations.update`, `licensemanager.instances.get`, `licensemanager.instances.list`, `licensemanager.locations.get`, `licensemanager.locations.list`, `licensemanager.operations.cancel`, `licensemanager.operations.delete`, `licensemanager.operations.get`, `licensemanager.operations.list`, `licensemanager.products.get`, `licensemanager.products.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud License Manager Viewer (`roles/licensemanager.viewer`)

- Readonly access to Cloud License Manager resources.
- Permissions (12): `licensemanager.configurations.get`, `licensemanager.configurations.list`, `licensemanager.instances.get`, `licensemanager.instances.list`, `licensemanager.locations.get`, `licensemanager.locations.list`, `licensemanager.operations.get`, `licensemanager.operations.list`, `licensemanager.products.get`, `licensemanager.products.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/licensemanager.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `licensemanager.configurations.aggregateUsage` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/iam.supportUser` |
| `licensemanager.configurations.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/licensemanager.admin` |
| `licensemanager.configurations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/licensemanager.admin` |
| `licensemanager.configurations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.supportUser` |
| `licensemanager.configurations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `licensemanager.configurations.queryLicenseUsage` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/iam.supportUser` |
| `licensemanager.configurations.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/licensemanager.admin` |
| `licensemanager.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.supportUser` |
| `licensemanager.instances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `licensemanager.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.supportUser` |
| `licensemanager.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `licensemanager.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/licensemanager.admin` |
| `licensemanager.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/licensemanager.admin` |
| `licensemanager.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.supportUser` |
| `licensemanager.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `licensemanager.products.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.supportUser` |
| `licensemanager.products.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/licensemanager.admin`, `roles/licensemanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `licensemanager` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/licensemanager (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
