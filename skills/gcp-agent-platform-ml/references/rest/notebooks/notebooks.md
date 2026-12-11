---
source:
  - https://notebooks.googleapis.com/$discovery/rest?version=v2
  - https://notebooks.googleapis.com/$discovery/rest?version=v1
---

# Notebooks API REST API (notebooks)

## Signature / Usage

Base URL: `https://notebooks.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `notebooks.projects.locations.environments.create`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+parent}/environments`
- Creates a new Environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Environment`; Response: `Operation`

### `notebooks.projects.locations.environments.delete`

- Versions: v1
- `DELETE https://notebooks.googleapis.com/v1/{+name}`
- Deletes a single Environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.environments.get`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+name}`
- Gets details of a single Environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Environment`

### `notebooks.projects.locations.environments.list`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+parent}/environments`
- Lists environments in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListEnvironmentsResponse`

### `notebooks.projects.locations.executions.create`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+parent}/executions`
- Creates a new Execution in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Execution`; Response: `Operation`

### `notebooks.projects.locations.executions.delete`

- Versions: v1
- `DELETE https://notebooks.googleapis.com/v1/{+name}`
- Deletes execution
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.executions.get`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+name}`
- Gets details of executions
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Execution`

### `notebooks.projects.locations.executions.list`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+parent}/executions`
- Lists executions in a given project and location
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListExecutionsResponse`

### `notebooks.projects.locations.get`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Location`

### `notebooks.projects.locations.instances.checkAuthorization`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+name}:checkAuthorization`
- Initiated by Cloud Console for Oauth consent flow for Workbench Instances. Do not use this method directly. Design doc: (internal link)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `CheckAuthorizationRequest`; Response: `CheckAuthorizationResponse`

### `notebooks.projects.locations.instances.checkUpgradability`

- Versions: v2
- `GET https://notebooks.googleapis.com/v2/{+notebookInstance}:checkUpgradability`
- Checks whether a notebook instance is upgradable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `CheckInstanceUpgradabilityResponse`

