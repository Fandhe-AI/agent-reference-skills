---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/threatintelligence
---

# Google Threat Intelligence IAM roles and permissions

## Signature / Usage

Predefined roles of `threatintelligence` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `threatintelligence.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/threatintelligence.alertAdmin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### GTI Alert Admin (`roles/threatintelligence.alertAdmin`)

- Launch stage: Beta
- This role can view and edit all properties of resources.
- Permissions (12): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.alertdocuments.get`, `threatintelligence.alerts.get`, `threatintelligence.alerts.list`, `threatintelligence.alerts.update`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.listRevisions`, `threatintelligence.configurations.update`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

#### GTI Alert User (`roles/threatintelligence.alertUser`)

- Launch stage: Beta
- This role can view and edit properties of resources, except for editing configurations and exporting alerts.
- Permissions (11): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.alertdocuments.get`, `threatintelligence.alerts.get`, `threatintelligence.alerts.list`, `threatintelligence.alerts.update`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.listRevisions`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

#### CTEM Admin (`roles/threatintelligence.ctemAdmin`)

- Launch stage: Beta
- This role can view and edit all properties of resources along with the Projects.
- Permissions (8): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.listRevisions`, `threatintelligence.configurations.update`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

#### CTEM Editor (`roles/threatintelligence.ctemEditor`)

- Launch stage: Beta
- This role can view and edit all properties of resources.
- Permissions (8): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.listRevisions`, `threatintelligence.configurations.update`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

#### CTEM Project Admin (`roles/threatintelligence.ctemProjectAdmin`)

- Launch stage: Beta
- CTEM Project Admin
- Permissions (7): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.update`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

#### CTEM Viewer (`roles/threatintelligence.ctemViewer`)

- Launch stage: Beta
- This role can view all resources.
- Permissions (7): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `threatintelligence.configurations.get`, `threatintelligence.configurations.list`, `threatintelligence.configurations.listRevisions`, `threatintelligence.findings.get`, `threatintelligence.findings.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/threatintelligence.alertAdmin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `threatintelligence.alertdocuments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser` |
| `threatintelligence.alerts.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser` |
| `threatintelligence.alerts.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser` |
| `threatintelligence.alerts.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser` |
| `threatintelligence.configurations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemProjectAdmin`, `roles/threatintelligence.ctemViewer` |
| `threatintelligence.configurations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemProjectAdmin`, `roles/threatintelligence.ctemViewer` |
| `threatintelligence.configurations.listRevisions` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemViewer` |
| `threatintelligence.configurations.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemProjectAdmin` |
| `threatintelligence.findings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemProjectAdmin`, `roles/threatintelligence.ctemViewer` |
| `threatintelligence.findings.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/threatintelligence.alertAdmin`, `roles/threatintelligence.alertUser`, `roles/threatintelligence.ctemAdmin`, `roles/threatintelligence.ctemEditor`, `roles/threatintelligence.ctemProjectAdmin`, `roles/threatintelligence.ctemViewer` |

## Notes

- Roles and permissions of the `threatintelligence` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `threatintelligence` belongs to the scope of the `gcp-security-compliance` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/threatintelligence (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
