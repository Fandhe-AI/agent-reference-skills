---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/timeseriesinsights
---

# Timeseries Insights API IAM roles and permissions

## Signature / Usage

Predefined roles of `timeseriesinsights` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `timeseriesinsights.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/timeseriesinsights.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Timeseriesinsights Admin (`roles/timeseriesinsights.admin`)

- Launch stage: Beta
- Admin role for timeseriesinsights
- Permissions (10): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `timeseriesinsights.datasets.create`, `timeseriesinsights.datasets.delete`, `timeseriesinsights.datasets.evaluate`, `timeseriesinsights.datasets.list`, `timeseriesinsights.datasets.query`, `timeseriesinsights.datasets.update`, `timeseriesinsights.locations.get`, `timeseriesinsights.locations.list`

#### Timeseriesinsights Viewer (`roles/timeseriesinsights.viewer`)

- Launch stage: Beta
- Viewer role for timeseriesinsights
- Permissions (7): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `timeseriesinsights.datasets.evaluate`, `timeseriesinsights.datasets.list`, `timeseriesinsights.datasets.query`, `timeseriesinsights.locations.get`, `timeseriesinsights.locations.list`

#### Timeseries Insights DataSet Editor (`roles/timeseriesinsights.datasetsEditor`)

- Launch stage: Beta
- Edit access to DataSets.
- Permissions (8): `timeseriesinsights.datasets.create`, `timeseriesinsights.datasets.delete`, `timeseriesinsights.datasets.evaluate`, `timeseriesinsights.datasets.list`, `timeseriesinsights.datasets.query`, `timeseriesinsights.datasets.update`, `timeseriesinsights.locations.get`, `timeseriesinsights.locations.list`

#### Timeseries Insights DataSet Owner (`roles/timeseriesinsights.datasetsOwner`)

- Launch stage: Beta
- Full access to DataSets.
- Permissions (8): `timeseriesinsights.datasets.create`, `timeseriesinsights.datasets.delete`, `timeseriesinsights.datasets.evaluate`, `timeseriesinsights.datasets.list`, `timeseriesinsights.datasets.query`, `timeseriesinsights.datasets.update`, `timeseriesinsights.locations.get`, `timeseriesinsights.locations.list`

#### Timeseries Insights DataSet Viewer (`roles/timeseriesinsights.datasetsViewer`)

- Launch stage: Beta
- Read-only access (List and Query) to DataSets.
- Permissions (5): `timeseriesinsights.datasets.evaluate`, `timeseriesinsights.datasets.list`, `timeseriesinsights.datasets.query`, `timeseriesinsights.locations.get`, `timeseriesinsights.locations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/timeseriesinsights.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `timeseriesinsights.datasets.create` | `roles/owner`, `roles/editor`, `roles/timeseriesinsights.admin`, `roles/admin`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/writer` |
| `timeseriesinsights.datasets.delete` | `roles/owner`, `roles/editor`, `roles/timeseriesinsights.admin`, `roles/admin`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/writer` |
| `timeseriesinsights.datasets.evaluate` | `roles/owner`, `roles/editor`, `roles/viewer`, `roles/timeseriesinsights.admin`, `roles/timeseriesinsights.viewer`, `roles/admin`, `roles/iam.supportUser`, `roles/reader`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/timeseriesinsights.datasetsViewer`, `roles/writer` |
| `timeseriesinsights.datasets.list` | `roles/owner`, `roles/editor`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/timeseriesinsights.admin`, `roles/timeseriesinsights.viewer`, `roles/admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/reader`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/timeseriesinsights.datasetsViewer`, `roles/writer` |
| `timeseriesinsights.datasets.query` | `roles/owner`, `roles/editor`, `roles/viewer`, `roles/timeseriesinsights.admin`, `roles/timeseriesinsights.viewer`, `roles/admin`, `roles/iam.supportUser`, `roles/reader`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/timeseriesinsights.datasetsViewer`, `roles/writer` |
| `timeseriesinsights.datasets.update` | `roles/owner`, `roles/editor`, `roles/timeseriesinsights.admin`, `roles/admin`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/writer` |
| `timeseriesinsights.locations.get` | `roles/owner`, `roles/editor`, `roles/viewer`, `roles/timeseriesinsights.admin`, `roles/timeseriesinsights.viewer`, `roles/admin`, `roles/iam.supportUser`, `roles/reader`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/timeseriesinsights.datasetsViewer`, `roles/writer` |
| `timeseriesinsights.locations.list` | `roles/owner`, `roles/editor`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/timeseriesinsights.admin`, `roles/timeseriesinsights.viewer`, `roles/admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/reader`, `roles/timeseriesinsights.datasetsEditor`, `roles/timeseriesinsights.datasetsOwner`, `roles/timeseriesinsights.datasetsViewer`, `roles/writer` |

## Notes

- Roles and permissions of the `timeseriesinsights` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/timeseriesinsights (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
