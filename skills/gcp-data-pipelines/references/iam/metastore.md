---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/metastore
---

# Dataproc Metastore IAM roles and permissions

## Signature / Usage

Predefined roles of `metastore` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `metastore.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/metastore.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Dataproc Metastore Admin (`roles/metastore.admin`)

- Full access to all Dataproc Metastore resources.
- Permissions (52): `metastore.backups.create`, `metastore.backups.delete`, `metastore.backups.get`, `metastore.backups.getIamPolicy`, `metastore.backups.list`, `metastore.backups.setIamPolicy`, `metastore.backups.use`, `metastore.federations.create`, `metastore.federations.createTagBinding`, `metastore.federations.delete`, `metastore.federations.deleteTagBinding`, `metastore.federations.get`, `metastore.federations.getIamPolicy`, `metastore.federations.list`, `metastore.federations.listEffectiveTags`, `metastore.federations.listTagBindings`, `metastore.federations.setIamPolicy`, `metastore.federations.update`, `metastore.federations.use`, `metastore.imports.create`, `metastore.imports.get`, `metastore.imports.list`, `metastore.imports.update`, `metastore.locations.get`, `metastore.locations.list`, `metastore.migrations.cancel`, `metastore.migrations.complete`, `metastore.migrations.delete`, `metastore.migrations.get`, `metastore.migrations.list`, `metastore.migrations.start`, `metastore.operations.cancel`, `metastore.operations.delete`, `metastore.operations.get`, `metastore.operations.list`, `metastore.services.create`, `metastore.services.createTagBinding`, `metastore.services.delete`, `metastore.services.deleteTagBinding`, `metastore.services.export`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `metastore.services.mutateMetadata`, `metastore.services.queryMetadata`, `metastore.services.restore`, `metastore.services.setIamPolicy`, `metastore.services.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Metastore Editor (`roles/metastore.editor`)

- Read and write access to all Dataproc Metastore resources.
- Permissions (45): `metastore.backups.create`, `metastore.backups.delete`, `metastore.backups.get`, `metastore.backups.getIamPolicy`, `metastore.backups.list`, `metastore.backups.use`, `metastore.federations.create`, `metastore.federations.delete`, `metastore.federations.get`, `metastore.federations.getIamPolicy`, `metastore.federations.list`, `metastore.federations.listEffectiveTags`, `metastore.federations.listTagBindings`, `metastore.federations.update`, `metastore.federations.use`, `metastore.imports.create`, `metastore.imports.get`, `metastore.imports.list`, `metastore.imports.update`, `metastore.locations.get`, `metastore.locations.list`, `metastore.migrations.cancel`, `metastore.migrations.complete`, `metastore.migrations.delete`, `metastore.migrations.get`, `metastore.migrations.list`, `metastore.migrations.start`, `metastore.operations.cancel`, `metastore.operations.delete`, `metastore.operations.get`, `metastore.operations.list`, `metastore.services.create`, `metastore.services.createTagBinding`, `metastore.services.delete`, `metastore.services.deleteTagBinding`, `metastore.services.export`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `metastore.services.restore`, `metastore.services.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Metastore Viewer (`roles/metastore.viewer`)

- Viewer role for Dataproc Metastore
- Permissions (31): `metastore.backups.get`, `metastore.backups.getIamPolicy`, `metastore.backups.list`, `metastore.backups.use`, `metastore.databases.get`, `metastore.databases.getIamPolicy`, `metastore.databases.list`, `metastore.federations.get`, `metastore.federations.getIamPolicy`, `metastore.federations.list`, `metastore.federations.listEffectiveTags`, `metastore.federations.listTagBindings`, `metastore.imports.get`, `metastore.imports.list`, `metastore.locations.get`, `metastore.locations.list`, `metastore.migrations.get`, `metastore.migrations.list`, `metastore.operations.get`, `metastore.operations.list`, `metastore.services.export`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `metastore.tables.get`, `metastore.tables.getIamPolicy`, `metastore.tables.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Metastore Federation Accessor (`roles/metastore.federationAccessor`)

- Access to the Metastore Federation resource.
- Permissions (1): `metastore.federations.use`

#### Dataproc Metastore Metadata Editor (`roles/metastore.metadataEditor`)

- Access to read and modify the metadata of databases and tables under those databases.
- Permissions (14): `metastore.databases.create`, `metastore.databases.delete`, `metastore.databases.get`, `metastore.databases.getIamPolicy`, `metastore.databases.list`, `metastore.databases.update`, `metastore.services.get`, `metastore.services.use`, `metastore.tables.create`, `metastore.tables.delete`, `metastore.tables.get`, `metastore.tables.getIamPolicy`, `metastore.tables.list`, `metastore.tables.update`

#### Dataproc Metastore Metadata Mutate Admin (`roles/metastore.metadataMutateAdmin`)

- Access to mutate metadata from a Dataproc Metastore service's underlying metadata store.
- Permissions (1): `metastore.services.mutateMetadata`

#### Dataproc Metastore Metadata Operator (`roles/metastore.metadataOperator`)

