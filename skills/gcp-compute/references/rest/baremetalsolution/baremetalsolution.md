---
source: https://baremetalsolution.googleapis.com/$discovery/rest?version=v2
---

# Bare Metal Solution API REST API (baremetalsolution)

## Signature / Usage

Base URL: `https://baremetalsolution.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `baremetalsolution.projects.locations.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `baremetalsolution.projects.locations.instances.detachLun`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+instance}:detachLun`
- Detach LUN from Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DetachLunRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.disableHyperthreading`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:disableHyperthreading`
- Perform disable hyperthreading operation on a single server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableHyperthreadingRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.disableInteractiveSerialConsole`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:disableInteractiveSerialConsole`
- Disable the interactive serial console feature on an instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableInteractiveSerialConsoleRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.enableHyperthreading`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:enableHyperthreading`
- Perform enable hyperthreading operation on a single server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableHyperthreadingRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.enableInteractiveSerialConsole`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:enableInteractiveSerialConsole`
- Enable the interactive serial console feature on an instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableInteractiveSerialConsoleRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details about a single server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Instance`

### `baremetalsolution.projects.locations.instances.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/instances`
- List servers in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInstancesResponse`

### `baremetalsolution.projects.locations.instances.loadAuthInfo`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}:loadAuthInfo`
- Load auth info for a server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LoadInstanceAuthInfoResponse`

### `baremetalsolution.projects.locations.instances.patch`

- Versions: v2
- `PATCH https://baremetalsolution.googleapis.com/v2/{+name}`
- Update details of a single server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Instance`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.reimage`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:reimage`
- Perform reimage operation on a single server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReimageInstanceRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.rename`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:rename`
- RenameInstance sets a new name for an instance. Use with caution, previous names become immediately invalidated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RenameInstanceRequest`; Response: `Instance`

### `baremetalsolution.projects.locations.instances.reset`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:reset`
- Perform an ungraceful, hard reset on a server. Equivalent to shutting the power off and then turning it back on.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetInstanceRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.start`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:start`
- Starts a server that was shutdown.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StartInstanceRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.instances.stop`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:stop`
- Stop a running server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StopInstanceRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `baremetalsolution.projects.locations.networks.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details of a single network.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Network`

### `baremetalsolution.projects.locations.networks.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/networks`
- List network in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworksResponse`

### `baremetalsolution.projects.locations.networks.listNetworkUsage`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+location}/networks:listNetworkUsage`
- List all Networks (and used IPs for each Network) in the vendor account associated with the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworkUsageResponse`

### `baremetalsolution.projects.locations.networks.patch`

- Versions: v2
- `PATCH https://baremetalsolution.googleapis.com/v2/{+name}`
- Update details of a single network.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Network`; Response: `Operation`

### `baremetalsolution.projects.locations.networks.rename`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:rename`
- RenameNetwork sets a new name for a network. Use with caution, previous names become immediately invalidated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RenameNetworkRequest`; Response: `Network`

### `baremetalsolution.projects.locations.nfsShares.create`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+parent}/nfsShares`
- Create an NFS share.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NfsShare`; Response: `Operation`

### `baremetalsolution.projects.locations.nfsShares.delete`

- Versions: v2
- `DELETE https://baremetalsolution.googleapis.com/v2/{+name}`
- Delete an NFS share. The underlying volume is automatically deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `baremetalsolution.projects.locations.nfsShares.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details of a single NFS share.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NfsShare`

### `baremetalsolution.projects.locations.nfsShares.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/nfsShares`
- List NFS shares.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNfsSharesResponse`

### `baremetalsolution.projects.locations.nfsShares.patch`

- Versions: v2
- `PATCH https://baremetalsolution.googleapis.com/v2/{+name}`
- Update details of a single NFS share.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NfsShare`; Response: `Operation`

### `baremetalsolution.projects.locations.nfsShares.rename`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:rename`
- RenameNfsShare sets a new name for an nfsshare. Use with caution, previous names become immediately invalidated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RenameNfsShareRequest`; Response: `NfsShare`

### `baremetalsolution.projects.locations.operations.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details about an operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `baremetalsolution.projects.locations.osImages.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details of a single OS image.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `OSImage`

### `baremetalsolution.projects.locations.osImages.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/osImages`
- Retrieves the list of OS images which are currently approved.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOSImagesResponse`

