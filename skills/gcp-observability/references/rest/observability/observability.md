---
source: https://observability.googleapis.com/$discovery/rest?version=v1
---

# Observability API REST API (observability)

## Signature / Usage

Base URL: `https://observability.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `observability.folders.locations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `observability.folders.locations.getSettings`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Settings`

### `observability.folders.locations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the folder (`folders/{foldersId}`, path pattern `^folders/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `observability.folders.locations.operations.cancel`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `observability.folders.locations.operations.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `observability.folders.locations.operations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `observability.folders.locations.operations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `observability.folders.locations.updateSettings`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Settings`; Response: `Operation`

### `observability.organizations.locations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `observability.organizations.locations.getSettings`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Settings`

### `observability.organizations.locations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the organization (`organizations/{organizationsId}`, path pattern `^organizations/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `observability.organizations.locations.operations.cancel`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `observability.organizations.locations.operations.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `observability.organizations.locations.operations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `observability.organizations.locations.operations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `observability.organizations.locations.updateSettings`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Settings`; Response: `Operation`

### `observability.projects.locations.buckets.create`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+parent}/buckets`
- Create a new bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Bucket`; Response: `Operation`

### `observability.projects.locations.buckets.datasets.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Dataset`

### `observability.projects.locations.buckets.datasets.links.create`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+parent}/links`
- Create a new link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Link`; Response: `Operation`

### `observability.projects.locations.buckets.datasets.links.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Delete a link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `observability.projects.locations.buckets.datasets.links.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get a link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Link`

### `observability.projects.locations.buckets.datasets.links.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/links`
- List links of a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLinksResponse`

### `observability.projects.locations.buckets.datasets.links.patch`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update a link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Link`; Response: `Operation`

### `observability.projects.locations.buckets.datasets.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/datasets`
- List datasets of a bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDatasetsResponse`

### `observability.projects.locations.buckets.datasets.views.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get a view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `View`

### `observability.projects.locations.buckets.datasets.views.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/views`
- List views of a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListViewsResponse`

### `observability.projects.locations.buckets.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get bucket resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Bucket`

### `observability.projects.locations.buckets.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/buckets`
- List buckets of a project in a particular location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBucketsResponse`

### `observability.projects.locations.buckets.patch`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update a bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Bucket`; Response: `Operation`

### `observability.projects.locations.buckets.reprovision`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+name}:reprovision`
- Initiates reprovisioning of a bucket. This is allowed only a single time for a bucket and results in data loss. Subsequent calls to this method for the same bucket will result in a FAILED_PRECONDITION (400 Bad Request) error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReprovisionBucketRequest`; Response: `Operation`

### `observability.projects.locations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `observability.projects.locations.getSettings`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Settings`

### `observability.projects.locations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `observability.projects.locations.operations.cancel`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `observability.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `observability.projects.locations.operations.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `observability.projects.locations.operations.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `observability.projects.locations.reports.create`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+parent}/reports`
- Create a Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Report`; Response: `Operation`

### `observability.projects.locations.reports.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Deletes a Report resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `observability.projects.locations.reports.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Report Endpoints Gets a Report resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Report`

### `observability.projects.locations.reports.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/reports`
- Lists Report resources
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListReportsResponse`

### `observability.projects.locations.reports.patch`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Updates a Report resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Report`; Response: `Operation`

### `observability.projects.locations.reports.send`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+name}:send`
- Sends a Report resource via email.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SendReportRequest`; Response: `Operation`

### `observability.projects.locations.scopes.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Gets details of a single Scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Scope`

### `observability.projects.locations.scopes.patch`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Updates the parameters of a single Scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Scope`; Response: `Scope`

### `observability.projects.locations.traceScopes.create`

- Versions: v1
- `POST https://observability.googleapis.com/v1/{+parent}/traceScopes`
- Create a new TraceScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TraceScope`; Response: `TraceScope`

### `observability.projects.locations.traceScopes.delete`

- Versions: v1
- `DELETE https://observability.googleapis.com/v1/{+name}`
- Delete a TraceScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `observability.projects.locations.traceScopes.get`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+name}`
- Get TraceScope resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TraceScope`

### `observability.projects.locations.traceScopes.list`

- Versions: v1
- `GET https://observability.googleapis.com/v1/{+parent}/traceScopes`
- List TraceScopes of a project in a particular location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTraceScopesResponse`

### `observability.projects.locations.traceScopes.patch`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update a TraceScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TraceScope`; Response: `TraceScope`

### `observability.projects.locations.updateSettings`

- Versions: v1
- `PATCH https://observability.googleapis.com/v1/{+name}`
- Update Settings
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Settings`; Response: `Operation`

### Example request

Generated from the Discovery entry of `observability.folders.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/locations/LOCATION HTTP/1.1
Host: observability.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `observability.folders.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. |

### `observability.folders.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the settings to retrieve. Name format: "projects/\[PROJECT_ID\]/locations/\[LOCATION\]/settings" "folders/\[FOLDER_ID\]/locations/\[LOCATION\]/settings" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION\]/settings" Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/settings`. |

