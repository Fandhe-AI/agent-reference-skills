---
source: https://apim.googleapis.com/$discovery/rest?version=v1alpha
---

# API Management API REST API (apim)

## Signature / Usage

Base URL: `https://apim.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1alpha). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apim.projects.locations.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `apim.projects.locations.getEntitlement`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- GetEntitlement returns the entitlement for the provided project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Entitlement`

### `apim.projects.locations.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `apim.projects.locations.listApiObservationTags`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+parent}:listApiObservationTags`
- ListApiObservationTags lists all extant tags on any observation in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApiObservationTagsResponse`

### `apim.projects.locations.observationJobs.apiObservations.apiOperations.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- GetApiOperation retrieves a single ApiOperation by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApiOperation`

### `apim.projects.locations.observationJobs.apiObservations.apiOperations.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+parent}/apiOperations`
- ListApiOperations gets all ApiOperations for a given project and location and ObservationJob and ApiObservation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApiOperationsResponse`

### `apim.projects.locations.observationJobs.apiObservations.batchEditTags`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+parent}/apiObservations:batchEditTags`
- BatchEditTagsApiObservations adds or removes Tags for ApiObservations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BatchEditTagsApiObservationsRequest`; Response: `BatchEditTagsApiObservationsResponse`

### `apim.projects.locations.observationJobs.apiObservations.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- GetApiObservation retrieves a single ApiObservation by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApiObservation`

### `apim.projects.locations.observationJobs.apiObservations.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+parent}/apiObservations`
- ListApiObservations gets all ApiObservations for a given project and location and ObservationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApiObservationsResponse`

### `apim.projects.locations.observationJobs.create`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+parent}/observationJobs`
- CreateObservationJob creates a new ObservationJob but does not have any effecton its own. It is a configuration that can be used in an Observation Job to collect data about existing APIs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ObservationJob`; Response: `Operation`

### `apim.projects.locations.observationJobs.delete`

- Versions: v1alpha
- `DELETE https://apim.googleapis.com/v1alpha/{+name}`
- DeleteObservationJob deletes an ObservationJob. This method will fail if the observation job is currently being used by any ObservationSource, even if not enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apim.projects.locations.observationJobs.disable`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+name}:disable`
- Disables the given ObservationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableObservationJobRequest`; Response: `Operation`

### `apim.projects.locations.observationJobs.enable`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+name}:enable`
- Enables the given ObservationJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableObservationJobRequest`; Response: `Operation`

### `apim.projects.locations.observationJobs.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- GetObservationJob retrieves a single ObservationJob by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ObservationJob`

### `apim.projects.locations.observationJobs.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+parent}/observationJobs`
- ListObservationJobs gets all ObservationJobs for a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListObservationJobsResponse`

### `apim.projects.locations.observationSources.create`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+parent}/observationSources`
- CreateObservationSource creates a new ObservationSource but does not affect any deployed infrastructure. It is a configuration that can be used in an Observation Job to collect data about APIs running in user's dataplane.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ObservationSource`; Response: `Operation`

### `apim.projects.locations.observationSources.delete`

- Versions: v1alpha
- `DELETE https://apim.googleapis.com/v1alpha/{+name}`
- DeleteObservationSource deletes an observation source. This method will fail if the observation source is currently being used by any ObservationJob, even if not enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apim.projects.locations.observationSources.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- GetObservationSource retrieves a single ObservationSource by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ObservationSource`

### `apim.projects.locations.observationSources.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+parent}/observationSources`
- ListObservationSources gets all ObservationSources for a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListObservationSourcesResponse`

### `apim.projects.locations.operations.cancel`

- Versions: v1alpha
- `POST https://apim.googleapis.com/v1alpha/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `apim.projects.locations.operations.delete`

- Versions: v1alpha
- `DELETE https://apim.googleapis.com/v1alpha/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apim.projects.locations.operations.get`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apim.projects.locations.operations.list`

