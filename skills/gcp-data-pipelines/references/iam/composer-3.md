---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/composer
---

# Managed Service for Apache Airflow IAM roles and permissions (part 3/3)

## Signature / Usage

For each permission of `composer`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [composer-1.md](./composer-1.md), [composer-2.md](./composer-2.md). The permissions table covers only the permissions the official page lists for this service (the `composer.*` namespace). Roles can also include permissions of other services (for example `cloudkms.keyHandles.create` in `roles/composer.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/composer.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/composer.admin
```

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `composer.dags.execute` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer` |
| `composer.dags.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.supportUser` (+1 service agent role) |
| `composer.dags.getSourceCode` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.supportUser` |
| `composer.dags.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.environments.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.environments.createTagBinding` | `roles/admin`, `roles/owner`, `roles/composer.admin`, `roles/resourcemanager.tagUser`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `composer.environments.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.environments.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/composer.admin`, `roles/resourcemanager.tagUser`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `composer.environments.executeAirflowCommand` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.environments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/composer.worker`, `roles/iam.supportUser` (+1 service agent role) |
| `composer.environments.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `composer.environments.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.environments.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.environments.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.imageversions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.supportUser` |
| `composer.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.userworkloadsconfigmaps.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.userworkloadsconfigmaps.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.userworkloadsconfigmaps.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.supportUser` |
| `composer.userworkloadsconfigmaps.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.userworkloadsconfigmaps.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.userworkloadssecrets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.userworkloadssecrets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |
| `composer.userworkloadssecrets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.supportUser` |
| `composer.userworkloadssecrets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.user`, `roles/composer.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/composer.environmentAndStorageObjectAdmin`, `roles/composer.environmentAndStorageObjectUser`, `roles/composer.environmentAndStorageObjectViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `composer.userworkloadssecrets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/composer.admin`, `roles/composer.editor`, `roles/composer.environmentAndStorageObjectAdmin` |

## Notes

- Roles and permissions of the `composer` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/composer (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
