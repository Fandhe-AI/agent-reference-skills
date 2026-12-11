---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/errorreporting
---

# Error Reporting IAM roles and permissions

## Signature / Usage

Predefined roles of `errorreporting` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `errorreporting.*` namespace). Roles can also include permissions of other services (for example `cloudnotifications.activities.list` in `roles/errorreporting.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Error Reporting Admin (`roles/errorreporting.admin`)

- Launch stage: Beta
- Provides full access to Error Reporting data. Lowest-level resources where you can grant this role: - Project
- Permissions (16): `cloudnotifications.activities.list`, `errorreporting.applications.list`, `errorreporting.errorEvents.create`, `errorreporting.errorEvents.delete`, `errorreporting.errorEvents.list`, `errorreporting.groupMetadata.get`, `errorreporting.groupMetadata.update`, `errorreporting.groups.list`, `logging.notificationRules.create`, `logging.notificationRules.delete`, `logging.notificationRules.get`, `logging.notificationRules.list`, `logging.notificationRules.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`

#### Error Reporting User (`roles/errorreporting.user`)

- Launch stage: Beta
- Provides the permissions to read and write Error Reporting data, except for sending new error events. Lowest-level resources where you can grant this role: - Project
- Permissions (15): `cloudnotifications.activities.list`, `errorreporting.applications.list`, `errorreporting.errorEvents.delete`, `errorreporting.errorEvents.list`, `errorreporting.groupMetadata.get`, `errorreporting.groupMetadata.update`, `errorreporting.groups.list`, `logging.notificationRules.create`, `logging.notificationRules.delete`, `logging.notificationRules.get`, `logging.notificationRules.list`, `logging.notificationRules.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`

#### Error Reporting Viewer (`roles/errorreporting.viewer`)

- Launch stage: Beta
- Provides read-only access to Error Reporting data. Lowest-level resources where you can grant this role: - Project
- Permissions (10): `cloudnotifications.activities.list`, `errorreporting.applications.list`, `errorreporting.errorEvents.list`, `errorreporting.groupMetadata.get`, `errorreporting.groups.list`, `logging.notificationRules.get`, `logging.notificationRules.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`

#### Error Reporting Writer (`roles/errorreporting.writer`)

- Launch stage: Beta
- Provides the permissions to send error events to Error Reporting. Lowest-level resources where you can grant this role: - Service Account
- Permissions (1): `errorreporting.errorEvents.create`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/errorreporting.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the lowest-level resource listed for that role under "Lowest-level resources where you can grant this role" in the role list above, where the role entry has that line; for a role without it, grant it on the narrowest resource the role supports. To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `errorreporting.applications.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/errorreporting.admin`, `roles/errorreporting.user`, `roles/errorreporting.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `errorreporting.errorEvents.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/errorreporting.admin`, `roles/errorreporting.writer` |
| `errorreporting.errorEvents.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/errorreporting.admin`, `roles/errorreporting.user` |
| `errorreporting.errorEvents.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/errorreporting.admin`, `roles/errorreporting.user`, `roles/errorreporting.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `errorreporting.groupMetadata.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/errorreporting.admin`, `roles/errorreporting.user`, `roles/errorreporting.viewer`, `roles/cloudhub.operator`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `errorreporting.groupMetadata.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/errorreporting.admin`, `roles/errorreporting.user` |
| `errorreporting.groups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/errorreporting.admin`, `roles/errorreporting.user`, `roles/errorreporting.viewer`, `roles/firebase.admin`, `roles/firebase.editor`, `roles/firebase.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/firebase.developAdmin`, `roles/firebase.developViewer`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `errorreporting` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/errorreporting (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