### `baremetalsolution.projects.locations.provisioningConfigs.create`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+parent}/provisioningConfigs`
- Create new ProvisioningConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ProvisioningConfig`; Response: `ProvisioningConfig`

### `baremetalsolution.projects.locations.provisioningConfigs.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get ProvisioningConfig by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ProvisioningConfig`

### `baremetalsolution.projects.locations.provisioningConfigs.patch`

- Versions: v2
- `PATCH https://baremetalsolution.googleapis.com/v2/{+name}`
- Update existing ProvisioningConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ProvisioningConfig`; Response: `ProvisioningConfig`

### `baremetalsolution.projects.locations.provisioningConfigs.submit`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+parent}/provisioningConfigs:submit`
- Submit a provisioning configuration for a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SubmitProvisioningConfigRequest`; Response: `SubmitProvisioningConfigResponse`

### `baremetalsolution.projects.locations.provisioningQuotas.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/provisioningQuotas`
- List the budget details to provision resources on a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListProvisioningQuotasResponse`

### `baremetalsolution.projects.locations.sshKeys.create`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+parent}/sshKeys`
- Register a public SSH key in the parent `projects/{projectsId}/locations/{locationsId}` for use with the interactive serial console feature. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SSHKey`; Response: `SSHKey`

### `baremetalsolution.projects.locations.sshKeys.delete`

- Versions: v2
- `DELETE https://baremetalsolution.googleapis.com/v2/{+name}`
- Deletes a public SSH key registered in the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `baremetalsolution.projects.locations.sshKeys.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/sshKeys`
- Lists the public SSH keys registered for the specified project. These SSH keys are used only for the interactive serial console feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSSHKeysResponse`

### `baremetalsolution.projects.locations.volumes.evict`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:evict`
- Skips volume's cooloff and deletes it now. Volume must be in cooloff state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvictVolumeRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.volumes.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details of a single storage volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Volume`

### `baremetalsolution.projects.locations.volumes.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/volumes`
- List storage volumes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVolumesResponse`

### `baremetalsolution.projects.locations.volumes.luns.evict`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:evict`
- Skips lun's cooloff and deletes it now. Lun must be in cooloff state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvictLunRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.volumes.luns.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Get details of a single storage logical unit number(LUN).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Lun`

### `baremetalsolution.projects.locations.volumes.luns.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/luns`
- List storage volume luns for given storage volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLunsResponse`

### `baremetalsolution.projects.locations.volumes.patch`

- Versions: v2
- `PATCH https://baremetalsolution.googleapis.com/v2/{+name}`
- Update details of a single storage volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Volume`; Response: `Operation`

### `baremetalsolution.projects.locations.volumes.rename`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+name}:rename`
- RenameVolume sets a new name for a volume. Use with caution, previous names become immediately invalidated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RenameVolumeRequest`; Response: `Volume`

### `baremetalsolution.projects.locations.volumes.resize`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+volume}:resize`
- Emergency Volume resize.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResizeVolumeRequest`; Response: `Operation`

### `baremetalsolution.projects.locations.volumes.snapshots.create`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+parent}/snapshots`
- Takes a snapshot of a boot volume. Returns INVALID_ARGUMENT if called for a non-boot volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VolumeSnapshot`; Response: `VolumeSnapshot`

### `baremetalsolution.projects.locations.volumes.snapshots.delete`

- Versions: v2
- `DELETE https://baremetalsolution.googleapis.com/v2/{+name}`
- Deletes a volume snapshot. Returns INVALID_ARGUMENT if called for a non-boot volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `baremetalsolution.projects.locations.volumes.snapshots.get`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+name}`
- Returns the specified snapshot resource. Returns INVALID_ARGUMENT if called for a non-boot volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VolumeSnapshot`

