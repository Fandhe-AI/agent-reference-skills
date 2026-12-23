---
source:
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1
---

# VM Migration API REST API (vmmigration)

## Signature / Usage

Base URL: `https://vmmigration.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `vmmigration.projects.locations.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `vmmigration.projects.locations.groups.addGroupMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+group}:addGroupMigration`
- Adds a MigratingVm to a Group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AddGroupMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.groups.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/groups`
- Creates a new Group in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Group`; Response: `Operation`

### `vmmigration.projects.locations.groups.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single Group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.groups.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single Group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Group`

### `vmmigration.projects.locations.groups.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/groups`
- Lists Groups in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGroupsResponse`

### `vmmigration.projects.locations.groups.patch`

- Versions: v1, v1alpha1
- `PATCH https://vmmigration.googleapis.com/v1/{+name}`
- Updates the parameters of a single Group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Group`; Response: `Operation`

### `vmmigration.projects.locations.groups.removeGroupMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+group}:removeGroupMigration`
- Removes a MigratingVm from a Group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RemoveGroupMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.imageImports.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/imageImports`
- Creates a new ImageImport in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ImageImport`; Response: `Operation`

### `vmmigration.projects.locations.imageImports.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single ImageImport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.imageImports.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single ImageImport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ImageImport`

### `vmmigration.projects.locations.imageImports.imageImportJobs.cancel`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:cancel`
- Initiates the cancellation of a running ImageImportJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelImageImportJobRequest`; Response: `Operation`

### `vmmigration.projects.locations.imageImports.imageImportJobs.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single ImageImportJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ImageImportJob`

### `vmmigration.projects.locations.imageImports.imageImportJobs.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/imageImportJobs`
- Lists ImageImportJobs in the parent `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListImageImportJobsResponse`

### `vmmigration.projects.locations.imageImports.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/imageImports`
- Lists ImageImports in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListImageImportsResponse`

### `vmmigration.projects.locations.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `vmmigration.projects.locations.operations.cancel`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `vmmigration.projects.locations.operations.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `vmmigration.projects.locations.operations.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.operations.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `vmmigration.projects.locations.sources.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/sources`
- Creates a new Source in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Source` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#source), [`Source` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#source-v1alpha1); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `error` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `vmmigration.projects.locations.sources.datacenterConnectors.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/datacenterConnectors`
- Creates a new DatacenterConnector in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DatacenterConnector`; Response: `Operation`

### `vmmigration.projects.locations.sources.datacenterConnectors.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single DatacenterConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.sources.datacenterConnectors.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single DatacenterConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DatacenterConnector`

### `vmmigration.projects.locations.sources.datacenterConnectors.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/datacenterConnectors`
- Lists DatacenterConnectors in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDatacenterConnectorsResponse`

### `vmmigration.projects.locations.sources.datacenterConnectors.upgradeAppliance`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+datacenterConnector}:upgradeAppliance`
- Upgrades the appliance relate to this DatacenterConnector to the in-place updateable version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpgradeApplianceRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.sources.diskMigrationJobs.cancel`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:cancel`
- Cancels the disk migration job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelDiskMigrationJobRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.diskMigrationJobs.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/diskMigrationJobs`
- Creates a new disk migration job in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DiskMigrationJob`; Response: `Operation`

### `vmmigration.projects.locations.sources.diskMigrationJobs.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single DiskMigrationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.sources.diskMigrationJobs.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single DiskMigrationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DiskMigrationJob`

