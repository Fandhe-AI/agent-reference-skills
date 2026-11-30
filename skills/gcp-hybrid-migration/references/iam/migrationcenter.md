---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/migrationcenter
---

# Google Cloud Migration Center IAM roles and permissions

## Signature / Usage

Predefined roles of `migrationcenter` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `migrationcenter.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/migrationcenter.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Migration Center Admin (`roles/migrationcenter.admin`)

- Launch stage: Beta
- Full access to Migration Center all resources.
- Permissions (76): `migrationcenter.assets.delete`, `migrationcenter.assets.get`, `migrationcenter.assets.list`, `migrationcenter.assets.reportFrames`, `migrationcenter.assets.update`, `migrationcenter.assetsExportJobs.create`, `migrationcenter.assetsExportJobs.delete`, `migrationcenter.assetsExportJobs.get`, `migrationcenter.assetsExportJobs.list`, `migrationcenter.assetsExportJobs.run`, `migrationcenter.discoveryClients.create`, `migrationcenter.discoveryClients.delete`, `migrationcenter.discoveryClients.get`, `migrationcenter.discoveryClients.list`, `migrationcenter.discoveryClients.sendHeartbeat`, `migrationcenter.discoveryClients.update`, `migrationcenter.errorFrames.get`, `migrationcenter.errorFrames.list`, `migrationcenter.groups.create`, `migrationcenter.groups.delete`, `migrationcenter.groups.get`, `migrationcenter.groups.list`, `migrationcenter.groups.update`, `migrationcenter.importDataFiles.create`, `migrationcenter.importDataFiles.delete`, `migrationcenter.importDataFiles.get`, `migrationcenter.importDataFiles.list`, `migrationcenter.importJobs.create`, `migrationcenter.importJobs.delete`, `migrationcenter.importJobs.get`, `migrationcenter.importJobs.list`, `migrationcenter.importJobs.update`, `migrationcenter.locations.get`, `migrationcenter.locations.list`, `migrationcenter.operations.cancel`, `migrationcenter.operations.delete`, `migrationcenter.operations.get`, `migrationcenter.operations.list`, `migrationcenter.preferenceSets.create`, `migrationcenter.preferenceSets.delete`, `migrationcenter.preferenceSets.get`, `migrationcenter.preferenceSets.list`, `migrationcenter.preferenceSets.update`, `migrationcenter.relations.get`, `migrationcenter.relations.list`, `migrationcenter.reportConfigs.create`, `migrationcenter.reportConfigs.delete`, `migrationcenter.reportConfigs.get`, `migrationcenter.reportConfigs.list`, `migrationcenter.reports.create`, `migrationcenter.reports.delete`, `migrationcenter.reports.get`, `migrationcenter.reports.list`, `migrationcenter.settings.get`, `migrationcenter.settings.update`, `migrationcenter.sources.create`, `migrationcenter.sources.delete`, `migrationcenter.sources.get`, `migrationcenter.sources.list`, `migrationcenter.sources.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.annotations.create`, `rma.annotations.get`, `rma.collectors.create`, `rma.collectors.delete`, `rma.collectors.get`, `rma.collectors.list`, `rma.collectors.update`, `rma.locations.get`, `rma.locations.list`, `rma.operations.cancel`, `rma.operations.delete`, `rma.operations.get`, `rma.operations.list`, `serviceusage.quotas.get`

#### Migration Center Viewer (`roles/migrationcenter.viewer`)

- Launch stage: Beta
- Read-only access to Migration Center all resources.
- Permissions (39): `migrationcenter.assets.get`, `migrationcenter.assets.list`, `migrationcenter.assetsExportJobs.get`, `migrationcenter.assetsExportJobs.list`, `migrationcenter.discoveryClients.get`, `migrationcenter.discoveryClients.list`, `migrationcenter.errorFrames.get`, `migrationcenter.errorFrames.list`, `migrationcenter.groups.get`, `migrationcenter.groups.list`, `migrationcenter.importDataFiles.get`, `migrationcenter.importDataFiles.list`, `migrationcenter.importJobs.get`, `migrationcenter.importJobs.list`, `migrationcenter.locations.get`, `migrationcenter.locations.list`, `migrationcenter.operations.get`, `migrationcenter.operations.list`, `migrationcenter.preferenceSets.get`, `migrationcenter.preferenceSets.list`, `migrationcenter.relations.get`, `migrationcenter.relations.list`, `migrationcenter.reportConfigs.get`, `migrationcenter.reportConfigs.list`, `migrationcenter.reports.get`, `migrationcenter.reports.list`, `migrationcenter.settings.get`, `migrationcenter.sources.get`, `migrationcenter.sources.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.annotations.get`, `rma.collectors.get`, `rma.collectors.list`, `rma.locations.get`, `rma.locations.list`, `rma.operations.get`, `rma.operations.list`, `serviceusage.quotas.get`

#### Migration Center Discovery Client (`roles/migrationcenter.discoveryClient`)

- Launch stage: Beta
- Migration Center Discover Client role
- Permissions (3): `migrationcenter.assets.reportFrames`, `migrationcenter.discoveryClients.get`, `migrationcenter.discoveryClients.sendHeartbeat`

#### Migration Center Discovery Client Registrator (`roles/migrationcenter.discoveryClientRegistrator`)

- Launch stage: Beta
- Registrator of Migration Center Discover Clients
- Permissions (8): `migrationcenter.discoveryClients.create`, `migrationcenter.discoveryClients.delete`, `migrationcenter.discoveryClients.update`, `migrationcenter.operations.get`, `migrationcenter.sources.create`, `migrationcenter.sources.delete`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Migration Center Service Agent (`roles/migrationcenter.serviceAgent`)

- Gives Migration Center Service Account access to objects storedin object store and Cloud Migration products.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (2): `storage.objects.get`, `vmmigration.migratingVms.create`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/migrationcenter.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `migrationcenter.assets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.assets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.assets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `migrationcenter.assets.reportFrames` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClient` (+1 service agent role) |
| `migrationcenter.assets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.assetsExportJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.assetsExportJobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.assetsExportJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.assetsExportJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.assetsExportJobs.run` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.discoveryClients.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClientRegistrator` |
| `migrationcenter.discoveryClients.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClientRegistrator` |
| `migrationcenter.discoveryClients.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser`, `roles/migrationcenter.discoveryClient` |
| `migrationcenter.discoveryClients.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.discoveryClients.sendHeartbeat` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClient` |
| `migrationcenter.discoveryClients.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClientRegistrator` |
| `migrationcenter.errorFrames.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.errorFrames.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.groups.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.groups.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.groups.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.groups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.groups.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.importDataFiles.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.importDataFiles.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.importDataFiles.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.importDataFiles.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.importJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.importJobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.importJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `migrationcenter.importJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `migrationcenter.importJobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser`, `roles/migrationcenter.discoveryClientRegistrator` |
| `migrationcenter.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.preferenceSets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.preferenceSets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.preferenceSets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.preferenceSets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.preferenceSets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.relations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.relations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.reportConfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.reportConfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.reportConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.reportConfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.reports.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.reports.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.reports.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.reports.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `migrationcenter.settings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` |
| `migrationcenter.settings.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` |
| `migrationcenter.sources.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClientRegistrator` (+1 service agent role) |
| `migrationcenter.sources.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin`, `roles/migrationcenter.discoveryClientRegistrator` (+1 service agent role) |
| `migrationcenter.sources.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `migrationcenter.sources.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/migrationcenter.admin`, `roles/migrationcenter.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `migrationcenter.sources.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/migrationcenter.admin` (+1 service agent role) |

## Notes

- Roles and permissions of the `migrationcenter` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/migrationcenter (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
