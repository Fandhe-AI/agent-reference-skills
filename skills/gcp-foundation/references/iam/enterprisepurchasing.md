---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/enterprisepurchasing
---

# Enterprise Purchasing API IAM roles and permissions

## Signature / Usage

Predefined roles of `enterprisepurchasing` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `enterprisepurchasing.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/enterprisepurchasing.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Enterprise Purchasing Admin (`roles/enterprisepurchasing.admin`)

- Launch stage: Beta
- Full access to Enterprise Purchasing resources.
- Permissions (16): `enterprisepurchasing.gcveCuds.create`, `enterprisepurchasing.gcveCuds.get`, `enterprisepurchasing.gcveCuds.list`, `enterprisepurchasing.gcveNodePricingInfo.list`, `enterprisepurchasing.licenseKeys.create`, `enterprisepurchasing.licenseKeys.delete`, `enterprisepurchasing.licenseKeys.get`, `enterprisepurchasing.licenseKeys.list`, `enterprisepurchasing.locations.get`, `enterprisepurchasing.locations.list`, `enterprisepurchasing.operations.cancel`, `enterprisepurchasing.operations.delete`, `enterprisepurchasing.operations.get`, `enterprisepurchasing.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Enterprise Purchasing Editor (`roles/enterprisepurchasing.editor`)

- Launch stage: Beta
- Edit access to Enterprise Purchasing resources.
- Permissions (11): `enterprisepurchasing.gcveCuds.get`, `enterprisepurchasing.gcveCuds.list`, `enterprisepurchasing.gcveNodePricingInfo.list`, `enterprisepurchasing.licenseKeys.get`, `enterprisepurchasing.licenseKeys.list`, `enterprisepurchasing.locations.get`, `enterprisepurchasing.locations.list`, `enterprisepurchasing.operations.get`, `enterprisepurchasing.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Enterprise Purchasing Viewer (`roles/enterprisepurchasing.viewer`)

- Launch stage: Beta
- Readonly access to Enterprise Purchasing resources.
- Permissions (11): `enterprisepurchasing.gcveCuds.get`, `enterprisepurchasing.gcveCuds.list`, `enterprisepurchasing.gcveNodePricingInfo.list`, `enterprisepurchasing.licenseKeys.get`, `enterprisepurchasing.licenseKeys.list`, `enterprisepurchasing.locations.get`, `enterprisepurchasing.locations.list`, `enterprisepurchasing.operations.get`, `enterprisepurchasing.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/enterprisepurchasing.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `enterprisepurchasing.gcveCuds.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/enterprisepurchasing.admin` |
| `enterprisepurchasing.gcveCuds.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.supportUser` |
| `enterprisepurchasing.gcveCuds.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `enterprisepurchasing.gcveNodePricingInfo.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `enterprisepurchasing.licenseKeys.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/enterprisepurchasing.admin` |
| `enterprisepurchasing.licenseKeys.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/enterprisepurchasing.admin` |
| `enterprisepurchasing.licenseKeys.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.supportUser` |
| `enterprisepurchasing.licenseKeys.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `enterprisepurchasing.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.supportUser` |
| `enterprisepurchasing.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `enterprisepurchasing.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/enterprisepurchasing.admin` |
| `enterprisepurchasing.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/enterprisepurchasing.admin` |
| `enterprisepurchasing.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.supportUser` |
| `enterprisepurchasing.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/enterprisepurchasing.admin`, `roles/enterprisepurchasing.editor`, `roles/enterprisepurchasing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `enterprisepurchasing` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/enterprisepurchasing (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
