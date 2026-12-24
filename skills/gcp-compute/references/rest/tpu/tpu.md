---
source:
  - https://tpu.googleapis.com/$discovery/rest?version=v2
  - https://tpu.googleapis.com/$discovery/rest?version=v1
  - https://tpu.googleapis.com/$discovery/rest?version=v2alpha1
  - https://tpu.googleapis.com/$discovery/rest?version=v1alpha1
---

# Cloud TPU API REST API (tpu)

## Signature / Usage

Base URL: `https://tpu.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `tpu.projects.locations.acceleratorTypes.get`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets AcceleratorType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`AcceleratorType` (v2)](../../rest-schemas/tpu/tpu.md#acceleratortype), [`AcceleratorType` (v1)](../../rest-schemas/tpu/tpu.md#acceleratortype-v1), [`AcceleratorType` (v2alpha1)](../../rest-schemas/tpu/tpu.md#acceleratortype), [`AcceleratorType` (v1alpha1)](../../rest-schemas/tpu/tpu.md#acceleratortype-v1)

### `tpu.projects.locations.acceleratorTypes.list`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+parent}/acceleratorTypes`
- Lists accelerator types supported by this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListAcceleratorTypesResponse`](../../rest-schemas/tpu/tpu.md#listacceleratortypesresponse) (same fields in v2, v1, v2alpha1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `tpu.projects.locations.generateServiceIdentity`

- Versions: v2, v2alpha1
- `POST https://tpu.googleapis.com/v2/{+parent}:generateServiceIdentity`
- Generates the Cloud TPU service identity for the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateServiceIdentityRequest`; Response: `GenerateServiceIdentityResponse`

### `tpu.projects.locations.get`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `tpu.projects.locations.list`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `tpu.projects.locations.nodes.create`

- Versions: v2, v1, v2alpha1, v1alpha1
- `POST https://tpu.googleapis.com/v2/{+parent}/nodes`
- Creates a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Node` (v2)](../../rest-schemas/tpu/tpu.md#node), [`Node` (v1)](../../rest-schemas/tpu/tpu.md#node-v1), [`Node` (v2alpha1)](../../rest-schemas/tpu/tpu.md#node-v2alpha1), [`Node` (v1alpha1)](../../rest-schemas/tpu/tpu.md#node-v1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `autocheckpointEnabled` (v2alpha1 only); `network`, `tensorflowVersion`, `useServiceNetworking` (v1, v1alpha1 only); `acceleratorConfig`, `bootDiskConfig`, `dataDisks`, `metadata`, `networkConfig`, `networkConfigs`, `runtimeVersion`, `shieldedInstanceConfig`, `tags` (v2, v2alpha1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `protectionTier` (v2 only; defined as `Output only` in the v2 schema, so do not send it in a request body); `ipAddress`, `port` (v1, v1alpha1 only; defined as `Output only` in the v1, v1alpha1 schema, so do not send them in a request body); `id`, `multisliceNode`, `queuedResource`, `upcomingMaintenance` (v2, v2alpha1 only; defined as `Output only` in the v2, v2alpha1 schema, so do not send them in a request body).

### `tpu.projects.locations.nodes.delete`

- Versions: v2, v1, v2alpha1, v1alpha1
- `DELETE https://tpu.googleapis.com/v2/{+name}`
- Deletes a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `tpu.projects.locations.nodes.get`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets the details of a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Node` (v2)](../../rest-schemas/tpu/tpu.md#node), [`Node` (v1)](../../rest-schemas/tpu/tpu.md#node-v1), [`Node` (v2alpha1)](../../rest-schemas/tpu/tpu.md#node-v2alpha1), [`Node` (v1alpha1)](../../rest-schemas/tpu/tpu.md#node-v1)

### `tpu.projects.locations.nodes.getGuestAttributes`

- Versions: v2, v2alpha1
- `POST https://tpu.googleapis.com/v2/{+name}:getGuestAttributes`
- Retrieves the guest attributes for the node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetGuestAttributesRequest`; Response: `GetGuestAttributesResponse`

### `tpu.projects.locations.nodes.list`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+parent}/nodes`
- Lists nodes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNodesResponse`](../../rest-schemas/tpu/tpu.md#listnodesresponse) (same fields in v2, v1, v2alpha1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `tpu.projects.locations.nodes.patch`

- Versions: v2, v2alpha1
- `PATCH https://tpu.googleapis.com/v2/{+name}`
- Updates the configurations of a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Node` (v2)](../../rest-schemas/tpu/tpu.md#node), [`Node` (v2alpha1)](../../rest-schemas/tpu/tpu.md#node-v2alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `autocheckpointEnabled` (v2alpha1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `protectionTier` (v2 only; defined as `Output only` in the v2 schema, so do not send it in a request body).

### `tpu.projects.locations.nodes.performMaintenance`

- Versions: v2alpha1
- `POST https://tpu.googleapis.com/v2alpha1/{+name}:performMaintenance`
- Perform manual maintenance on a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PerformMaintenanceRequest`; Response: `Operation`

### `tpu.projects.locations.nodes.reimage`

- Versions: v1, v1alpha1
- `POST https://tpu.googleapis.com/v1/{+name}:reimage`
- Reimages a node's OS.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReimageNodeRequest`; Response: `Operation`

