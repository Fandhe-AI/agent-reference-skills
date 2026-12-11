---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/identitytoolkit
---

# Identity Toolkit IAM roles and permissions

## Signature / Usage

Predefined roles of `identitytoolkit` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `identitytoolkit.*` namespace). Roles can also include permissions of other services (for example `firebaseauth.configs.create` in `roles/identitytoolkit.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Identity Toolkit Admin (`roles/identitytoolkit.admin`)

- Full access to Identity Toolkit resources.
- Permissions (18): `firebaseauth.configs.create`, `firebaseauth.configs.get`, `firebaseauth.configs.getHashConfig`, `firebaseauth.configs.getSecret`, `firebaseauth.configs.update`, `firebaseauth.users.create`, `firebaseauth.users.createSession`, `firebaseauth.users.delete`, `firebaseauth.users.get`, `firebaseauth.users.sendEmail`, `firebaseauth.users.update`, `identitytoolkit.tenants.create`, `identitytoolkit.tenants.delete`, `identitytoolkit.tenants.get`, `identitytoolkit.tenants.getIamPolicy`, `identitytoolkit.tenants.list`, `identitytoolkit.tenants.setIamPolicy`, `identitytoolkit.tenants.update`

#### Identity Toolkit editor (`roles/identitytoolkit.editor`)

- Write access to Identity Toolkit resources.
- Permissions (22): `firebase.clients.get`, `firebase.clients.list`, `firebase.projects.get`, `firebaseauth.configs.create`, `firebaseauth.configs.get`, `firebaseauth.configs.getHashConfig`, `firebaseauth.configs.getSecret`, `firebaseauth.configs.update`, `firebaseauth.users.create`, `firebaseauth.users.createSession`, `firebaseauth.users.delete`, `firebaseauth.users.get`, `firebaseauth.users.sendEmail`, `firebaseauth.users.update`, `identitytoolkit.tenants.create`, `identitytoolkit.tenants.delete`, `identitytoolkit.tenants.get`, `identitytoolkit.tenants.getIamPolicy`, `identitytoolkit.tenants.list`, `identitytoolkit.tenants.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Identity Toolkit Viewer (`roles/identitytoolkit.viewer`)

- Read access to Identity Toolkit resources.
- Permissions (5): `firebaseauth.configs.get`, `firebaseauth.users.get`, `identitytoolkit.tenants.get`, `identitytoolkit.tenants.getIamPolicy`, `identitytoolkit.tenants.list`

#### Identity Platform Service Agent (`roles/identitytoolkit.serviceAgent`)

- Gives Identity Platform service account access to customer project resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (5): `cloudfunctions.functions.invoke`, `recaptchaenterprise.assessments.create`, `recaptchaenterprise.keys.create`, `recaptchaenterprise.keys.delete`, `recaptchaenterprise.keys.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/identitytoolkit.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `identitytoolkit.tenants.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/identityplatform.admin`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor` (+1 service agent role) |
| `identitytoolkit.tenants.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/identityplatform.admin`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor` (+1 service agent role) |
| `identitytoolkit.tenants.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/identityplatform.admin`, `roles/identityplatform.viewer`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor`, `roles/identitytoolkit.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `identitytoolkit.tenants.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/identityplatform.admin`, `roles/identityplatform.viewer`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor`, `roles/identitytoolkit.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `identitytoolkit.tenants.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/identityplatform.admin`, `roles/identityplatform.viewer`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor`, `roles/identitytoolkit.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `identitytoolkit.tenants.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/identityplatform.admin`, `roles/identitytoolkit.admin` (+1 service agent role) |
| `identitytoolkit.tenants.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/identityplatform.admin`, `roles/identitytoolkit.admin`, `roles/identitytoolkit.editor` (+1 service agent role) |

## Notes

- Roles and permissions of the `identitytoolkit` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/identitytoolkit (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