- Versions: v1alpha
- `GET https://apim.googleapis.com/v1alpha/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `apim.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1alpha/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: apim.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apim.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `apim.projects.locations.getEntitlement` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The entitlement resource name Format: projects/{project}/locations/{location}/entitlement. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/entitlement`. |

### `apim.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.listApiObservationTags` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of tags. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of tags to return. The service may return fewer than this value. If unspecified, at most 10 tags will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiObservationTags` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListApiObservationTags` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListApiObservationTagsResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.observationJobs.apiObservations.apiOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ApiOperation to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationJobs/{observationJobsId}/apiObservations/{apiObservationsId}/apiOperations/{apiOperationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apim.projects.locations.observationJobs.apiObservations.apiOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ApiOperations. Format: projects/{project}/locations/{location}/observationJobs/{observation_job}/apiObservations/{api_observation} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ApiOperations to return. The service may return fewer than this value. If unspecified, at most 10 ApiOperations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiApiOperations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListApiApiOperations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListApiOperationsResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.observationJobs.apiObservations.batchEditTags` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource shared by all ApiObservations being edited. Format: projects/{project}/locations/{location}/observationJobs/{observation_job} |

### `apim.projects.locations.observationJobs.apiObservations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ApiObservation to retrieve. Format: projects/{project}/locations/{location}/observationJobs/{observation_job}/apiObservations/{api_observation}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationJobs/{observationJobsId}/apiObservations/{apiObservationsId}`. |

### `apim.projects.locations.observationJobs.apiObservations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ApiObservations. Format: projects/{project}/locations/{location}/observationJobs/{observation_job} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ApiObservations to return. The service may return fewer than this value. If unspecified, at most 10 ApiObservations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiObservations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListApiObservations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListApiObservationsResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.observationJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this ObservationJob will be created. Format: projects/{project}/locations/{location} |
| `observationJobId` | query | string | yes | Required. The ID to use for the Observation Job. This value should be 4-63 characters, and valid characters are /a-z-/. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apim.projects.locations.observationJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format: projects/{project}/locations/{location}/observationJobs/{observation_job}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationJobs/{observationJobsId}`. |

### `apim.projects.locations.observationJobs.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ObservationJob to disable. Format: projects/{project}/locations/{location}/observationJobs/{job} |

### `apim.projects.locations.observationJobs.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ObservationJob to enable. Format: projects/{project}/locations/{location}/observationJobs/{job} |

### `apim.projects.locations.observationJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ObservationJob to retrieve. Format: projects/{project}/locations/{location}/observationJobs/{job}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationJobs/{observationJobsId}`. |

### `apim.projects.locations.observationJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ObservationJobs. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ObservationJobs to return. The service may return fewer than this value. If unspecified, at most 10 ObservationJobs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListObservationJobs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListObservationJobs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListObservationJobsResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.observationSources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `observationSourceId` | query | string | yes | Required. The ID to use for the Observation Source. This value should be 4-63 characters, and valid characters are /a-z-/. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apim.projects.locations.observationSources.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format: projects/{project}/locations/{location}/observationSources/{source}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationSources/{observationSourcesId}`. |

### `apim.projects.locations.observationSources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ObservationSource to retrieve. Format: projects/{project}/locations/{location}/observationSources/{source}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/observationSources/{observationSourcesId}`. |

### `apim.projects.locations.observationSources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ObservationSources. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ObservationSources to return. The service may return fewer than this value. If unspecified, at most 10 ObservationSources will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListObservationSources` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListObservationSources` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListObservationSourcesResponse`); pass its value as `pageToken`. |

### `apim.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apim.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apim.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apim.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1alpha of `apim` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apim.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1alpha (revision 20260422) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apim.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/apim/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `apim.projects.locations.listApiObservationTags` is "ListApiObservationTags lists all extant tags on any observation in the given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `name` in `apim.projects.locations.observationJobs.apiObservations.apiOperations.get` gives the resource name format `projects/{project}/locations/{location}/observationJobs/{observation_job}/apiObservations/{api_observation}/apiOperation/{api_operation}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/observationJobs/[^/]+/apiObservations/[^/]+/apiOperations/[^/]+$`; a value must match the pattern to reach the route.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://apim.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