- Read-only access to Dataproc Metastore resources with additional metadata operations permission.
- Permissions (22): `metastore.backups.create`, `metastore.backups.delete`, `metastore.backups.get`, `metastore.backups.list`, `metastore.backups.use`, `metastore.imports.create`, `metastore.imports.get`, `metastore.imports.list`, `metastore.imports.update`, `metastore.locations.get`, `metastore.locations.list`, `metastore.operations.get`, `metastore.operations.list`, `metastore.services.export`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `metastore.services.restore`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Metastore Data Owner (`roles/metastore.metadataOwner`)

- Full access to the metadata of databases and tables under those databases.
- Permissions (20): `metastore.databases.create`, `metastore.databases.delete`, `metastore.databases.get`, `metastore.databases.getIamPolicy`, `metastore.databases.list`, `metastore.databases.setIamPolicy`, `metastore.databases.update`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `metastore.services.use`, `metastore.tables.create`, `metastore.tables.delete`, `metastore.tables.get`, `metastore.tables.getIamPolicy`, `metastore.tables.list`, `metastore.tables.setIamPolicy`, `metastore.tables.update`

#### Dataproc Metastore Metadata Query Admin (`roles/metastore.metadataQueryAdmin`)

- Access to query metadata from a Dataproc Metastore service's underlying metadata store.
- Permissions (1): `metastore.services.queryMetadata`

#### Dataproc Metastore Metadata User (`roles/metastore.metadataUser`)

- Access to the Dataproc Metastore gRPC endpoint
- Permissions (4): `metastore.databases.get`, `metastore.databases.list`, `metastore.services.get`, `metastore.services.use`

#### Dataproc Metastore Metadata Viewer (`roles/metastore.metadataViewer`)

- Access to read the metadata of databases and tables under those databases
- Permissions (8): `metastore.databases.get`, `metastore.databases.getIamPolicy`, `metastore.databases.list`, `metastore.services.get`, `metastore.services.use`, `metastore.tables.get`, `metastore.tables.getIamPolicy`, `metastore.tables.list`

#### Dataproc Metastore Managed Migration Admin (`roles/metastore.migrationAdmin`)

- Access to Dataproc Metastore Managed Migration resources and workflow.
- Permissions (49): `cloudsql.instances.connect`, `cloudsql.instances.get`, `cloudsql.instances.login`, `compute.autoscalers.create`, `compute.autoscalers.delete`, `compute.disks.create`, `compute.disks.delete`, `compute.forwardingRules.create`, `compute.forwardingRules.delete`, `compute.forwardingRules.use`, `compute.instanceGroupManagers.create`, `compute.instanceGroupManagers.delete`, `compute.instanceGroupManagers.use`, `compute.instanceGroups.delete`, `compute.instanceGroups.use`, `compute.instanceTemplates.create`, `compute.instanceTemplates.delete`, `compute.instanceTemplates.get`, `compute.instanceTemplates.useReadOnly`, `compute.instances.create`, `compute.instances.delete`, `compute.instances.get`, `compute.instances.setMetadata`, `compute.machineTypes.list`, `compute.regionBackendServices.create`, `compute.regionBackendServices.delete`, `compute.regionBackendServices.use`, `compute.regionHealthChecks.create`, `compute.regionHealthChecks.delete`, `compute.regionHealthChecks.use`, `compute.regionHealthChecks.useReadOnly`, `compute.serviceAttachments.create`, `compute.serviceAttachments.delete`, `compute.subnetworks.get`, `compute.subnetworks.use`, `compute.zones.list`, `datastream.connectionProfiles.create`, `datastream.connectionProfiles.delete`, `datastream.objects.get`, `datastream.objects.list`, `datastream.objects.startBackfillJob`, `datastream.objects.stopBackfillJob`, `datastream.operations.get`, `datastream.privateConnections.create`, `datastream.privateConnections.delete`, `datastream.streams.create`, `datastream.streams.delete`, `datastream.streams.get`, `datastream.streams.update`

#### Dataproc Metastore Viewer (`roles/metastore.user`)

- Read-only access to all Dataproc Metastore resources.
- Permissions (21): `metastore.backups.get`, `metastore.backups.list`, `metastore.federations.get`, `metastore.federations.getIamPolicy`, `metastore.federations.list`, `metastore.federations.listEffectiveTags`, `metastore.federations.listTagBindings`, `metastore.imports.get`, `metastore.imports.list`, `metastore.locations.get`, `metastore.locations.list`, `metastore.operations.get`, `metastore.operations.list`, `metastore.services.export`, `metastore.services.get`, `metastore.services.getIamPolicy`, `metastore.services.list`, `metastore.services.listEffectiveTags`, `metastore.services.listTagBindings`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Dataproc Metastore Service Agent (`roles/metastore.serviceAgent`)