### `tpu.projects.locations.nodes.simulateMaintenanceEvent`

- Versions: v2alpha1
- `POST https://tpu.googleapis.com/v2alpha1/{+name}:simulateMaintenanceEvent`
- Simulates a maintenance event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SimulateMaintenanceEventRequest`; Response: `Operation`

### `tpu.projects.locations.nodes.start`

- Versions: v2, v1, v2alpha1, v1alpha1
- `POST https://tpu.googleapis.com/v2/{+name}:start`
- Starts a node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StartNodeRequest`; Response: `Operation`

### `tpu.projects.locations.nodes.stop`

- Versions: v2, v1, v2alpha1, v1alpha1
- `POST https://tpu.googleapis.com/v2/{+name}:stop`
- Stops a node. This operation is only available with single TPU nodes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StopNodeRequest`; Response: `Operation`

### `tpu.projects.locations.operations.cancel`

- Versions: v2, v1, v2alpha1, v1alpha1
- `POST https://tpu.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `tpu.projects.locations.operations.delete`

- Versions: v2, v1, v2alpha1, v1alpha1
- `DELETE https://tpu.googleapis.com/v2/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `tpu.projects.locations.operations.get`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `tpu.projects.locations.operations.list`

- Versions: v2, v1, v2alpha1, v1alpha1
- `GET https://tpu.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `tpu.projects.locations.queuedResources.create`