### `notebooks.projects.locations.instances.create`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+parent}/instances`
- Creates a new Instance in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: [`Instance` (v2)](../../rest-schemas/notebooks/notebooks.md#instance), [`Instance` (v1)](../../rest-schemas/notebooks/notebooks.md#instance-v1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `acceleratorConfig`, `bootDiskSizeGb`, `bootDiskType`, `canIpForward`, `containerImage`, `customGpuDriverPath`, `dataDiskSizeGb`, `dataDiskType`, `diskEncryption`, `disks`, `installGpuDriver`, `instanceMigrationEligibility` and 17 more (v1 only); `disableProxyAccess`, `enableDeletionProtection`, `enableManagedEuc`, `enableThirdPartyIdentity`, `gceSetup`, `healthInfo`, `healthState`, `id`, `satisfiesPzi`, `satisfiesPzs`, `thirdPartyProxyUrl` (v2 only). Send only the fields of the version you call.

### `notebooks.projects.locations.instances.delete`

- Versions: v2, v1
- `DELETE https://notebooks.googleapis.com/v2/{+name}`
- Deletes a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.instances.diagnose`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:diagnose`
- Creates a Diagnostic File and runs Diagnostic Tool given an Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: [`DiagnoseInstanceRequest`](../../rest-schemas/notebooks/notebooks.md#diagnoseinstancerequest) (same fields in v2, v1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `notebooks.projects.locations.instances.generateAccessToken`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+name}:generateAccessToken`
- Called by VM to return an EUC for the instance owner. Do not use this method directly. Design doc: (internal link)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `GenerateAccessTokenRequest`; Response: `GenerateAccessTokenResponse`

### `notebooks.projects.locations.instances.get`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+name}`
- Gets details of a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: [`Instance` (v2)](../../rest-schemas/notebooks/notebooks.md#instance), [`Instance` (v1)](../../rest-schemas/notebooks/notebooks.md#instance-v1)

### `notebooks.projects.locations.instances.getConfig`

- Versions: v2
- `GET https://notebooks.googleapis.com/v2/{+name}/instances:getConfig`
- Returns various configuration parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Config`

### `notebooks.projects.locations.instances.getIamPolicy`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Policy`

### `notebooks.projects.locations.instances.getInstanceHealth`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+name}:getInstanceHealth`
- Checks whether a notebook instance is healthy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `GetInstanceHealthResponse`

### `notebooks.projects.locations.instances.isUpgradeable`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+notebookInstance}:isUpgradeable`
- Checks whether a notebook instance is upgradable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `IsInstanceUpgradeableResponse`

### `notebooks.projects.locations.instances.list`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+parent}/instances`
- Lists instances in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: [`ListInstancesResponse`](../../rest-schemas/notebooks/notebooks.md#listinstancesresponse) (same fields in v2, v1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `notebooks.projects.locations.instances.migrate`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:migrate`
- Migrates an existing User-Managed Notebook to Workbench Instances.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `MigrateInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.patch`

- Versions: v2
- `PATCH https://notebooks.googleapis.com/v2/{+name}`
- UpdateInstance updates an Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Instance`; Response: `Operation`

### `notebooks.projects.locations.instances.register`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+parent}/instances:register`
- Registers an existing legacy notebook instance to the Notebooks API server. Legacy instances are instances created with the legacy Compute Engine calls. They are not manageable by the Notebooks API out of the box. This call makes these instances manageable by the Notebooks API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `RegisterInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.report`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:report`
- Allows notebook instances to report their latest instance information to the Notebooks API server. The server will merge the reported information to the instance metadata store. Do not use this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ReportInstanceInfoRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.reportEvent`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:reportEvent`
- Reports and processes an instance event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ReportInstanceEventRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.reportInfoSystem`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+name}:reportInfoSystem`
- Allows notebook instances to report their latest instance information to the Notebooks API server. The server will merge the reported information to the instance metadata store. Do not use this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ReportInstanceInfoSystemRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.reset`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:reset`
- Resets a notebook instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ResetInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.resizeDisk`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+notebookInstance}:resizeDisk`
- Resize a notebook instance disk to a higher capacity.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ResizeDiskRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.restore`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+name}:restore`
- RestoreInstance restores an Instance from a BackupSource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `RestoreInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.rollback`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:rollback`
- Rollbacks a notebook instance to the previous version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: [`RollbackInstanceRequest` (v2)](../../rest-schemas/notebooks/notebooks.md#rollbackinstancerequest), [`RollbackInstanceRequest` (v1)](../../rest-schemas/notebooks/notebooks.md#rollbackinstancerequest-v1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `revisionId` (v2 only). Send only the fields of the version you call.

### `notebooks.projects.locations.instances.setAccelerator`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:setAccelerator`
- Updates the guest accelerators of a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SetInstanceAcceleratorRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.setIamPolicy`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `notebooks.projects.locations.instances.setLabels`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:setLabels`
- Replaces all the labels of an Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SetInstanceLabelsRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.setMachineType`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:setMachineType`
- Updates the machine type of a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SetInstanceMachineTypeRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.start`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:start`
- Starts a notebook instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `StartInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.stop`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:stop`
- Stops a notebook instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `StopInstanceRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.testIamPermissions`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `notebooks.projects.locations.instances.updateConfig`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:updateConfig`
- Update Notebook Instance configurations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpdateInstanceConfigRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.updateMetadataItems`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:updateMetadataItems`
- Add/update metadata items for an instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpdateInstanceMetadataItemsRequest`; Response: `UpdateInstanceMetadataItemsResponse`

### `notebooks.projects.locations.instances.updateShieldedInstanceConfig`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}:updateShieldedInstanceConfig`
- Updates the Shielded instance configuration of a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpdateShieldedInstanceConfigRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.upgrade`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:upgrade`
- Upgrades a notebook instance to the latest version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: [`UpgradeInstanceRequest` (v2)](../../rest-schemas/notebooks/notebooks.md#upgradeinstancerequest), [`UpgradeInstanceRequest` (v1)](../../rest-schemas/notebooks/notebooks.md#upgradeinstancerequest-v1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `type` (v1 only); `imageFamily` (v2 only). Send only the fields of the version you call.

### `notebooks.projects.locations.instances.upgradeInternal`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:upgradeInternal`
- Allows notebook instances to call this endpoint to upgrade themselves. Do not use this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpgradeInstanceInternalRequest`; Response: `Operation`

### `notebooks.projects.locations.instances.upgradeSystem`

- Versions: v2
- `POST https://notebooks.googleapis.com/v2/{+name}:upgradeSystem`
- Allows notebook instances to upgrade themselves. Do not use this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpgradeInstanceSystemRequest`; Response: `Operation`

### `notebooks.projects.locations.list`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListLocationsResponse`

### `notebooks.projects.locations.operations.cancel`

- Versions: v2, v1
- `POST https://notebooks.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `CancelOperationRequest`; Response: `Empty`

### `notebooks.projects.locations.operations.delete`

- Versions: v2, v1
- `DELETE https://notebooks.googleapis.com/v2/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Empty`

### `notebooks.projects.locations.operations.get`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.operations.list`

- Versions: v2, v1
- `GET https://notebooks.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListOperationsResponse`

### `notebooks.projects.locations.runtimes.create`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+parent}/runtimes`
- Creates a new Runtime in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Runtime`; Response: `Operation`

### `notebooks.projects.locations.runtimes.delete`

- Versions: v1
- `DELETE https://notebooks.googleapis.com/v1/{+name}`
- Deletes a single Runtime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.runtimes.diagnose`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:diagnose`
- Creates a Diagnostic File and runs Diagnostic Tool given a Runtime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `DiagnoseRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.get`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+name}`
- Gets details of a single Runtime. The location must be a regional endpoint rather than zonal.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Runtime`

### `notebooks.projects.locations.runtimes.getIamPolicy`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Policy`

### `notebooks.projects.locations.runtimes.list`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+parent}/runtimes`
- Lists Runtimes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListRuntimesResponse`

### `notebooks.projects.locations.runtimes.migrate`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:migrate`
- Migrate an existing Runtime to a new Workbench Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `MigrateRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.patch`

- Versions: v1
- `PATCH https://notebooks.googleapis.com/v1/{+name}`
- Update Notebook Runtime configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Runtime`; Response: `Operation`

### `notebooks.projects.locations.runtimes.refreshRuntimeTokenInternal`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:refreshRuntimeTokenInternal`
- Gets an access token for the consumer service account that the customer attached to the runtime. Only accessible from the tenant instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `RefreshRuntimeTokenInternalRequest`; Response: `RefreshRuntimeTokenInternalResponse`

### `notebooks.projects.locations.runtimes.reportEvent`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:reportEvent`
- Reports and processes a runtime event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ReportRuntimeEventRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.reset`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:reset`
- Resets a Managed Notebook Runtime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `ResetRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.setIamPolicy`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `notebooks.projects.locations.runtimes.start`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:start`
- Starts a Managed Notebook Runtime. Perform "Start" on GPU instances; "Resume" on CPU instances See: https://cloud.google.com/compute/docs/instances/stop-start-instance https://cloud.google.com/compute/docs/instances/suspend-resume-instance
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `StartRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.stop`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:stop`
- Stops a Managed Notebook Runtime. Perform "Stop" on GPU instances; "Suspend" on CPU instances See: https://cloud.google.com/compute/docs/instances/stop-start-instance https://cloud.google.com/compute/docs/instances/suspend-resume-instance
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `StopRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.switch`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:switch`
- Switch a Managed Notebook Runtime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `SwitchRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.runtimes.testIamPermissions`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `notebooks.projects.locations.runtimes.upgrade`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:upgrade`
- Upgrades a Managed Notebook Runtime to the latest version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `UpgradeRuntimeRequest`; Response: `Operation`

### `notebooks.projects.locations.schedules.create`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+parent}/schedules`
- Creates a new Scheduled Notebook in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `Schedule`; Response: `Operation`

### `notebooks.projects.locations.schedules.delete`

- Versions: v1
- `DELETE https://notebooks.googleapis.com/v1/{+name}`
- Deletes schedule and all underlying jobs
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Operation`

### `notebooks.projects.locations.schedules.get`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+name}`
- Gets details of schedule
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `Schedule`

### `notebooks.projects.locations.schedules.list`

- Versions: v1
- `GET https://notebooks.googleapis.com/v1/{+parent}/schedules`
- Lists schedules in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: —; Response: `ListSchedulesResponse`

### `notebooks.projects.locations.schedules.trigger`

- Versions: v1
- `POST https://notebooks.googleapis.com/v1/{+name}:trigger`
- Triggers execution of an existing schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/notebooks`
- Request: `TriggerScheduleRequest`; Response: `Operation`

### Example request

Generated from the Discovery entry of `notebooks.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: notebooks.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `notebooks.projects.locations.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}` |
| `environmentId` | query | string | yes | Required. User-defined unique ID of this environment. The `environment_id` must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes. The first character must be a lowercase letter and the last character cannot be a dash. |

### `notebooks.projects.locations.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/environments/{environment_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}`. |

### `notebooks.projects.locations.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/environments/{environment_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}`. |

### `notebooks.projects.locations.environments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Maximum return size of the list call. |
| `pageToken` | query | string | no | A previous returned page token that can be used to continue listing from the last result. In the REST JSON response the field is `nextPageToken` (`ListEnvironmentsResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.executions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `executionId` | query | string | yes | Required. User-defined unique ID of this execution. |

### `notebooks.projects.locations.executions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/executions/{execution_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/executions/{executionsId}`. |

### `notebooks.projects.locations.executions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/executions/{execution_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/executions/{executionsId}`. |

### `notebooks.projects.locations.executions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `filter` | query | string | no | Filter applied to resulting executions. Currently only supports filtering executions by a specified `schedule_id`. Format: `schedule_id=` |
| `orderBy` | query | string | no | Sort by field. |
| `pageSize` | query | integer (int32) | no | Maximum return size of the list call. |
| `pageToken` | query | string | no | A previous returned page token that can be used to continue listing from the last result. In the REST JSON response the field is `nextPageToken` (`ListExecutionsResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `notebooks.projects.locations.instances.checkAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Notebook Instance resource. Format: `projects/{project}/locations/{location}/instances/{instance}` |

### `notebooks.projects.locations.instances.checkUpgradability` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `notebookInstance` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `instanceId` | query | string | yes | Required. User-defined unique ID of this instance. |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |

### `notebooks.projects.locations.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |

### `notebooks.projects.locations.instances.diagnose` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.generateAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `notebooks.projects.locations.instances.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}` |

### `notebooks.projects.locations.instances.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `notebooks.projects.locations.instances.getInstanceHealth` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.isUpgradeable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `notebookInstance` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |
| `type` | query | string enum | no | Optional. The optional UpgradeType. Setting this field will search for additional compute images to upgrade this instance. Values: `UPGRADE_TYPE_UNSPECIFIED`, `UPGRADE_FRAMEWORK`, `UPGRADE_OS`, `UPGRADE_CUDA`, `UPGRADE_ALL`. |

### `notebooks.projects.locations.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the instance. Formats: - `projects/{project_id}/locations/{location}` to list instances in a specific zone. - `projects/{project_id}/locations/-` to list instances in all locations. |
| `filter` | query | string | no | Optional. List filter. |
| `orderBy` | query | string | no | Optional. Sort results. Supported values are "name", "name desc" or "" (unsorted). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum return size of the list call. |
| `pageToken` | query | string | no | Optional. A previous returned page token that can be used to continue listing from the last result. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.instances.migrate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `notebooks.projects.locations.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The name of this notebook instance. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask used to update an instance. Updatable fields: \* `labels` \* `gce_setup.min_cpu_platform` \* `gce_setup.metadata` \* `gce_setup.machine_type` \* `gce_setup.accelerator_configs` \* `gce_setup.accelerator_configs.type` \* `gce_setup.accelerator_configs.core_count` \* `gce_setup.gpu_driver_config` \* `gce_setup.gpu_driver_config.enable_gpu_driver` \* `gce_setup.gpu_driver_config.custom_gpu_driver_path` \* `gce_setup.shielded_instance_config` \* `gce_setup.shielded_instance_config.enable_secure_boot` \* `gce_setup.shielded_instance_config.enable_vtpm` \* `gce_setup.shielded_instance_config.enable_integrity_monitoring` \* `gce_setup.reservation_affinity` \* `gce_setup.reservation_affinity.consume_reservation_type` \* `gce_setup.reservation_affinity.key` \* `gce_setup.reservation_affinity.values` \* `gce_setup.tags` \* `gce_setup.container_image` \* `gce_setup.container_image.repository` \* `gce_setup.container_image.tag` \* `gce_setup.disable_public_ip` \* `disable_proxy_access` Note: `gce_setup.disable_public_ip` and `disable_proxy_access` are one-way on update -- they can only be used to \*disable\* the feature (set the field to `true`). Requests that set either field back to `false` (re-enabling the external IP or proxy access) are rejected with `INVALID_ARGUMENT`. In the REST URL, send each path in lowerCamelCase: `gceSetup.minCpuPlatform`, `gceSetup.metadata`, `gceSetup.machineType`, `gceSetup.acceleratorConfigs`, `gceSetup.acceleratorConfigs.type`, `gceSetup.acceleratorConfigs.coreCount`, `gceSetup.gpuDriverConfig`, `gceSetup.gpuDriverConfig.enableGpuDriver`, `gceSetup.gpuDriverConfig.customGpuDriverPath`, `gceSetup.shieldedInstanceConfig`, `gceSetup.shieldedInstanceConfig.enableSecureBoot`, `gceSetup.shieldedInstanceConfig.enableVtpm`, `gceSetup.shieldedInstanceConfig.enableIntegrityMonitoring`, `gceSetup.reservationAffinity`, `gceSetup.reservationAffinity.consumeReservationType`, `gceSetup.reservationAffinity.key`, `gceSetup.reservationAffinity.values`, `gceSetup.tags`, `gceSetup.containerImage`, `gceSetup.containerImage.repository`, `gceSetup.containerImage.tag`, `gceSetup.disablePublicIp`, `disableProxyAccess` (see Notes). |

### `notebooks.projects.locations.instances.register` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |

### `notebooks.projects.locations.instances.report` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.reportEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `notebooks.projects.locations.instances.reportInfoSystem` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.reset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.resizeDisk` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `notebookInstance` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.setAccelerator` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `notebooks.projects.locations.instances.setLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.setMachineType` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `notebooks.projects.locations.instances.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.updateMetadataItems` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.updateShieldedInstanceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.upgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.upgradeInternal` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.instances.upgradeSystem` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |

### `notebooks.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `notebooks.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `notebooks.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `notebooks.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `notebooks.projects.locations.runtimes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `requestId` | query | string | no | Idempotent request UUID. |
| `runtimeId` | query | string | yes | Required. User-defined unique ID of this Runtime. |

### `notebooks.projects.locations.runtimes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |
| `requestId` | query | string | no | Idempotent request UUID. |

### `notebooks.projects.locations.runtimes.diagnose` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtimes_id}` |

### `notebooks.projects.locations.runtimes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |

### `notebooks.projects.locations.runtimes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `notebooks.projects.locations.runtimes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `filter` | query | string | no | Optional. List filter. |
| `orderBy` | query | string | no | Optional. Sort results. Supported values are "name", "name desc" or "" (unsorted). |
| `pageSize` | query | integer (int32) | no | Maximum return size of the list call. |
| `pageToken` | query | string | no | A previous returned page token that can be used to continue listing from the last result. In the REST JSON response the field is `nextPageToken` (`ListRuntimesResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.runtimes.migrate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |

### `notebooks.projects.locations.runtimes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the runtime. Format: `projects/{project}/locations/{location}/runtimes/{runtimeId}` |
| `requestId` | query | string | no | Idempotent request UUID. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to `Runtime`, of the field to update. For example, to change the software configuration kernels, the `update_mask` parameter would be specified as `software_config.kernels`, and the `PATCH` request body would specify the new value, as follows: { "software_config":{ "kernels": \[{ 'repository': 'gcr.io/deeplearning-platform-release/pytorch-gpu', 'tag': 'latest' }\], } } Currently, only the following fields can be updated: - `software_config.kernels` - `software_config.post_startup_script` - `software_config.custom_gpu_driver_path` - `software_config.idle_shutdown` - `software_config.idle_shutdown_timeout` - `software_config.disable_terminal` - `labels` In the REST URL, send each path in lowerCamelCase: `softwareConfig.kernels`, `softwareConfig.postStartupScript`, `softwareConfig.customGpuDriverPath`, `softwareConfig.idleShutdown`, `softwareConfig.idleShutdownTimeout`, `softwareConfig.disableTerminal` (see Notes). |

### `notebooks.projects.locations.runtimes.refreshRuntimeTokenInternal` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.runtimes.reportEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |

### `notebooks.projects.locations.runtimes.reset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.runtimes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |

### `notebooks.projects.locations.runtimes.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.runtimes.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.runtimes.switch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.runtimes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimes/{runtimesId}`. |

### `notebooks.projects.locations.runtimes.upgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/runtimes/{runtime_id}` |

### `notebooks.projects.locations.schedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `scheduleId` | query | string | yes | Required. User-defined unique ID of this schedule. |

### `notebooks.projects.locations.schedules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/schedules/{schedule_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `notebooks.projects.locations.schedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `projects/{project_id}/locations/{location}/schedules/{schedule_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `notebooks.projects.locations.schedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}` |
| `filter` | query | string | no | Filter applied to resulting schedules. |
| `orderBy` | query | string | no | Field to order results by. |
| `pageSize` | query | integer (int32) | no | Maximum return size of the list call. |
| `pageToken` | query | string | no | A previous returned page token that can be used to continue listing from the last result. In the REST JSON response the field is `nextPageToken` (`ListSchedulesResponse`); pass its value as `pageToken`. |

### `notebooks.projects.locations.schedules.trigger` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `parent=projects/{project_id}/locations/{location}/schedules/{schedule_id}` |

## Notes

- Generated from the Discovery document(s) v2, v1 of `notebooks` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/notebooks.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261006) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/notebooks.v2.json, v1 (revision 20260812) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/notebooks.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/notebooks/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `notebooks.projects.locations.environments.list` is "Lists environments in a project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `notebooks.projects.locations.instances.patch`, `name` in `notebooks.projects.locations.runtimes.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. In the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances."; the v2 `instances` methods (Workbench instances; a method whose `Versions` line lists v2 shows the v2 URL) continue. The Discovery documents do not say which product the other v1 resources belong to.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Source: https://notebooks.googleapis.com/$discovery/rest?version=v2, https://notebooks.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
