---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/appoptimize
---

# App Optimize API IAM roles and permissions

## Signature / Usage

Predefined roles of `appoptimize` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `appoptimize.*` namespace).

### Roles

#### App Optimize Admin (`roles/appoptimize.admin`)

- Launch stage: Beta
- Lets you create, read, update, and delete App Optimize resources.
- Permissions (11): `appoptimize.locations.get`, `appoptimize.locations.list`, `appoptimize.operations.cancel`, `appoptimize.operations.delete`, `appoptimize.operations.get`, `appoptimize.operations.list`, `appoptimize.reports.create`, `appoptimize.reports.delete`, `appoptimize.reports.get`, `appoptimize.reports.getData`, `appoptimize.reports.list`

#### App Optimize Viewer (`roles/appoptimize.viewer`)

- Launch stage: Beta
- Lets you read App Optimize resources.
- Permissions (7): `appoptimize.locations.get`, `appoptimize.locations.list`, `appoptimize.operations.get`, `appoptimize.operations.list`, `appoptimize.reports.get`, `appoptimize.reports.getData`, `appoptimize.reports.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/appoptimize.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `appoptimize.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/geminicloudassist.admin`, `roles/geminicloudassist.editor`, `roles/geminicloudassist.user`, `roles/geminicloudassist.viewer`, `roles/iam.supportUser` |
| `appoptimize.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/geminicloudassist.admin`, `roles/geminicloudassist.editor`, `roles/geminicloudassist.user`, `roles/geminicloudassist.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `appoptimize.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/appoptimize.admin` |
| `appoptimize.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/appoptimize.admin` |
| `appoptimize.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/iam.supportUser` |
| `appoptimize.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `appoptimize.reports.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/appoptimize.admin` |
| `appoptimize.reports.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/appoptimize.admin` |
| `appoptimize.reports.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/iam.supportUser` |
| `appoptimize.reports.getData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/iam.supportUser` |
| `appoptimize.reports.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/appoptimize.admin`, `roles/appoptimize.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `appoptimize` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/appoptimize (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