### `baremetalsolution.projects.locations.volumes.snapshots.list`

- Versions: v2
- `GET https://baremetalsolution.googleapis.com/v2/{+parent}/snapshots`
- Retrieves the list of snapshots for the specified volume. Returns a response with an empty list of snapshots if called for a non-boot volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVolumeSnapshotsResponse`

### `baremetalsolution.projects.locations.volumes.snapshots.restoreVolumeSnapshot`

- Versions: v2
- `POST https://baremetalsolution.googleapis.com/v2/{+volumeSnapshot}:restoreVolumeSnapshot`
- Uses the specified snapshot to restore its parent volume. Returns INVALID_ARGUMENT if called for a non-boot volume.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestoreVolumeSnapshotRequest`; Response: `Operation`

### Example request

Generated from the Discovery entry of `baremetalsolution.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: baremetalsolution.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `baremetalsolution.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `baremetalsolution.projects.locations.instances.detachLun` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `instance` | path | string | yes | Required. Name of the instance. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.disableHyperthreading` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the instance. Format: projects/{project}/locations/{location}/instances/{instance} |

### `baremetalsolution.projects.locations.instances.disableInteractiveSerialConsole` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.enableHyperthreading` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the instance. Format: projects/{project}/locations/{location}/instances/{instance} |

### `baremetalsolution.projects.locations.instances.enableInteractiveSerialConsole` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListInstancesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, the server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.instances.loadAuthInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the server. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of this `Instance`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/instances/{instance}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. The currently supported fields are: `labels` `hyperthreading_enabled` `os_image` `ssh_keys` `kms_key_version`. In the REST URL, send each path in lowerCamelCase: `hyperthreadingEnabled`, `osImage`, `sshKeys`, `kmsKeyVersion` (see Notes). |

### `baremetalsolution.projects.locations.instances.reimage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the instance. Format: projects/{project}/locations/{location}/instances/{instance} |

### `baremetalsolution.projects.locations.instances.rename` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the instance. Format: projects/{project}/locations/{location}/instances/{instance} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.reset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.instances.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `baremetalsolution.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.networks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networks/{networksId}`. |

### `baremetalsolution.projects.locations.networks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListNetworksRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListNetworksResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.networks.listNetworkUsage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. Parent value (project and location). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `baremetalsolution.projects.locations.networks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of this `Network`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/networks/{network}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networks/{networksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. The only currently supported fields are: `labels`, `reservations`, `vrf.vlan_attachments`. In the REST URL, send each path in lowerCamelCase: `vrf.vlanAttachments` (see Notes). |

### `baremetalsolution.projects.locations.networks.rename` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the network. Format: projects/{project}/locations/{location}/networks/{network} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networks/{networksId}`. |

### `baremetalsolution.projects.locations.nfsShares.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `baremetalsolution.projects.locations.nfsShares.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NFS share to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nfsShares/{nfsSharesId}`. |

### `baremetalsolution.projects.locations.nfsShares.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nfsShares/{nfsSharesId}`. |

### `baremetalsolution.projects.locations.nfsShares.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListNfsSharesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListNfsSharesResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.nfsShares.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of the NFS share. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nfsShares/{nfsSharesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. The only currently supported fields are: `labels` `allowed_clients`. In the REST URL, send each path in lowerCamelCase: `allowedClients` (see Notes). |

### `baremetalsolution.projects.locations.nfsShares.rename` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the nfsshare. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nfsShares/{nfsSharesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `baremetalsolution.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `baremetalsolution.projects.locations.osImages.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the OS image. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osImages/{osImagesId}`. |