### `vmmigration.projects.locations.sources.diskMigrationJobs.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/diskMigrationJobs`
- Lists DiskMigrationJobs in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDiskMigrationJobsResponse`

### `vmmigration.projects.locations.sources.diskMigrationJobs.patch`

- Versions: v1, v1alpha1
- `PATCH https://vmmigration.googleapis.com/v1/{+name}`
- Updates the parameters of a single DiskMigrationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DiskMigrationJob`; Response: `Operation`

### `vmmigration.projects.locations.sources.diskMigrationJobs.run`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:run`
- Runs the disk migration job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunDiskMigrationJobRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.fetchInventory`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+source}:fetchInventory`
- List remote source's inventory of VMs. The remote source is the onprem vCenter (remote in the sense it's not in Compute Engine). The inventory describes the list of existing VMs in that source. Note that this operation lists the VMs on the remote source, as opposed to listing the MigratingVms resources in the vmmigration service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`FetchInventoryResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#fetchinventoryresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.fetchStorageInventory`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+source}:fetchStorageInventory`
- List remote source's inventory of storage resources. The remote source is another cloud vendor (e.g. AWS, Azure). The inventory describes the list of existing storage resources in that source. Note that this operation lists the resources on the remote source, as opposed to listing the MigratingVms resources in the vmmigration service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchStorageInventoryResponse`

### `vmmigration.projects.locations.sources.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Source` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#source), [`Source` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#source-v1alpha1)

### `vmmigration.projects.locations.sources.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/sources`
- Lists Sources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSourcesResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listsourcesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.cancel`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:cancel`
- Initiates the cancellation of a running clone job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelCloneJobRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/cloneJobs`
- Initiates a Clone of a specific migrating VM.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`CloneJob` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#clonejob), [`CloneJob` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#clonejob-v1alpha1); Response: `Operation`
- Output-only response fields that not every version has (Discovery documents): `computeEngineVmDetails`, `targetDetails` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send them in a request body).

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single CloneJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`CloneJob` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#clonejob), [`CloneJob` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#clonejob-v1alpha1)

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/cloneJobs`
- Lists the CloneJobs of a migrating VM. Only 25 most recent CloneJobs are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListCloneJobsResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listclonejobsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.migratingVms.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/migratingVms`
- Creates a new MigratingVm in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`MigratingVm` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm), [`MigratingVm` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `computeEngineVmDefaults`, `targetDefaults` (v1alpha1 only). Send only the fields of the version you call.

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.cancel`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+name}:cancel`
- Initiates the cancellation of a running cutover job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelCutoverJobRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/cutoverJobs`
- Initiates a Cutover of a specific migrating VM. The returned LRO is completed when the cutover job resource is created and the job is initiated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`CutoverJob` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#cutoverjob), [`CutoverJob` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#cutoverjob-v1alpha1); Response: `Operation`
- Output-only response fields that not every version has (Discovery documents): `computeEngineVmDetails`, `progress`, `targetDetails` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send them in a request body).

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single CutoverJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`CutoverJob` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#cutoverjob), [`CutoverJob` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#cutoverjob-v1alpha1)

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/cutoverJobs`
- Lists the CutoverJobs of a migrating VM. Only 25 most recent CutoverJobs are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListCutoverJobsResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listcutoverjobsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.migratingVms.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single MigratingVm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.extendMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+migratingVm}:extendMigration`
- Extend the migrating VM time to live.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExtendMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.finalizeMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+migratingVm}:finalizeMigration`
- Marks a migration as completed, deleting migration resources that are no longer being used. Only applicable after cutover is done.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `FinalizeMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single MigratingVm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`MigratingVm` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm), [`MigratingVm` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm-v1alpha1)

