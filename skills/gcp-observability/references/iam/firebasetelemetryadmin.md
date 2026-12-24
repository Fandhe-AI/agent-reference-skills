---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetryadmin
---

# Firebase Telemetry Admin IAM roles and permissions

## Signature / Usage

Predefined roles of `firebasetelemetryadmin` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `firebasetelemetryadmin.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/firebasetelemetryadmin.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Firebase Telemetry Admin Admin (`roles/firebasetelemetryadmin.admin`)

- Launch stage: Beta
- Full access to Firebase Telemetry Admin resources.
- Permissions (18): `firebasetelemetryadmin.configs.create`, `firebasetelemetryadmin.configs.delete`, `firebasetelemetryadmin.configs.get`, `firebasetelemetryadmin.configs.list`, `firebasetelemetryadmin.configs.update`, `firebasetelemetryadmin.locations.get`, `firebasetelemetryadmin.locations.list`, `firebasetelemetryadmin.mappingFiles.create`, `firebasetelemetryadmin.mappingFiles.delete`, `firebasetelemetryadmin.mappingFiles.get`, `firebasetelemetryadmin.mappingFiles.list`, `firebasetelemetryadmin.mappingFiles.update`, `firebasetelemetryadmin.operations.cancel`, `firebasetelemetryadmin.operations.delete`, `firebasetelemetryadmin.operations.get`, `firebasetelemetryadmin.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Firebase Telemetry Admin Viewer (`roles/firebasetelemetryadmin.viewer`)

- Launch stage: Beta
- Readonly access to Firebase Telemetry Admin resources.
- Permissions (10): `firebasetelemetryadmin.configs.get`, `firebasetelemetryadmin.configs.list`, `firebasetelemetryadmin.locations.get`, `firebasetelemetryadmin.locations.list`, `firebasetelemetryadmin.mappingFiles.get`, `firebasetelemetryadmin.mappingFiles.list`, `firebasetelemetryadmin.operations.get`, `firebasetelemetryadmin.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/firebasetelemetryadmin.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `firebasetelemetryadmin.configs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.configs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.configs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.configs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.configs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.mappingFiles.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.mappingFiles.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.mappingFiles.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.mappingFiles.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.mappingFiles.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebasecrashlytics.admin`, `roles/firebasetelemetryadmin.admin`, `roles/firebase.qualityAdmin` |
| `firebasetelemetryadmin.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.supportUser` |
| `firebasetelemetryadmin.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/firebasecrashlytics.admin`, `roles/firebasecrashlytics.viewer`, `roles/firebasetelemetryadmin.admin`, `roles/firebasetelemetryadmin.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/firebase.qualityAdmin`, `roles/firebase.qualityViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `firebasetelemetryadmin` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `firebasetelemetryadmin` belongs to the scope of the `gcp-observability` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetryadmin (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
