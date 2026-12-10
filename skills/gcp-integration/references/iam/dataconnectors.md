---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataconnectors
---

# Data Connectors IAM roles and permissions

## Signature / Usage

Predefined roles of `dataconnectors` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `dataconnectors.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/dataconnectors.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Data Connectors Admin (`roles/dataconnectors.admin`)

- Launch stage: Beta
- Admin role for Data Connectors
- Permissions (16): `dataconnectors.connectors.create`, `dataconnectors.connectors.delete`, `dataconnectors.connectors.get`, `dataconnectors.connectors.getIamPolicy`, `dataconnectors.connectors.list`, `dataconnectors.connectors.setIamPolicy`, `dataconnectors.connectors.update`, `dataconnectors.connectors.use`, `dataconnectors.locations.get`, `dataconnectors.locations.list`, `dataconnectors.operations.cancel`, `dataconnectors.operations.delete`, `dataconnectors.operations.get`, `dataconnectors.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Connectors Editor (`roles/dataconnectors.editor`)

- Launch stage: Beta
- Editor role for Data Connectors
- Permissions (15): `dataconnectors.connectors.create`, `dataconnectors.connectors.delete`, `dataconnectors.connectors.get`, `dataconnectors.connectors.getIamPolicy`, `dataconnectors.connectors.list`, `dataconnectors.connectors.update`, `dataconnectors.connectors.use`, `dataconnectors.locations.get`, `dataconnectors.locations.list`, `dataconnectors.operations.cancel`, `dataconnectors.operations.delete`, `dataconnectors.operations.get`, `dataconnectors.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Connectors Viewer (`roles/dataconnectors.viewer`)

- Launch stage: Beta
- Viewer role for Data Connectors
- Permissions (9): `dataconnectors.connectors.get`, `dataconnectors.connectors.getIamPolicy`, `dataconnectors.connectors.list`, `dataconnectors.locations.get`, `dataconnectors.locations.list`, `dataconnectors.operations.get`, `dataconnectors.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Connector Admin (`roles/dataconnectors.connectorAdmin`)

- Launch stage: Beta
- Full access to Data Connectors.
- Permissions (16): `dataconnectors.connectors.create`, `dataconnectors.connectors.delete`, `dataconnectors.connectors.get`, `dataconnectors.connectors.getIamPolicy`, `dataconnectors.connectors.list`, `dataconnectors.connectors.setIamPolicy`, `dataconnectors.connectors.update`, `dataconnectors.connectors.use`, `dataconnectors.locations.get`, `dataconnectors.locations.list`, `dataconnectors.operations.cancel`, `dataconnectors.operations.delete`, `dataconnectors.operations.get`, `dataconnectors.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Connector User (`roles/dataconnectors.connectorUser`)

- Launch stage: Beta
- Access to use Data Connectors.
- Permissions (4): `dataconnectors.connectors.get`, `dataconnectors.connectors.getIamPolicy`, `dataconnectors.connectors.list`, `dataconnectors.connectors.use`

#### Data Connectors Service Agent (`roles/dataconnectors.serviceAgent`)

- Gives Data Connectors service agent permission to access the virtual private cloud
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (3): `compute.globalOperations.get`, `compute.networks.access`, `vpcaccess.connectors.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dataconnectors.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `dataconnectors.connectors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.connectors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.connectors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/dataconnectors.connectorAdmin`, `roles/dataconnectors.connectorUser`, `roles/iam.supportUser` |
| `dataconnectors.connectors.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataconnectors.connectorAdmin`, `roles/dataconnectors.connectorUser`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataconnectors.connectors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataconnectors.connectorAdmin`, `roles/dataconnectors.connectorUser`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataconnectors.connectors.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/dataconnectors.admin`, `roles/iam.securityAdmin`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.connectors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.connectors.use` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin`, `roles/dataconnectors.connectorUser` |
| `dataconnectors.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/dataconnectors.connectorAdmin`, `roles/iam.supportUser` |
| `dataconnectors.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataconnectors.connectorAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataconnectors.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.connectorAdmin` |
| `dataconnectors.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/dataconnectors.connectorAdmin`, `roles/iam.supportUser` |
| `dataconnectors.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataconnectors.admin`, `roles/dataconnectors.editor`, `roles/dataconnectors.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataconnectors.connectorAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `dataconnectors` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataconnectors (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