### `vmmigration.projects.locations.sources.migratingVms.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/migratingVms`
- Lists MigratingVms in a given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListMigratingVmsResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listmigratingvmsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.migratingVms.patch`

- Versions: v1, v1alpha1
- `PATCH https://vmmigration.googleapis.com/v1/{+name}`
- Updates the parameters of a single MigratingVm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`MigratingVm` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm), [`MigratingVm` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#migratingvm-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `computeEngineVmDefaults`, `targetDefaults` (v1alpha1 only). Send only the fields of the version you call.

### `vmmigration.projects.locations.sources.migratingVms.pauseMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+migratingVm}:pauseMigration`
- Pauses a migration for a VM. If cycle tasks are running they will be cancelled, preserving source task data. Further replication cycles will not be triggered while the VM is paused.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PauseMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.replicationCycles.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single ReplicationCycle.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ReplicationCycle` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#replicationcycle), [`ReplicationCycle` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#replicationcycle-v1alpha1)

### `vmmigration.projects.locations.sources.migratingVms.replicationCycles.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/replicationCycles`
- Lists ReplicationCycles in a given MigratingVM.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListReplicationCyclesResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listreplicationcyclesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.sources.migratingVms.resumeMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+migratingVm}:resumeMigration`
- Resumes a migration for a VM. When called on a paused migration, will start the process of uploading data and creating snapshots; when called on a completed cut-over migration, will update the migration to active state and start the process of uploading data and creating snapshots.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResumeMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.migratingVms.startMigration`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+migratingVm}:startMigration`
- Starts migration for a VM. Starts the process of uploading data and creating snapshots, in replication cycles scheduled by the policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StartMigrationRequest`; Response: `Operation`

### `vmmigration.projects.locations.sources.patch`

- Versions: v1, v1alpha1
- `PATCH https://vmmigration.googleapis.com/v1/{+name}`
- Updates the parameters of a single Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Source` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#source), [`Source` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#source-v1alpha1); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `error` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `vmmigration.projects.locations.sources.utilizationReports.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/utilizationReports`
- Creates a new UtilizationReport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`UtilizationReport` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#utilizationreport), [`UtilizationReport` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#utilizationreport-v1alpha1); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `vmsCount` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `vmmigration.projects.locations.sources.utilizationReports.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single Utilization Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.sources.utilizationReports.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets a single Utilization Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`UtilizationReport` (v1)](../../rest-schemas/vmmigration/vmmigration-1.md#utilizationreport), [`UtilizationReport` (v1alpha1)](../../rest-schemas/vmmigration/vmmigration-1.md#utilizationreport-v1alpha1)

### `vmmigration.projects.locations.sources.utilizationReports.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/utilizationReports`
- Lists Utilization Reports of the given Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListUtilizationReportsResponse`](../../rest-schemas/vmmigration/vmmigration-1.md#listutilizationreportsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vmmigration.projects.locations.targetProjects.create`

- Versions: v1, v1alpha1
- `POST https://vmmigration.googleapis.com/v1/{+parent}/targetProjects`
- Creates a new TargetProject in a given project. NOTE: TargetProject is a global resource; hence the only supported value for location is `global`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TargetProject`; Response: `Operation`

### `vmmigration.projects.locations.targetProjects.delete`

- Versions: v1, v1alpha1
- `DELETE https://vmmigration.googleapis.com/v1/{+name}`
- Deletes a single TargetProject. NOTE: TargetProject is a global resource; hence the only supported value for location is `global`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmmigration.projects.locations.targetProjects.get`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+name}`
- Gets details of a single TargetProject. NOTE: TargetProject is a global resource; hence the only supported value for location is `global`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TargetProject`

### `vmmigration.projects.locations.targetProjects.list`

- Versions: v1, v1alpha1
- `GET https://vmmigration.googleapis.com/v1/{+parent}/targetProjects`
- Lists TargetProjects in a given project. NOTE: TargetProject is a global resource; hence the only supported value for location is `global`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTargetProjectsResponse`

### `vmmigration.projects.locations.targetProjects.patch`

- Versions: v1, v1alpha1
- `PATCH https://vmmigration.googleapis.com/v1/{+name}`
- Updates the parameters of a single TargetProject. NOTE: TargetProject is a global resource; hence the only supported value for location is `global`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TargetProject`; Response: `Operation`

### Example request

Generated from the Discovery entry of `vmmigration.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: vmmigration.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `vmmigration.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vmmigration.projects.locations.groups.addGroupMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `group` | path | string | yes | Required. The full path name of the Group to add to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `vmmigration.projects.locations.groups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Group's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `groupId` | query | string | yes | Required. The group identifier. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.groups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Group name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The group name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `vmmigration.projects.locations.groups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of groups. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of groups to return. The service may return fewer than this value. If unspecified, at most 500 groups will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListGroups` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListGroupsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.groups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The Group name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Group resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmmigration.projects.locations.groups.removeGroupMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `group` | path | string | yes | Required. The name of the Group. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `vmmigration.projects.locations.imageImports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The ImageImport's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `imageImportId` | query | string | yes | Required. The image import identifier. This value maximum length is 63 characters, and valid characters are /\[a-z\]\[0-9\]-/ (restored from the source proto; see Notes). It must start with an english letter and must not end with a hyphen. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.imageImports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The ImageImport name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and t he request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.imageImports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The ImageImport name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}`. |

### `vmmigration.projects.locations.imageImports.imageImportJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The image import job id. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}/imageImportJobs/{imageImportJobsId}`. |

### `vmmigration.projects.locations.imageImports.imageImportJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The ImageImportJob name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}/imageImportJobs/{imageImportJobsId}`. |

### `vmmigration.projects.locations.imageImports.imageImportJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of targets. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/imageImports/{imageImportsId}`. |
| `filter` | query | string | no | Optional. The filter request (according to AIP-160). |
| `orderBy` | query | string | no | Optional. The order by fields for the result (according to AIP-132). Currently ordering is only possible by "name" field. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of targets to return. The service may return fewer than this value. If unspecified, at most 500 targets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListImageImportJobs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListImageImportJobs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListImageImportJobsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.imageImports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of targets. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter request (according to AIP-160). |
| `orderBy` | query | string | no | Optional. The order by fields for the result (according to AIP-132). Currently ordering is only possible by "name" field. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of targets to return. The service may return fewer than this value. If unspecified, at most 500 targets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListImageImports` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListImageImports` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListImageImportsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vmmigration.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vmmigration.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vmmigration.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `vmmigration.projects.locations.sources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Source's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `sourceId` | query | string | yes | Required. The source identifier. |