### `baremetalsolution.projects.locations.osImages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListOSImagesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. Notice that page_size field is not supported and won't be respected in the API request for now, will be updated when pagination is supported. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListOSImagesResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.provisioningConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and location containing the ProvisioningConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `email` | query | string | no | Optional. Email provided to send a confirmation with provisioning config to. |

### `baremetalsolution.projects.locations.provisioningConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ProvisioningConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/provisioningConfigs/{provisioningConfigsId}`. |

### `baremetalsolution.projects.locations.provisioningConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The system-generated name of the provisioning config. This follows the UUID format. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/provisioningConfigs/{provisioningConfigsId}`. |
| `email` | query | string | no | Optional. Email provided to send a confirmation with provisioning config to. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `baremetalsolution.projects.locations.provisioningConfigs.submit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and location containing the ProvisioningConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `baremetalsolution.projects.locations.provisioningQuotas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListProvisioningQuotasRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. Notice that page_size field is not supported and won't be respected in the API request for now, will be updated when pagination is supported. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListProvisioningQuotasResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.sshKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent containing the SSH keys. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `sshKeyId` | query | string | yes | Required. The ID to use for the key, which will become the final component of the key's resource name. This value must match the regex: \[a-zA-Z0-9@.\\-\_\]{1,64} |

### `baremetalsolution.projects.locations.sshKeys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SSH key to delete. Currently, the only valid value for the location is "global". Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sshKeys/{sshKeysId}`. |

### `baremetalsolution.projects.locations.sshKeys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent containing the SSH keys. Currently, the only valid value for the location is "global". Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListSSHKeysResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.volumes.evict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Volume. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |

### `baremetalsolution.projects.locations.volumes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |

### `baremetalsolution.projects.locations.volumes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListVolumesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListVolumesResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.volumes.luns.evict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the lun. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}/luns/{lunsId}`. |

### `baremetalsolution.projects.locations.volumes.luns.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}/luns/{lunsId}`. |

### `baremetalsolution.projects.locations.volumes.luns.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListLunsRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListLunsResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.volumes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of this `Volume`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/volumes/{volume}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. The only currently supported fields are: 'labels' |

### `baremetalsolution.projects.locations.volumes.rename` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` field is used to identify the volume. Format: projects/{project}/locations/{location}/volumes/{volume} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |

### `baremetalsolution.projects.locations.volumes.resize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `volume` | path | string | yes | Required. Volume to resize. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |

### `baremetalsolution.projects.locations.volumes.snapshots.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The volume to snapshot. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |

### `baremetalsolution.projects.locations.volumes.snapshots.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the snapshot to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}/snapshots/{snapshotsId}`. |

### `baremetalsolution.projects.locations.volumes.snapshots.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the snapshot. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}/snapshots/{snapshotsId}`. |

### `baremetalsolution.projects.locations.volumes.snapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListVolumesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server might return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results from the server. In the REST JSON response the field is `nextPageToken` (`ListVolumeSnapshotsResponse`); pass its value as `pageToken`. |

### `baremetalsolution.projects.locations.volumes.snapshots.restoreVolumeSnapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `volumeSnapshot` | path | string | yes | Required. Name of the snapshot which will be used to restore its parent volume. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/volumes/{volumesId}/snapshots/{snapshotsId}`. |

## Notes

- Generated from the Discovery document(s) v2 of `baremetalsolution` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/baremetalsolution.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260805) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/baremetalsolution.v2.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/baremetalsolution/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `baremetalsolution.projects.locations.sshKeys.create` is "Register a public SSH key in the specified project for use with the interactive serial console feature.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `baremetalsolution.projects.locations.networks.patch`, `name` in `baremetalsolution.projects.locations.provisioningConfigs.patch`, `name` in `baremetalsolution.projects.locations.volumes.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `baremetalsolution.projects.locations.nfsShares.rename` gives the resource name format `projects/{project}/locations/{location}/nfsshares/{nfsshare}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/nfsShares/[^/]+$`; a value must match the pattern to reach the route.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://baremetalsolution.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
