---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/vmmigration
---

# VM Migration IAM roles and permissions

## Signature / Usage

Predefined roles of `vmmigration` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `vmmigration.*` namespace). Roles can also include permissions of other services (for example `cloudkms.keyHandles.create` in `roles/vmmigration.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### VM Migration Administrator (`roles/vmmigration.admin`)

- Ability to view and edit all VM Migration objects
- Permissions (70): `cloudkms.keyHandles.create`, `cloudkms.keyHandles.get`, `cloudkms.keyHandles.list`, `cloudkms.operations.get`, `cloudkms.projects.showEffectiveAutokeyConfig`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vmmigration.cloneJobs.create`, `vmmigration.cloneJobs.get`, `vmmigration.cloneJobs.list`, `vmmigration.cloneJobs.update`, `vmmigration.cutoverJobs.create`, `vmmigration.cutoverJobs.get`, `vmmigration.cutoverJobs.list`, `vmmigration.cutoverJobs.update`, `vmmigration.datacenterConnectors.create`, `vmmigration.datacenterConnectors.delete`, `vmmigration.datacenterConnectors.get`, `vmmigration.datacenterConnectors.list`, `vmmigration.datacenterConnectors.update`, `vmmigration.deployments.create`, `vmmigration.deployments.get`, `vmmigration.deployments.list`, `vmmigration.groups.create`, `vmmigration.groups.createTagBinding`, `vmmigration.groups.delete`, `vmmigration.groups.deleteTagBinding`, `vmmigration.groups.get`, `vmmigration.groups.list`, `vmmigration.groups.listEffectiveTags`, `vmmigration.groups.listTagBindings`, `vmmigration.groups.update`, `vmmigration.imageImportJobs.cancel`, `vmmigration.imageImportJobs.get`, `vmmigration.imageImportJobs.list`, `vmmigration.imageImports.create`, `vmmigration.imageImports.delete`, `vmmigration.imageImports.get`, `vmmigration.imageImports.list`, `vmmigration.locations.get`, `vmmigration.locations.list`, `vmmigration.migratingVms.create`, `vmmigration.migratingVms.delete`, `vmmigration.migratingVms.get`, `vmmigration.migratingVms.list`, `vmmigration.migratingVms.update`, `vmmigration.operations.cancel`, `vmmigration.operations.delete`, `vmmigration.operations.get`, `vmmigration.operations.list`, `vmmigration.replicationCycles.get`, `vmmigration.replicationCycles.list`, `vmmigration.sources.create`, `vmmigration.sources.createTagBinding`, `vmmigration.sources.delete`, `vmmigration.sources.deleteTagBinding`, `vmmigration.sources.get`, `vmmigration.sources.list`, `vmmigration.sources.listEffectiveTags`, `vmmigration.sources.listTagBindings`, `vmmigration.sources.update`, `vmmigration.targets.create`, `vmmigration.targets.delete`, `vmmigration.targets.get`, `vmmigration.targets.list`, `vmmigration.targets.update`, `vmmigration.utilizationReports.create`, `vmmigration.utilizationReports.delete`, `vmmigration.utilizationReports.get`, `vmmigration.utilizationReports.list`

#### VM Migration Viewer (`roles/vmmigration.viewer`)

- Ability to view all VM Migration objects
- Permissions (30): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `vmmigration.cloneJobs.get`, `vmmigration.cloneJobs.list`, `vmmigration.cutoverJobs.get`, `vmmigration.cutoverJobs.list`, `vmmigration.datacenterConnectors.get`, `vmmigration.datacenterConnectors.list`, `vmmigration.deployments.get`, `vmmigration.deployments.list`, `vmmigration.groups.get`, `vmmigration.groups.list`, `vmmigration.imageImportJobs.get`, `vmmigration.imageImportJobs.list`, `vmmigration.imageImports.get`, `vmmigration.imageImports.list`, `vmmigration.locations.get`, `vmmigration.locations.list`, `vmmigration.migratingVms.get`, `vmmigration.migratingVms.list`, `vmmigration.operations.get`, `vmmigration.operations.list`, `vmmigration.replicationCycles.get`, `vmmigration.replicationCycles.list`, `vmmigration.sources.get`, `vmmigration.sources.list`, `vmmigration.targets.get`, `vmmigration.targets.list`, `vmmigration.utilizationReports.get`, `vmmigration.utilizationReports.list`

#### VM Migration Service Agent (`roles/vmmigration.serviceAgent`)

- Grants VM Migration Service Account access to create migrated VMs, disks and images in the user project.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (40): `compute.addresses.get`, `compute.addresses.list`, `compute.addresses.use`, `compute.addresses.useInternal`, `compute.disks.create`, `compute.disks.createSnapshot`, `compute.disks.delete`, `compute.disks.get`, `compute.disks.setLabels`, `compute.disks.use`, `compute.disks.useReadOnly`, `compute.globalOperations.get`, `compute.globalOperations.list`, `compute.images.create`, `compute.images.get`, `compute.images.setLabels`, `compute.images.useReadOnly`, `compute.instances.create`, `compute.instances.delete`, `compute.instances.get`, `compute.instances.setLabels`, `compute.instances.setMetadata`, `compute.instances.setServiceAccount`, `compute.instances.setTags`, `compute.instances.stop`, `compute.instances.update`, `compute.instances.useReadOnly`, `compute.machineImages.create`, `compute.machineImages.get`, `compute.machineTypes.list`, `compute.networks.get`, `compute.networks.use`, `compute.networks.useExternalIp`, `compute.storagePools.get`, `compute.storagePools.use`, `compute.subnetworks.use`, `compute.subnetworks.useExternalIp`, `compute.zoneOperations.get`, `compute.zoneOperations.list`, `compute.zones.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/vmmigration.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `vmmigration.cloneJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.cloneJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.cloneJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.cloneJobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.cutoverJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.cutoverJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.cutoverJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.cutoverJobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.datacenterConnectors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.datacenterConnectors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.datacenterConnectors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.datacenterConnectors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `vmmigration.datacenterConnectors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.deployments.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.deployments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.deployments.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.groups.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.groups.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `vmmigration.groups.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.groups.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `vmmigration.groups.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.groups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.groups.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.groups.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.groups.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.imageImportJobs.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.imageImportJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.imageImportJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.imageImports.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.imageImports.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.imageImports.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.imageImports.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `vmmigration.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `vmmigration.migratingVms.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` (+1 service agent role) |
| `vmmigration.migratingVms.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.migratingVms.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.migratingVms.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `vmmigration.migratingVms.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.replicationCycles.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.replicationCycles.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.sources.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.sources.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `vmmigration.sources.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.sources.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `vmmigration.sources.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.sources.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `vmmigration.sources.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.sources.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmmigration.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.sources.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.targets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.targets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.targets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.targets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `vmmigration.targets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.utilizationReports.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.utilizationReports.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmmigration.admin` |
| `vmmigration.utilizationReports.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.supportUser` |
| `vmmigration.utilizationReports.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmmigration.admin`, `roles/vmmigration.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `vmmigration` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/vmmigration (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
