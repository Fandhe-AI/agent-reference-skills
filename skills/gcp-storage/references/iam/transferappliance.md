---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/transferappliance
---

# Transfer Appliance IAM roles and permissions

## Signature / Usage

Predefined roles of `transferappliance` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `transferappliance.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/transferappliance.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Transfer Appliance Admin (`roles/transferappliance.admin`)

- Launch stage: Beta
- Full access to Transfer Appliance all resources.
- Permissions (24): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transferappliance.appliances.create`, `transferappliance.appliances.delete`, `transferappliance.appliances.get`, `transferappliance.appliances.list`, `transferappliance.appliances.update`, `transferappliance.credentials.get`, `transferappliance.locations.get`, `transferappliance.locations.list`, `transferappliance.operations.cancel`, `transferappliance.operations.delete`, `transferappliance.operations.get`, `transferappliance.operations.list`, `transferappliance.orders.create`, `transferappliance.orders.delete`, `transferappliance.orders.get`, `transferappliance.orders.list`, `transferappliance.orders.update`, `transferappliance.savedAddresses.create`, `transferappliance.savedAddresses.delete`, `transferappliance.savedAddresses.get`, `transferappliance.savedAddresses.list`, `transferappliance.savedAddresses.update`

#### Transfer Appliance Viewer (`roles/transferappliance.viewer`)

- Launch stage: Beta
- Read-only access to Transfer Appliance all resources.
- Permissions (12): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transferappliance.appliances.get`, `transferappliance.appliances.list`, `transferappliance.locations.get`, `transferappliance.locations.list`, `transferappliance.operations.get`, `transferappliance.operations.list`, `transferappliance.orders.get`, `transferappliance.orders.list`, `transferappliance.savedAddresses.get`, `transferappliance.savedAddresses.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/transferappliance.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `transferappliance.appliances.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.appliances.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.appliances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.supportUser` |
| `transferappliance.appliances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transferappliance.appliances.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.credentials.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/iam.supportUser` |
| `transferappliance.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.supportUser` |
| `transferappliance.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transferappliance.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.supportUser` |
| `transferappliance.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transferappliance.orders.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.orders.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.orders.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.supportUser` |
| `transferappliance.orders.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transferappliance.orders.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.savedAddresses.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.savedAddresses.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |
| `transferappliance.savedAddresses.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.supportUser` |
| `transferappliance.savedAddresses.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transferappliance.admin`, `roles/transferappliance.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transferappliance.savedAddresses.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transferappliance.admin` |

## Notes

- Roles and permissions of the `transferappliance` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/transferappliance (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