- Gives the Dataproc Metastore service account access to managed resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (57): `compute.addresses.createInternal`, `compute.addresses.deleteInternal`, `compute.addresses.get`, `compute.addresses.use`, `compute.forwardingRules.create`, `compute.forwardingRules.delete`, `compute.forwardingRules.get`, `compute.forwardingRules.pscCreate`, `compute.forwardingRules.pscDelete`, `compute.globalAddresses.createInternal`, `compute.globalAddresses.deleteInternal`, `compute.globalAddresses.get`, `compute.globalAddresses.list`, `compute.globalOperations.get`, `compute.globalOperations.list`, `compute.networks.addPeering`, `compute.networks.get`, `compute.networks.removePeering`, `compute.networks.updatePeering`, `compute.networks.use`, `compute.regionOperations.get`, `compute.subnetworks.get`, `compute.subnetworks.use`, `dns.changes.create`, `dns.changes.get`, `dns.managedZones.create`, `dns.managedZones.delete`, `dns.managedZones.get`, `dns.managedZones.list`, `dns.networks.bindPrivateDNSZone`, `dns.networks.targetWithPeeringZone`, `dns.resourceRecordSets.create`, `dns.resourceRecordSets.delete`, `dns.resourceRecordSets.get`, `dns.resourceRecordSets.list`, `dns.resourceRecordSets.update`, `metastore.databases.get`, `metastore.databases.setIamPolicy`, `metastore.databases.update`, `metastore.federations.use`, `metastore.services.get`, `metastore.tables.get`, `metastore.tables.setIamPolicy`, `metastore.tables.update`, `servicedirectory.namespaces.create`, `servicedirectory.namespaces.delete`, `servicedirectory.services.create`, `servicedirectory.services.delete`, `storage.buckets.create`, `storage.buckets.delete`, `storage.buckets.get`, `storage.buckets.update`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/metastore.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `metastore.backups.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.metadataOperator` |
| `metastore.backups.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.metadataOperator` |
| `metastore.backups.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.backups.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `metastore.backups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user`, `roles/wiz.cloudInventoryViewer` |
| `metastore.backups.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/metastore.admin` |
| `metastore.backups.use` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator` |
| `metastore.databases.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` |
| `metastore.databases.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` |
| `metastore.databases.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataUser`, `roles/metastore.metadataViewer` (+1 service agent role) |
| `metastore.databases.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataViewer` |
| `metastore.databases.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataUser`, `roles/metastore.metadataViewer` |
| `metastore.databases.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/metastore.metadataOwner` (+1 service agent role) |
| `metastore.databases.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` (+1 service agent role) |
| `metastore.federations.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.federations.createTagBinding` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `metastore.federations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.federations.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `metastore.federations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.user` |
| `metastore.federations.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.user` |
| `metastore.federations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.user`, `roles/wiz.cloudInventoryViewer` |
| `metastore.federations.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.user` |
| `metastore.federations.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.user` |
| `metastore.federations.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/metastore.admin` |
| `metastore.federations.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.federations.use` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.federationAccessor` (+1 service agent role) |
| `metastore.imports.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.metadataOperator` |
| `metastore.imports.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.imports.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.imports.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.metadataOperator` |
| `metastore.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user`, `roles/wiz.cloudInventoryViewer` |
| `metastore.migrations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.migrations.complete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.migrations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.migrations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser` |
| `metastore.migrations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `metastore.migrations.start` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.services.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.services.createTagBinding` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `metastore.services.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.services.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `metastore.services.export` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.user` |
| `metastore.services.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOperator`, `roles/metastore.metadataOwner`, `roles/metastore.metadataUser`, `roles/metastore.metadataViewer`, `roles/metastore.user` (+3 service agent roles) |
| `metastore.services.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.metadataOwner`, `roles/metastore.user` |
| `metastore.services.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.metadataOwner`, `roles/metastore.user`, `roles/wiz.cloudInventoryViewer` |
| `metastore.services.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.metadataOwner`, `roles/metastore.user` |
| `metastore.services.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataOperator`, `roles/metastore.metadataOwner`, `roles/metastore.user` |
| `metastore.services.mutateMetadata` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/metastore.metadataMutateAdmin` |
| `metastore.services.queryMetadata` | `roles/admin`, `roles/owner`, `roles/metastore.admin`, `roles/metastore.metadataQueryAdmin` |
| `metastore.services.restore` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor`, `roles/metastore.metadataOperator` |
| `metastore.services.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/metastore.admin` |
| `metastore.services.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.admin`, `roles/metastore.editor` |
| `metastore.services.use` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataUser`, `roles/metastore.metadataViewer` |
| `metastore.tables.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` |
| `metastore.tables.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` |
| `metastore.tables.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/metastore.viewer`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataViewer` (+1 service agent role) |
| `metastore.tables.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataViewer` |
| `metastore.tables.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/metastore.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner`, `roles/metastore.metadataViewer` |
| `metastore.tables.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/metastore.metadataOwner` (+1 service agent role) |
| `metastore.tables.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/metastore.metadataEditor`, `roles/metastore.metadataOwner` (+1 service agent role) |

## Notes

- Roles and permissions of the `metastore` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/metastore (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
