---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataprocessing
---

# Customer Usage Data Processing IAM roles and permissions

## Signature / Usage

Predefined roles of `dataprocessing` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `dataprocessing.*` namespace). Roles can also include permissions of other services (for example `billing.accounts.get` in `roles/dataprocessing.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Data Processing Controls Resource Admin (`roles/dataprocessing.admin`)

- Data processing controls admin who can fully manage data processing controls settings and view all datasource data.
- Permissions (10): `billing.accounts.get`, `billing.accounts.list`, `dataprocessing.datasources.get`, `dataprocessing.datasources.list`, `dataprocessing.datasources.update`, `dataprocessing.featurecontrols.list`, `dataprocessing.featurecontrols.update`, `dataprocessing.groupcontrols.get`, `dataprocessing.groupcontrols.list`, `dataprocessing.groupcontrols.update`

#### Dataprocessing Editor (`roles/dataprocessing.editor`)

- Editor role for dataprocessing
- Permissions (8): `dataprocessing.datasources.get`, `dataprocessing.datasources.list`, `dataprocessing.datasources.update`, `dataprocessing.featurecontrols.list`, `dataprocessing.groupcontrols.get`, `dataprocessing.groupcontrols.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataprocessing Viewer (`roles/dataprocessing.viewer`)

- Viewer role for dataprocessing
- Permissions (7): `dataprocessing.datasources.get`, `dataprocessing.datasources.list`, `dataprocessing.featurecontrols.list`, `dataprocessing.groupcontrols.get`, `dataprocessing.groupcontrols.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Data Processing Controls Data Source Manager (`roles/dataprocessing.dataSourceManager`)

- Data processing controls data source manager who can get, list, and update the underlying data.
- Permissions (2): `dataprocessing.datasources.list`, `dataprocessing.datasources.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dataprocessing.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `dataprocessing.datasources.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/billing.admin`, `roles/billing.viewer`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.viewer`, `roles/billing.linkAdmin`, `roles/iam.supportUser` |
| `dataprocessing.datasources.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/billing.admin`, `roles/billing.viewer`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/billing.linkAdmin`, `roles/dataprocessing.dataSourceManager`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataprocessing.datasources.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.dataSourceManager` |
| `dataprocessing.featurecontrols.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataprocessing.featurecontrols.update` | `roles/admin`, `roles/owner`, `roles/dataprocessing.admin` |
| `dataprocessing.groupcontrols.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/billing.admin`, `roles/billing.viewer`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.viewer`, `roles/billing.linkAdmin`, `roles/iam.supportUser` |
| `dataprocessing.groupcontrols.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/billing.admin`, `roles/billing.viewer`, `roles/dataprocessing.admin`, `roles/dataprocessing.editor`, `roles/dataprocessing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/billing.linkAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataprocessing.groupcontrols.update` | `roles/admin`, `roles/owner`, `roles/dataprocessing.admin` |

## Notes

- Roles and permissions of the `dataprocessing` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataprocessing (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
