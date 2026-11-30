---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudmigration
---

# Migrate to Virtual Machines IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudmigration` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudmigration.*` namespace). Roles can also include permissions of other services (for example `compute.addresses.create` in `roles/cloudmigration.inframanager`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Velostrata Manager (`roles/cloudmigration.inframanager`)

- Launch stage: Beta
- Ability to create and manage Compute VMs to run Velostrata Infrastructure
- Permissions (86): `cloudmigration.velostrataendpoints.connect`, `compute.addresses.create`, `compute.addresses.createInternal`, `compute.addresses.delete`, `compute.addresses.deleteInternal`, `compute.addresses.get`, `compute.addresses.list`, `compute.addresses.setLabels`, `compute.addresses.use`, `compute.addresses.useInternal`, `compute.diskTypes.get`, `compute.diskTypes.list`, `compute.disks.create`, `compute.disks.createSnapshot`, `compute.disks.delete`, `compute.disks.get`, `compute.disks.list`, `compute.disks.setLabels`, `compute.disks.update`, `compute.disks.use`, `compute.disks.useReadOnly`, `compute.globalOperations.get`, `compute.images.get`, `compute.images.list`, `compute.images.useReadOnly`, `compute.instances.attachDisk`, `compute.instances.create`, `compute.instances.delete`, `compute.instances.detachDisk`, `compute.instances.get`, `compute.instances.getSerialPortOutput`, `compute.instances.list`, `compute.instances.reset`, `compute.instances.setDiskAutoDelete`, `compute.instances.setLabels`, `compute.instances.setMachineType`, `compute.instances.setMetadata`, `compute.instances.setMinCpuPlatform`, `compute.instances.setScheduling`, `compute.instances.setServiceAccount`, `compute.instances.setTags`, `compute.instances.start`, `compute.instances.startWithEncryptionKey`, `compute.instances.stop`, `compute.instances.update`, `compute.instances.updateNetworkInterface`, `compute.instances.updateShieldedInstanceConfig`, `compute.instances.use`, `compute.licenseCodes.get`, `compute.licenseCodes.list`, `compute.licenses.get`, `compute.licenses.list`, `compute.machineTypes.get`, `compute.machineTypes.list`, `compute.networks.get`, `compute.networks.list`, `compute.networks.use`, `compute.networks.useExternalIp`, `compute.nodeGroups.get`, `compute.nodeGroups.list`, `compute.nodeTemplates.list`, `compute.projects.get`, `compute.regionOperations.get`, `compute.regions.get`, `compute.regions.list`, `compute.snapshots.create`, `compute.snapshots.delete`, `compute.snapshots.get`, `compute.snapshots.setLabels`, `compute.snapshots.useReadOnly`, `compute.subnetworks.get`, `compute.subnetworks.list`, `compute.subnetworks.use`, `compute.subnetworks.useExternalIp`, `compute.zoneOperations.get`, `compute.zones.get`, `compute.zones.list`, `gkehub.endpoints.connect`, `iam.serviceAccounts.get`, `iam.serviceAccounts.list`, `resourcemanager.projects.get`, `storage.buckets.create`, `storage.buckets.delete`, `storage.buckets.get`, `storage.buckets.list`, `storage.buckets.update`

#### Velostrata Storage Access (`roles/cloudmigration.storageaccess`)

- Launch stage: Beta
- Ability to access migration storage
- Permissions (5): `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

#### Velostrata Manager Connection Agent (`roles/cloudmigration.velostrataconnect`)

- Launch stage: Beta
- Ability to set up connection between Velostrata Manager and Google
- Permissions (2): `cloudmigration.velostrataendpoints.connect`, `gkehub.endpoints.connect`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudmigration.inframanager
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudmigration.velostrataendpoints.connect` | `roles/admin`, `roles/owner`, `roles/cloudmigration.inframanager`, `roles/cloudmigration.velostrataconnect` |

## Notes

- Roles and permissions of the `cloudmigration` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudmigration (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
