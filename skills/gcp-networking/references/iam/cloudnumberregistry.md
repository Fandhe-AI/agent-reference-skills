---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudnumberregistry
---

# Cloud Number Registry IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudnumberregistry` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudnumberregistry.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/cloudnumberregistry.ipamAdmin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Number Registry IPAM Admin (`roles/cloudnumberregistry.ipamAdmin`)

- Launch stage: Beta
- Full access to Cloud Number Registry resources.
- Permissions (30): `cloudnumberregistry.customRanges.create`, `cloudnumberregistry.customRanges.delete`, `cloudnumberregistry.customRanges.get`, `cloudnumberregistry.customRanges.list`, `cloudnumberregistry.customRanges.update`, `cloudnumberregistry.discoveredRanges.get`, `cloudnumberregistry.discoveredRanges.list`, `cloudnumberregistry.ipamAdminScopes.create`, `cloudnumberregistry.ipamAdminScopes.delete`, `cloudnumberregistry.ipamAdminScopes.get`, `cloudnumberregistry.ipamAdminScopes.list`, `cloudnumberregistry.ipamAdminScopes.update`, `cloudnumberregistry.locations.get`, `cloudnumberregistry.locations.list`, `cloudnumberregistry.operations.cancel`, `cloudnumberregistry.operations.delete`, `cloudnumberregistry.operations.get`, `cloudnumberregistry.operations.list`, `cloudnumberregistry.realms.create`, `cloudnumberregistry.realms.delete`, `cloudnumberregistry.realms.get`, `cloudnumberregistry.realms.list`, `cloudnumberregistry.realms.update`, `cloudnumberregistry.registryBooks.create`, `cloudnumberregistry.registryBooks.delete`, `cloudnumberregistry.registryBooks.get`, `cloudnumberregistry.registryBooks.list`, `cloudnumberregistry.registryBooks.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Number Registry IPAM Viewer (`roles/cloudnumberregistry.ipamViewer`)

- Launch stage: Beta
- Readonly access to Cloud Number Registry resources.
- Permissions (16): `cloudnumberregistry.customRanges.get`, `cloudnumberregistry.customRanges.list`, `cloudnumberregistry.discoveredRanges.get`, `cloudnumberregistry.discoveredRanges.list`, `cloudnumberregistry.ipamAdminScopes.get`, `cloudnumberregistry.ipamAdminScopes.list`, `cloudnumberregistry.locations.get`, `cloudnumberregistry.locations.list`, `cloudnumberregistry.operations.get`, `cloudnumberregistry.operations.list`, `cloudnumberregistry.realms.get`, `cloudnumberregistry.realms.list`, `cloudnumberregistry.registryBooks.get`, `cloudnumberregistry.registryBooks.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudnumberregistry.ipamAdmin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudnumberregistry.customRanges.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.customRanges.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.customRanges.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.customRanges.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.customRanges.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.discoveredRanges.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.discoveredRanges.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.ipamAdminScopes.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.ipamAdminScopes.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.ipamAdminScopes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.ipamAdminScopes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.ipamAdminScopes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.realms.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.realms.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.realms.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.realms.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.realms.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.registryBooks.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.registryBooks.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |
| `cloudnumberregistry.registryBooks.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.supportUser` |
| `cloudnumberregistry.registryBooks.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudnumberregistry.ipamAdmin`, `roles/cloudnumberregistry.ipamViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudnumberregistry.registryBooks.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudnumberregistry.ipamAdmin` |

## Notes

- Roles and permissions of the `cloudnumberregistry` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudnumberregistry (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