- Versions: v2, v2alpha1
- `POST https://tpu.googleapis.com/v2/{+parent}/queuedResources`
- Creates a QueuedResource TPU instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`QueuedResource` (v2)](../../rest-schemas/tpu/tpu.md#queuedresource), [`QueuedResource` (v2alpha1)](../../rest-schemas/tpu/tpu.md#queuedresource-v2alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `bestEffort`, `provisioningModel`, `runDuration` (v2alpha1 only). Send only the fields of the version you call.

### `tpu.projects.locations.queuedResources.delete`

- Versions: v2, v2alpha1
- `DELETE https://tpu.googleapis.com/v2/{+name}`
- Deletes a QueuedResource TPU instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `tpu.projects.locations.queuedResources.get`

- Versions: v2, v2alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets details of a queued resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`QueuedResource` (v2)](../../rest-schemas/tpu/tpu.md#queuedresource), [`QueuedResource` (v2alpha1)](../../rest-schemas/tpu/tpu.md#queuedresource-v2alpha1)

### `tpu.projects.locations.queuedResources.getMaintenanceInfo`

- Versions: v2alpha1
- `GET https://tpu.googleapis.com/v2alpha1/{+name}:getMaintenanceInfo`
- Gets the maintenance info for a queued resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GetMaintenanceInfoResponse`

### `tpu.projects.locations.queuedResources.list`

- Versions: v2, v2alpha1
- `GET https://tpu.googleapis.com/v2/{+parent}/queuedResources`
- Lists queued resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListQueuedResourcesResponse`](../../rest-schemas/tpu/tpu.md#listqueuedresourcesresponse) (same fields in v2, v2alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `tpu.projects.locations.queuedResources.performMaintenanceQueuedResource`

- Versions: v2alpha1
- `POST https://tpu.googleapis.com/v2alpha1/{+name}:performMaintenanceQueuedResource`
- Perform manual maintenance on specific nodes of a QueuedResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PerformMaintenanceQueuedResourceRequest`; Response: `Operation`

### `tpu.projects.locations.queuedResources.reset`

- Versions: v2, v2alpha1
- `POST https://tpu.googleapis.com/v2/{+name}:reset`
- Resets a QueuedResource TPU instance
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetQueuedResourceRequest`; Response: `Operation`

### `tpu.projects.locations.reservations.list`

- Versions: v2alpha1
- `GET https://tpu.googleapis.com/v2alpha1/{+parent}/reservations`
- Retrieves the reservations for the given project in the given location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListReservationsResponse`

### `tpu.projects.locations.runtimeVersions.get`

- Versions: v2, v2alpha1
- `GET https://tpu.googleapis.com/v2/{+name}`
- Gets a runtime version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RuntimeVersion`

### `tpu.projects.locations.runtimeVersions.list`

- Versions: v2, v2alpha1
- `GET https://tpu.googleapis.com/v2/{+parent}/runtimeVersions`
- Lists runtime versions supported by this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRuntimeVersionsResponse`

### `tpu.projects.locations.tensorflowVersions.get`

- Versions: v1, v1alpha1
- `GET https://tpu.googleapis.com/v1/{+name}`
- Gets TensorFlow Version.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TensorFlowVersion`

### `tpu.projects.locations.tensorflowVersions.list`

- Versions: v1, v1alpha1
- `GET https://tpu.googleapis.com/v1/{+parent}/tensorflowVersions`
- List TensorFlow versions supported by this API.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTensorFlowVersionsResponse`

### Example request

Generated from the Discovery entry of `tpu.projects.locations.acceleratorTypes.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/locations/LOCATION/acceleratorTypes/ACCELERATOR_TYPE HTTP/1.1
Host: tpu.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `tpu.projects.locations.acceleratorTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/acceleratorTypes/{acceleratorTypesId}`. |

### `tpu.projects.locations.acceleratorTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `orderBy` | query | string | no | Sort results. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListAcceleratorTypesResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.generateServiceIdentity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `tpu.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `tpu.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.nodes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `nodeId` | query | string | no | The unqualified resource name. |
| `requestId` | query | string | no | Idempotent request UUID. Only in v2alpha1, v1alpha1 (not in v2, v1). |

### `tpu.projects.locations.nodes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |
| `requestId` | query | string | no | Idempotent request UUID. Only in v2alpha1, v1alpha1 (not in v2, v1). |

### `tpu.projects.locations.nodes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.getGuestAttributes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListNodesResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.nodes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Immutable. The name of the TPU. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields from Node to update. Supported fields: \[description, tags, labels, metadata, network_config.enable_external_ips\]. |

### `tpu.projects.locations.nodes.performMaintenance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.reimage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.simulateMaintenanceEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.nodes.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodes/{nodesId}`. |

### `tpu.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `tpu.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `tpu.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `tpu.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `tpu.projects.locations.queuedResources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `queuedResourceId` | query | string | no | Optional. The unqualified resource name. Should follow the `^[A-Za-z0-9_.~+%-]+$` regex format. |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |

### `tpu.projects.locations.queuedResources.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/queuedResources/{queuedResourcesId}`. |
| `force` | query | boolean | no | Optional. If set to true, all running nodes belonging to this queued resource will be deleted first and then the queued resource will be deleted. Otherwise (i.e. force=false), the queued resource will only be deleted if its nodes have already been deleted or the queued resource is in the ACCEPTED, FAILED, or SUSPENDED state. |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |

### `tpu.projects.locations.queuedResources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/queuedResources/{queuedResourcesId}`. |

### `tpu.projects.locations.queuedResources.getMaintenanceInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The QueuedResource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/queuedResources/{queuedResourcesId}`. |

### `tpu.projects.locations.queuedResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListQueuedResourcesResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.queuedResources.performMaintenanceQueuedResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QueuedResource which holds the nodes to perform maintenance on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/queuedResources/{queuedResourcesId}`. |

### `tpu.projects.locations.queuedResources.reset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the queued resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/queuedResources/{queuedResourcesId}`. |

### `tpu.projects.locations.reservations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent for reservations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. Defaults to 0 if not specified, which means no limit. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListReservationsResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.runtimeVersions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimeVersions/{runtimeVersionsId}`. |

### `tpu.projects.locations.runtimeVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `orderBy` | query | string | no | Sort results. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListRuntimeVersionsResponse`); pass its value as `pageToken`. |

### `tpu.projects.locations.tensorflowVersions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorflowVersions/{tensorflowVersionsId}`. |

### `tpu.projects.locations.tensorflowVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | List filter. |
| `orderBy` | query | string | no | Sort results. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListTensorFlowVersionsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v2, v1, v2alpha1, v1alpha1 of `tpu` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/tpu.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261001) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/tpu.v2.json, v1 (revision 20261001) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/tpu.v1.json, v2alpha1 (revision 20261001) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/tpu.v2alpha1.json, v1alpha1 (revision 20261001) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/tpu.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/tpu/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `tpu.projects.locations.nodes.reimage`, `tpu.projects.locations.tensorflowVersions.get`, `tpu.projects.locations.tensorflowVersions.list`. Avoid them in new code.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `tpu.projects.locations.nodes.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://tpu.googleapis.com/$discovery/rest?version=v2, https://tpu.googleapis.com/$discovery/rest?version=v1, https://tpu.googleapis.com/$discovery/rest?version=v2alpha1, https://tpu.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