### `vmmigration.projects.locations.sources.datacenterConnectors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The DatacenterConnector's parent. Required. The Source in where the new DatacenterConnector will be created. For example: `projects/my-project/locations/us-central1/sources/my-source` |
| `datacenterConnectorId` | query | string | yes | Required. The datacenterConnector identifier. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.datacenterConnectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The DatacenterConnector name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/datacenterConnectors/{datacenterConnectorsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.datacenterConnectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DatacenterConnector. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/datacenterConnectors/{datacenterConnectorsId}`. |

### `vmmigration.projects.locations.sources.datacenterConnectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of connectors. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of connectors to return. The service may return fewer than this value. If unspecified, at most 500 sources will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListDatacenterConnectors` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDatacenterConnectors` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDatacenterConnectorsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.datacenterConnectors.upgradeAppliance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datacenterConnector` | path | string | yes | Required. The DatacenterConnector name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/datacenterConnectors/{datacenterConnectorsId}`. |

### `vmmigration.projects.locations.sources.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Source name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.diskMigrationJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiskMigrationJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs/{diskMigrationJobsId}`. |

### `vmmigration.projects.locations.sources.diskMigrationJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The DiskMigrationJob's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `diskMigrationJobId` | query | string | yes | Required. The DiskMigrationJob identifier. The maximum length of this value is 63 characters. Valid characters are lower case Latin letters, digits and hyphen. It must start with a Latin letter and must not end with a hyphen. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request timed out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.diskMigrationJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiskMigrationJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs/{diskMigrationJobsId}`. |

### `vmmigration.projects.locations.sources.diskMigrationJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiskMigrationJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs/{diskMigrationJobsId}`. |

### `vmmigration.projects.locations.sources.diskMigrationJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of DiskMigrationJobs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `filter` | query | string | no | Optional. The filter request (according to AIP-160). |
| `orderBy` | query | string | no | Optional. Ordering of the result list. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of disk migration jobs to return. The service may return fewer than this value. If unspecified, at most 500 disk migration jobs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDiskMigrationJobs` call. Provide this to retrieve the subsequent page. When paginating, all parameters provided to `ListDiskMigrationJobs` except `page_size` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDiskMigrationJobsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `vmmigration.projects.locations.sources.diskMigrationJobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The identifier of the DiskMigrationJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs/{diskMigrationJobsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request timed out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the DiskMigrationJob resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask, then a mask equivalent to all fields that are populated (have a non-empty value), will be implied. |

### `vmmigration.projects.locations.sources.diskMigrationJobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiskMigrationJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/diskMigrationJobs/{diskMigrationJobsId}`. |

### `vmmigration.projects.locations.sources.fetchInventory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `source` | path | string | yes | Required. The name of the Source. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `forceRefresh` | query | boolean | no | If this flag is set to true, the source will be queried instead of using cached results. Using this flag will make the call slower. |
| `pageSize` | query | integer (int32) | no | The maximum number of VMs to return. The service may return fewer than this value. For AWS source: If unspecified, at most 500 VMs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. For VMWare source: If unspecified, all VMs will be returned. There is no limit for maximum value. |
| `pageToken` | query | string | no | A page token, received from a previous `FetchInventory` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `FetchInventory` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`FetchInventoryResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.fetchStorageInventory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `source` | path | string | yes | Required. The name of the Source. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `forceRefresh` | query | boolean | no | Optional. If this flag is set to true, the source will be queried instead of using cached results. Using this flag will make the call slower. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of VMs to return. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `FetchStorageInventory` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `FetchStorageInventory` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`FetchStorageInventoryResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | yes | Required. The type of the storage inventory to fetch. Values: `STORAGE_TYPE_UNSPECIFIED`, `DISKS`, `SNAPSHOTS`. |

### `vmmigration.projects.locations.sources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Source name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |

### `vmmigration.projects.locations.sources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of sources. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of sources to return. The service may return fewer than this value. If unspecified, at most 500 sources will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListSources` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSources` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListSourcesResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The clone job id Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}/cloneJobs/{cloneJobsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Clone's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `cloneJobId` | query | string | yes | Required. The clone job identifier. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CloneJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}/cloneJobs/{cloneJobsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.cloneJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of source VMs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of clone jobs to return. The service may return fewer than this value. If unspecified, at most 500 clone jobs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListCloneJobs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListCloneJobs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListCloneJobsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.migratingVms.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The MigratingVm's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `migratingVmId` | query | string | yes | Required. The migratingVm identifier. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The cutover job id Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}/cutoverJobs/{cutoverJobsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Cutover's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `cutoverJobId` | query | string | yes | Required. The cutover job identifier. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CutoverJob. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}/cutoverJobs/{cutoverJobsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.cutoverJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of migrating VMs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of cutover jobs to return. The service may return fewer than this value. If unspecified, at most 500 cutover jobs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListCutoverJobs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListCutoverJobs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListCutoverJobsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.migratingVms.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.extendMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `migratingVm` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.finalizeMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `migratingVm` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `view` | query | string enum | no | Optional. The level of details of the migrating VM. Values: `MIGRATING_VM_VIEW_UNSPECIFIED`, `MIGRATING_VM_VIEW_BASIC`, `MIGRATING_VM_VIEW_FULL`. |

### `vmmigration.projects.locations.sources.migratingVms.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of MigratingVms. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of migrating VMs to return. The service may return fewer than this value. If unspecified, at most 500 migrating VMs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListMigratingVms` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMigratingVms` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListMigratingVmsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The level of details of each migrating VM. Values: `MIGRATING_VM_VIEW_UNSPECIFIED`, `MIGRATING_VM_VIEW_BASIC`, `MIGRATING_VM_VIEW_FULL`. |

### `vmmigration.projects.locations.sources.migratingVms.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The identifier of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the MigratingVm resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmmigration.projects.locations.sources.migratingVms.pauseMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `migratingVm` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.replicationCycles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReplicationCycle. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}/replicationCycles/{replicationCyclesId}`. |

### `vmmigration.projects.locations.sources.migratingVms.replicationCycles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ReplicationCycles. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of replication cycles to return. The service may return fewer than this value. If unspecified, at most 100 migrating VMs will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListReplicationCycles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListReplicationCycles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListReplicationCyclesResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.sources.migratingVms.resumeMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `migratingVm` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.migratingVms.startMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `migratingVm` | path | string | yes | Required. The name of the MigratingVm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/migratingVms/{migratingVmsId}`. |

### `vmmigration.projects.locations.sources.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The Source name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Source resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmmigration.projects.locations.sources.utilizationReports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Utilization Report's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `utilizationReportId` | query | string | yes | Required. The ID to use for the report, which will become the final component of the reports's resource name. This value maximum length is 63 characters, and valid characters are /\[a-z\]\[0-9\]-/ (restored from the source proto; see Notes). It must start with an english letter and must not end with a hyphen. |

### `vmmigration.projects.locations.sources.utilizationReports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Utilization Report name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/utilizationReports/{utilizationReportsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.sources.utilizationReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Utilization Report name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/utilizationReports/{utilizationReportsId}`. |
| `view` | query | string enum | no | Optional. The level of details of the report. Defaults to FULL Values: `UTILIZATION_REPORT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. `UTILIZATION_REPORT_VIEW_UNSPECIFIED` defaults to `FULL`. |

### `vmmigration.projects.locations.sources.utilizationReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Utilization Reports parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of reports to return. The service may return fewer than this value. If unspecified, at most 500 reports will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListUtilizationReports` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListUtilizationReports` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListUtilizationReportsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The level of details of each report. Defaults to BASIC. Values: `UTILIZATION_REPORT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. `UTILIZATION_REPORT_VIEW_UNSPECIFIED` defaults to `FULL`. |

### `vmmigration.projects.locations.targetProjects.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The TargetProject's parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `targetProjectId` | query | string | yes | Required. The target_project identifier. |

### `vmmigration.projects.locations.targetProjects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The TargetProject name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/targetProjects/{targetProjectsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmmigration.projects.locations.targetProjects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The TargetProject name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/targetProjects/{targetProjectsId}`. |

### `vmmigration.projects.locations.targetProjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of targets. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter request. |
| `orderBy` | query | string | no | Optional. the order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of targets to return. The service may return fewer than this value. If unspecified, at most 500 targets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | yes | Required. A page token, received from a previous `ListTargets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTargets` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListTargetProjectsResponse`); pass its value as `pageToken`. |

### `vmmigration.projects.locations.targetProjects.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The name of the target project. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/targetProjects/{targetProjectsId}`. |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the TargetProject resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `vmmigration` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/vmmigration.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/vmmigration.v1.json, v1alpha1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/vmmigration.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/vmmigration/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `vmmigration.projects.locations.imageImports.create` is "Creates a new ImageImport in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `vmmigration.projects.locations.imageImports.imageImportJobs.list` is "Lists ImageImportJobs in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/imageImports/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `vmmigration.projects.locations.imageImports.list` is "Lists ImageImports in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `vmmigration.projects.locations.groups.patch`, `name` in `vmmigration.projects.locations.sources.diskMigrationJobs.patch`, `name` in `vmmigration.projects.locations.sources.migratingVms.patch`, `name` in `vmmigration.projects.locations.sources.patch`, `name` in `vmmigration.projects.locations.targetProjects.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Corrected from the source proto: the `imageImportId` description of `vmmigration.projects.locations.imageImports.create` and the `utilizationReportId` description of `vmmigration.projects.locations.sources.utilizationReports.create` read "valid characters are `/a-z-/`." in the Discovery document; the proto comments read "valid characters are `/[a-z][0-9]-/`." (`google/cloud/vmmigration/v1/vmmigration.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/vmmigration/v1/vmmigration.proto, commit `97f6460`, retrieved 2026-11-30; the v1alpha1 proto was not checked).
- Source: https://vmmigration.googleapis.com/$discovery/rest?version=v1, https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