### `observability.folders.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `observability.folders.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.folders.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.folders.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.folders.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `observability.folders.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the settings. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/settings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask specifying which fields of the settings are to be updated. |

### `observability.organizations.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |

### `observability.organizations.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the settings to retrieve. Name format: "projects/\[PROJECT_ID\]/locations/\[LOCATION\]/settings" "folders/\[FOLDER_ID\]/locations/\[LOCATION\]/settings" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION\]/settings" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/settings`. |

### `observability.organizations.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `observability.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `observability.organizations.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the settings. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/settings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask specifying which fields of the settings are to be updated. |

### `observability.projects.locations.buckets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the project and location for the bucket. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\] |
| `bucketId` | query | string | yes | Required. Id of the bucket to create. |

### `observability.projects.locations.buckets.datasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the dataset to retrieve. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/datasets/{datasetsId}`. |

### `observability.projects.locations.buckets.datasets.links.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the containing dataset for this link. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\] |
| `linkId` | query | string | yes | Required. Id of the link to create. |

### `observability.projects.locations.buckets.datasets.links.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the link to delete. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/links/\[LINK_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/datasets/{datasetsId}/links/{linksId}`. |

### `observability.projects.locations.buckets.datasets.links.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the link to retrieve. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/links/\[LINK_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/datasets/{datasetsId}/links/{linksId}`. |

### `observability.projects.locations.buckets.datasets.links.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent dataset that owns this collection of links. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\] |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of links to return. If unspecified, then at most 100 links are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListLinks` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLinksResponse`); pass its value as `pageToken`. |

### `observability.projects.locations.buckets.datasets.links.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the link. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/links/\[LINK_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/datasets/{datasetsId}/links/{linksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `observability.projects.locations.buckets.datasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent bucket that owns this collection of datasets. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\] |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of datasets to return. If unspecified, then at most 100 datasets are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDatasets` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListDatasetsResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. If true, then the response will include deleted datasets. |

### `observability.projects.locations.buckets.datasets.views.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the view to retrieve. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/views/\[VIEW_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/datasets/{datasetsId}/views/{viewsId}`. |

### `observability.projects.locations.buckets.datasets.views.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Dataset whose views are to be listed. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\] |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of views to return. If unspecified, then at most 100 views are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListViews` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListViewsResponse`); pass its value as `pageToken`. |

### `observability.projects.locations.buckets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bucket to retrieve. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `observability.projects.locations.buckets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of buckets. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\] |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of buckets to return. If unspecified, then at most 100 buckets are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListBuckets` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListBucketsResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. If true, then the response will include deleted buckets. |

### `observability.projects.locations.buckets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the bucket. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `observability.projects.locations.buckets.reprovision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bucket to reprovision. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\] |

### `observability.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `observability.projects.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the settings to retrieve. Name format: "projects/\[PROJECT_ID\]/locations/\[LOCATION\]/settings" "folders/\[FOLDER_ID\]/locations/\[LOCATION\]/settings" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION\]/settings" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. |

