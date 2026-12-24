---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/secretmanager
---

# Secret Manager IAM roles and permissions

## Signature / Usage

Predefined roles of `secretmanager` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `secretmanager.*` namespace). Roles can also include permissions of other services (for example `cloudkms.keyHandles.create` in `roles/secretmanager.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Secret Manager Admin (`roles/secretmanager.admin`)

- Full access to administer Secret Manager resources. Lowest-level resources where you can grant this role: - Secret
- Permissions (40): `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.backups.create`, `secretmanager.backups.delete`, `secretmanager.backups.get`, `secretmanager.backups.list`, `secretmanager.backups.restore`, `secretmanager.backups.update`, `secretmanager.locations.get`, `secretmanager.locations.list`, `secretmanager.operations.cancel`, `secretmanager.operations.get`, `secretmanager.operations.list`, `secretmanager.secrets.backup`, `secretmanager.secrets.create`, `secretmanager.secrets.createTagBinding`, `secretmanager.secrets.delete`, `secretmanager.secrets.deleteTagBinding`, `secretmanager.secrets.enableManagedRotation`, `secretmanager.secrets.get`, `secretmanager.secrets.getIamPolicy`, `secretmanager.secrets.list`, `secretmanager.secrets.listEffectiveTags`, `secretmanager.secrets.listTagBindings`, `secretmanager.secrets.restore`, `secretmanager.secrets.rotate`, `secretmanager.secrets.setIamPolicy`, `secretmanager.secrets.update`, `secretmanager.versions.access`, `secretmanager.versions.add`, `secretmanager.versions.destroy`, `secretmanager.versions.disable`, `secretmanager.versions.enable`, `secretmanager.versions.get`, `secretmanager.versions.list`

#### Secret Manager Editor (`roles/secretmanager.editor`)

- Editor role for Secret Manager
- Permissions (28): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.backups.create`, `secretmanager.backups.delete`, `secretmanager.backups.get`, `secretmanager.backups.list`, `secretmanager.backups.update`, `secretmanager.locations.get`, `secretmanager.locations.list`, `secretmanager.operations.cancel`, `secretmanager.operations.get`, `secretmanager.operations.list`, `secretmanager.secrets.create`, `secretmanager.secrets.delete`, `secretmanager.secrets.enableManagedRotation`, `secretmanager.secrets.get`, `secretmanager.secrets.getIamPolicy`, `secretmanager.secrets.list`, `secretmanager.secrets.listEffectiveTags`, `secretmanager.secrets.listTagBindings`, `secretmanager.secrets.rotate`, `secretmanager.secrets.update`, `secretmanager.versions.add`, `secretmanager.versions.destroy`, `secretmanager.versions.disable`, `secretmanager.versions.enable`, `secretmanager.versions.get`, `secretmanager.versions.list`

#### Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`)

- Allows accessing the payload of secrets. Lowest-level resources where you can grant this role: - Secret
- Permissions (3): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.versions.access`

#### Secret Manager Viewer (`roles/secretmanager.viewer`)

- Allows viewing metadata of all Secret Manager resources Lowest-level resources where you can grant this role: - Secret
- Permissions (15): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.backups.get`, `secretmanager.backups.list`, `secretmanager.locations.get`, `secretmanager.locations.list`, `secretmanager.operations.get`, `secretmanager.operations.list`, `secretmanager.secrets.get`, `secretmanager.secrets.getIamPolicy`, `secretmanager.secrets.list`, `secretmanager.secrets.listEffectiveTags`, `secretmanager.secrets.listTagBindings`, `secretmanager.versions.get`, `secretmanager.versions.list`

#### Secret Manager Secret Version Adder (`roles/secretmanager.secretVersionAdder`)

- Allows adding versions to existing secrets. Lowest-level resources where you can grant this role: - Secret
- Permissions (4): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.secrets.rotate`, `secretmanager.versions.add`

#### Secret Manager Secret Version Manager (`roles/secretmanager.secretVersionManager`)

- Allows creating and managing versions of existing secrets. Lowest-level resources where you can grant this role: - Secret
- Permissions (9): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `secretmanager.secrets.rotate`, `secretmanager.versions.add`, `secretmanager.versions.destroy`, `secretmanager.versions.disable`, `secretmanager.versions.enable`, `secretmanager.versions.get`, `secretmanager.versions.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/secretmanager.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (each role entry above lists its lowest-level resources where the official page gives them). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `secretmanager.backups.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.backups.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.backups.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.backups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.backups.restore` | `roles/admin`, `roles/owner`, `roles/secretmanager.admin` |
| `secretmanager.backups.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.secrets.backup` | `roles/admin`, `roles/owner`, `roles/secretmanager.admin` |
| `secretmanager.secrets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.secrets.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/secretmanager.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `secretmanager.secrets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.secrets.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/secretmanager.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `secretmanager.secrets.enableManagedRotation` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.secrets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.secrets.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/connectors.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `secretmanager.secrets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+3 service agent roles) |
| `secretmanager.secrets.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.secrets.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `secretmanager.secrets.restore` | `roles/admin`, `roles/owner`, `roles/secretmanager.admin` |
| `secretmanager.secrets.rotate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.secretVersionAdder`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.secrets.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/secretmanager.admin` |
| `secretmanager.secrets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor` |
| `secretmanager.versions.access` | `roles/admin`, `roles/owner`, `roles/secretmanager.admin`, `roles/secretmanager.secretAccessor` |
| `secretmanager.versions.add` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.secretVersionAdder`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.versions.destroy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.versions.disable` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.versions.enable` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.versions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/secretmanager.secretVersionManager` |
| `secretmanager.versions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/secretmanager.admin`, `roles/secretmanager.editor`, `roles/secretmanager.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/secretmanager.secretVersionManager`, `roles/wiz.cloudInventoryViewer` |

## Notes

- Roles and permissions of the `secretmanager` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/secretmanager (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
