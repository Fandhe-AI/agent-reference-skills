---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/databasecenter
---

# Database Center IAM roles and permissions

## Signature / Usage

Predefined roles of `databasecenter` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `databasecenter.*` namespace). Roles can also include permissions of other services (for example `cloudaicompanion.entitlements.get` in `roles/databasecenter.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Database Center Admin (`roles/databasecenter.admin`)

- Admin role for Database Center resource data
- Permissions (23): `cloudaicompanion.entitlements.get`, `databasecenter.databaseGroups.list`, `databasecenter.fleetHealthStats.list`, `databasecenter.fleetInsights.list`, `databasecenter.fleetStats.list`, `databasecenter.locations.list`, `databasecenter.products.list`, `databasecenter.queryStats.list`, `databasecenter.reportConfigs.create`, `databasecenter.reportConfigs.delete`, `databasecenter.reportConfigs.get`, `databasecenter.reportConfigs.list`, `databasecenter.reportConfigs.update`, `databasecenter.userLabels.list`, `databasecenter.userTags.list`, `databasesconsole.databaseCenterViews.create`, `databasesconsole.databaseCenterViews.delete`, `databasesconsole.databaseCenterViews.search`, `databasesconsole.databaseCenterViews.update`, `databasesconsole.locations.get`, `databasesconsole.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Database Center Viewer (`roles/databasecenter.viewer`)

- Viewer role for Database Center resource data
- Permissions (17): `cloudaicompanion.entitlements.get`, `databasecenter.databaseGroups.list`, `databasecenter.fleetHealthStats.list`, `databasecenter.fleetInsights.list`, `databasecenter.fleetStats.list`, `databasecenter.locations.list`, `databasecenter.products.list`, `databasecenter.queryStats.list`, `databasecenter.reportConfigs.get`, `databasecenter.reportConfigs.list`, `databasecenter.userLabels.list`, `databasecenter.userTags.list`, `databasesconsole.databaseCenterViews.search`, `databasesconsole.locations.get`, `databasesconsole.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/databasecenter.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `databasecenter.databaseGroups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `databasecenter.fleetHealthStats.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.fleetInsights.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.fleetStats.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `databasecenter.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.products.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.queryStats.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.reportConfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/databasecenter.admin` |
| `databasecenter.reportConfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/databasecenter.admin` |
| `databasecenter.reportConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.supportUser` |
| `databasecenter.reportConfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `databasecenter.reportConfigs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/databasecenter.admin` |
| `databasecenter.userLabels.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `databasecenter.userTags.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/databasecenter.admin`, `roles/databasecenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |

## Notes

- Roles and permissions of the `databasecenter` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/databasecenter (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