### `observability.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `observability.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `observability.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `observability.projects.locations.reports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The full resource name of the location where the report should be created projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\] For example: projects/my-project/locations/global |
| `reportId` | query | string | yes | Required. A client-assigned identifier for the report. The maximum length is 63 characters. Valid characters are `a-zA-Z0-9-._~%!$&'()*+,;=@` |

### `observability.projects.locations.reports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the report to delete. Format: projects/{project}/locations/{location}/reports/{REPORT_ID}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reports/{reportsId}`. |

### `observability.projects.locations.reports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the report to retrieve. Format: projects/{project}/locations/{location}/reports/{REPORT_ID}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reports/{reportsId}`. |

### `observability.projects.locations.reports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The scope of reports to list Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Note that the server may return fewer reports than requested. If unspecified, the server will pick an appropriate default. The maximum value is 100; values above 100 will be coerced to 100. If not provided, the default page size is 10. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListReports` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListReports` must match the call that provided the page token (except `page_size`, which may differ). In the REST JSON response the field is `nextPageToken` (`ListReportsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `observability.projects.locations.reports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the report. Format: projects/{project}/locations/{location}/reports/{report}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reports/{reportsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask specifying which fields of the report are to be updated. |

### `observability.projects.locations.reports.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the report to send. Format: projects/{project}/locations/{location}/reports/{REPORT_ID} |

### `observability.projects.locations.scopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. The format is: projects/{project}/locations/{location}/scopes/{scope} The `{location}` field must be set to `global`. The `{scope}` field must be set to `_Default`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/scopes/{scopesId}`. |

### `observability.projects.locations.scopes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the resource. The format is: projects/{project}/locations/{location}/scopes/{scope} The `{location}` field must be set to `global`. The `{scope}` field must be set to `_Default`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/scopes/{scopesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Scope resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten when it is in the mask. If the user does not provide a mask, then all fields present in the request are overwritten. |

### `observability.projects.locations.traceScopes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The full resource name of the location where the trace scope should be created projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\] For example: projects/my-project/locations/global |
| `traceScopeId` | query | string | yes | Required. A client-assigned identifier for the trace scope. |

### `observability.projects.locations.traceScopes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the trace scope to delete: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/traceScopes/\[TRACE_SCOPE_ID\] For example: projects/my-project/locations/global/traceScopes/my-trace-scope Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/traceScopes/{traceScopesId}`. |

### `observability.projects.locations.traceScopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the trace scope: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/traceScopes/\[TRACE_SCOPE_ID\] For example: projects/my-project/locations/global/traceScopes/my-trace-scope Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/traceScopes/{traceScopesId}`. |

### `observability.projects.locations.traceScopes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The full resource name of the location to look for trace scopes: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\] For example: projects/my-project/locations/global |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. In the REST JSON response the field is `nextPageToken` (`ListTraceScopesResponse`). |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`ListTraceScopesResponse`); pass its value as `pageToken`. |

### `observability.projects.locations.traceScopes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the trace scope. For example: projects/my-project/locations/global/traceScopes/my-trace-scope Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/traceScopes/{traceScopesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `observability.projects.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the settings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask specifying which fields of the settings are to be updated. |

## Notes

- Generated from the Discovery document(s) v1 of `observability` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/observability.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261112) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/observability.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/observability/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`observability` v1, revision 20261112) also lists 45 endpoints of the form `https://observability.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://observability.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://observability.africa-south1.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 12 methods (`observability.folders.locations.list` … `observability.projects.locations.traceScopes.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document. The `pageToken` row of `observability.projects.locations.reports.list` also ends with "`page_size` in the description is the `pageSize` parameter.", which is not in the Discovery description either.
- Added to the Discovery description: the `pageSize` row of `observability.projects.locations.traceScopes.list` ends with "In the REST JSON response the field is `nextPageToken` (...)."; the Discovery description does not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://observability.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
