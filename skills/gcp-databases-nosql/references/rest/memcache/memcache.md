---
source:
  - https://memcache.googleapis.com/$discovery/rest?version=v1
  - https://memcache.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Memorystore for Memcached API REST API (memcache)

## Signature / Usage

Base URL: `https://memcache.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `memcache.projects.locations.get`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `memcache.projects.locations.instances.applyParameters`

- Versions: v1, v1beta2
- `POST https://memcache.googleapis.com/v1/{+name}:applyParameters`
- `ApplyParameters` restarts the set of specified nodes in order to update them to the current set of parameters for the Memcached Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApplyParametersRequest`; Response: `Operation`

### `memcache.projects.locations.instances.applySoftwareUpdate`

- Versions: v1beta2
- `POST https://memcache.googleapis.com/v1beta2/{+instance}:applySoftwareUpdate`
- Updates software on the selected nodes of the Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApplySoftwareUpdateRequest`; Response: `Operation`

### `memcache.projects.locations.instances.create`

- Versions: v1, v1beta2
- `POST https://memcache.googleapis.com/v1/{+parent}/instances`
- Creates a new Instance in a given location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Instance` (v1)](../../rest-schemas/memcache/memcache.md#instance), [`Instance` (v1beta2)](../../rest-schemas/memcache/memcache.md#instance-v1beta2); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `updateAvailable` (v1beta2 only; defined as `Output only` in the v1beta2 schema, so do not send it in a request body).

### `memcache.projects.locations.instances.delete`

- Versions: v1, v1beta2
- `DELETE https://memcache.googleapis.com/v1/{+name}`
- Deletes a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `memcache.projects.locations.instances.get`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+name}`
- Gets details of a single Instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Instance` (v1)](../../rest-schemas/memcache/memcache.md#instance), [`Instance` (v1beta2)](../../rest-schemas/memcache/memcache.md#instance-v1beta2)

### `memcache.projects.locations.instances.getTags`

- Versions: v1
- `GET https://memcache.googleapis.com/v1/{+name}:getTags`
- Returns tags directly bound to a GCP resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GetTagsResponse`

### `memcache.projects.locations.instances.list`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+parent}/instances`
- Lists Instances in a given location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListInstancesResponse` (v1)](../../rest-schemas/memcache/memcache.md#listinstancesresponse), [`ListInstancesResponse` (v1beta2)](../../rest-schemas/memcache/memcache.md#listinstancesresponse-v1beta2)

### `memcache.projects.locations.instances.patch`

- Versions: v1, v1beta2
- `PATCH https://memcache.googleapis.com/v1/{+name}`
- Updates an existing Instance in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Instance` (v1)](../../rest-schemas/memcache/memcache.md#instance), [`Instance` (v1beta2)](../../rest-schemas/memcache/memcache.md#instance-v1beta2); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `updateAvailable` (v1beta2 only; defined as `Output only` in the v1beta2 schema, so do not send it in a request body).

### `memcache.projects.locations.instances.rescheduleMaintenance`

- Versions: v1, v1beta2
- `POST https://memcache.googleapis.com/v1/{+instance}:rescheduleMaintenance`
- Reschedules upcoming maintenance event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RescheduleMaintenanceRequest`; Response: `Operation`

### `memcache.projects.locations.instances.setTags`

- Versions: v1
- `POST https://memcache.googleapis.com/v1/{+name}:setTags`
- Updates tags directly bound to a GCP resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetTagsRequest`; Response: `SetTagsResponse`

### `memcache.projects.locations.instances.updateParameters`

- Versions: v1, v1beta2
- `PATCH https://memcache.googleapis.com/v1/{+name}:updateParameters`
- Updates the defined Memcached parameters for an existing instance. This method only stages the parameters, it must be followed by `ApplyParameters` to apply the parameters to nodes of the Memcached instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateParametersRequest`; Response: `Operation`

### `memcache.projects.locations.instances.upgrade`

- Versions: v1, v1beta2
- `POST https://memcache.googleapis.com/v1/{+name}:upgrade`
- Upgrades the Memcache instance to a newer memcached engine version specified in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudMemcacheV1UpgradeInstanceRequest` (v1)](../../rest-schemas/memcache/memcache.md#googlecloudmemcachev1upgradeinstancerequest), [`GoogleCloudMemcacheV1beta2UpgradeInstanceRequest` (v1beta2)](../../rest-schemas/memcache/memcache.md#googlecloudmemcachev1beta2upgradeinstancerequest); Response: `Operation`

### `memcache.projects.locations.list`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `memcache.projects.locations.operations.cancel`

- Versions: v1, v1beta2
- `POST https://memcache.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `memcache.projects.locations.operations.delete`

- Versions: v1, v1beta2
- `DELETE https://memcache.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `memcache.projects.locations.operations.get`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `memcache.projects.locations.operations.list`

- Versions: v1, v1beta2
- `GET https://memcache.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `memcache.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: memcache.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `memcache.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `memcache.projects.locations.instances.applyParameters` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Memcached instance for which parameter group updates should be applied. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.applySoftwareUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `instance` | path | string | yes | Required. Resource name of the Memcached instance for which software update should be applied. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the instance location using the form: `projects/{project_id}/locations/{location_id}` where `location_id` refers to a GCP region |
| `instanceId` | query | string | yes | Required. The logical name of the Memcached instance in the user project with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-40 characters. \* Must end with a number or a letter. \* Must be unique within the user project / location. If any of the above are not met, the API raises an invalid argument error. |

### `memcache.projects.locations.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Memcached instance resource name in the format: `projects/{project_id}/locations/{location_id}/instances/{instance_id}` where `location_id` refers to a GCP region Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Memcached instance resource name in the format: `projects/{project_id}/locations/{location_id}/instances/{instance_id}` where `location_id` refers to a GCP region Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.getTags` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the service resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the instance location using the form: `projects/{project_id}/locations/{location_id}` where `location_id` refers to a GCP region |
| `filter` | query | string | no | List filter. For example, exclude all Memcached instances with name as my-instance by specifying `"name != my-instance"`. |
| `orderBy` | query | string | no | Sort results. Supported values are "name", "name desc" or "" (unsorted). |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. If not specified, a default value of 1000 will be used by the service. Regardless of the `page_size` value, the response may include a partial list and a caller should only rely on response's `next_page_token` to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`); pass its value as `pageToken`. |

### `memcache.projects.locations.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Unique name of the resource in this scope including project and location using the form: `projects/{project_id}/locations/{location_id}/instances/{instance_id}` Note: Memcached instances are managed and addressed at the regional level so `location_id` here refers to a Google Cloud region; however, users may choose which zones Memcached nodes should be provisioned in within an instance. Refer to zones field for more details. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. \* `displayName` |

### `memcache.projects.locations.instances.rescheduleMaintenance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `instance` | path | string | yes | Required. Memcache instance resource name using the form: `projects/{project_id}/locations/{location_id}/instances/{instance_id}` where `location_id` refers to a GCP region. |

### `memcache.projects.locations.instances.setTags` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the service resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.updateParameters` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Memcached instance for which the parameters should be updated. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `memcache.projects.locations.instances.upgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Memcache instance resource name using the form: `projects/{project}/locations/{location}/instances/{instance}` where `location_id` refers to a GCP region. |

### `memcache.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `memcache.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `memcache.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `memcache.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `memcache.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1, v1beta2 of `memcache` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/memcache.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260517) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/memcache.v1.json, v1beta2 (revision 20260517) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/memcache.v1beta2.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/memcache/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://memcache.googleapis.com/$discovery/rest?version=v1, https://memcache.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
