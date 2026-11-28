---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataprocrm
---

# Managed Service for Apache Spark Resource Manager IAM roles and permissions

## Signature / Usage

Predefined roles of `dataprocrm` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `dataprocrm.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/dataprocrm.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Dataproc Resource Manager Admin (`roles/dataprocrm.admin`)

- Launch stage: Beta
- Grants full access to all Dataproc Resource Manager resources. Intended for users that need to create and delete any Dataproc Resource Manager resources.
- Permissions (24): `dataprocrm.locations.get`, `dataprocrm.locations.list`, `dataprocrm.nodePools.create`, `dataprocrm.nodePools.delete`, `dataprocrm.nodePools.deleteNodes`, `dataprocrm.nodePools.get`, `dataprocrm.nodePools.list`, `dataprocrm.nodePools.resize`, `dataprocrm.nodes.get`, `dataprocrm.nodes.heartbeat`, `dataprocrm.nodes.list`, `dataprocrm.nodes.mintOAuthToken`, `dataprocrm.nodes.update`, `dataprocrm.operations.cancel`, `dataprocrm.operations.delete`, `dataprocrm.operations.get`, `dataprocrm.operations.list`, `dataprocrm.workloads.cancel`, `dataprocrm.workloads.create`, `dataprocrm.workloads.delete`, `dataprocrm.workloads.get`, `dataprocrm.workloads.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Resource Manager Viewer (`roles/dataprocrm.viewer`)

- Launch stage: Beta
- Grants read access to all Dataproc Resource Manager resources. Intended for users that need read-only access to Dataproc Resource Manager resources.
- Permissions (13): `dataprocrm.locations.get`, `dataprocrm.locations.list`, `dataprocrm.nodePools.get`, `dataprocrm.nodePools.list`, `dataprocrm.nodes.get`, `dataprocrm.nodes.list`, `dataprocrm.nodes.mintOAuthToken`, `dataprocrm.operations.get`, `dataprocrm.operations.list`, `dataprocrm.workloads.get`, `dataprocrm.workloads.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Resource Manager Node Service Agent (`roles/dataprocrm.nodeServiceAgent`)

- Dataproc Resource Manager Node Service Agent used to run managed resources in user project with restricted permissions.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (12): `dataprocrm.nodes.get`, `dataprocrm.nodes.heartbeat`, `dataprocrm.nodes.mintOAuthToken`, `logging.logEntries.create`, `logging.logEntries.route`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `serviceusage.services.use`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dataprocrm.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `dataprocrm.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.supportUser` |
| `dataprocrm.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `dataprocrm.nodePools.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.nodePools.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.nodePools.deleteNodes` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.nodePools.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.nodePools.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.nodePools.resize` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.nodes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/dataproc.serverlessEditor`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.supportUser` (+3 service agent roles) |
| `dataprocrm.nodes.heartbeat` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+3 service agent roles) |
| `dataprocrm.nodes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.nodes.mintOAuthToken` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/dataproc.worker`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.nodes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataprocrm.admin` (+1 service agent role) |
| `dataprocrm.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataprocrm.admin` |
| `dataprocrm.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/dataproc.serverlessEditor`, `roles/dataproc.serverlessNode`, `roles/dataproc.worker`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.workloads.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.workloads.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.workloads.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer` (+2 service agent roles) |
| `dataprocrm.workloads.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataprocrm.workloads.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/dataproc.admin`, `roles/dataproc.editor`, `roles/dataprocrm.admin`, `roles/dataprocrm.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataproc.serverlessEditor`, `roles/iam.dataScientist`, `roles/iam.mlEngineer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |

## Notes

- Roles and permissions of the `dataprocrm` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataprocrm (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
