---
source: https://storagebatchoperations.googleapis.com/$discovery/rest?version=v1
---

# Storage Batch Operations API REST API (storagebatchoperations)

## Signature / Usage

Base URL: `https://storagebatchoperations.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `storagebatchoperations.projects.locations.get`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `storagebatchoperations.projects.locations.jobs.bucketOperations.get`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}`
- Gets a BucketOperation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `BucketOperation`

### `storagebatchoperations.projects.locations.jobs.bucketOperations.list`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+parent}/bucketOperations`
- Lists BucketOperations in the parent `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}` and job. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBucketOperationsResponse`

### `storagebatchoperations.projects.locations.jobs.cancel`

- Versions: v1
- `POST https://storagebatchoperations.googleapis.com/v1/{+name}:cancel`
- Cancels a batch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelJobRequest`; Response: `CancelJobResponse`

### `storagebatchoperations.projects.locations.jobs.create`

- Versions: v1
- `POST https://storagebatchoperations.googleapis.com/v1/{+parent}/jobs`
- Creates a batch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Job`; Response: `Operation`

### `storagebatchoperations.projects.locations.jobs.delete`

- Versions: v1
- `DELETE https://storagebatchoperations.googleapis.com/v1/{+name}`
- Deletes a batch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `storagebatchoperations.projects.locations.jobs.get`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}`
- Gets a batch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Job`

### `storagebatchoperations.projects.locations.jobs.list`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+parent}/jobs`
- Lists Jobs in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListJobsResponse`

### `storagebatchoperations.projects.locations.list`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `storagebatchoperations.projects.locations.operations.cancel`

- Versions: v1
- `POST https://storagebatchoperations.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `storagebatchoperations.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://storagebatchoperations.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `storagebatchoperations.projects.locations.operations.get`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `storagebatchoperations.projects.locations.operations.list`

- Versions: v1
- `GET https://storagebatchoperations.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `storagebatchoperations.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: storagebatchoperations.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `storagebatchoperations.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `storagebatchoperations.projects.locations.jobs.bucketOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` of the bucket operation to retrieve. Format: `projects/{project_id}/locations/global/jobs/{job_id}/bucketOperations/{bucket_operation_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}/bucketOperations/{bucketOperationsId}`. |

### `storagebatchoperations.projects.locations.jobs.bucketOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project_id}/locations/global/jobs/{job_id}`. |
| `filter` | query | string | no | Optional. Filters results as defined by https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Field to sort by. Supported fields are `name` and `create_time`. |
| `pageSize` | query | integer (int32) | no | Optional. The list page size. Default page size is 100. |
| `pageToken` | query | string | no | Optional. The list page token. In the REST JSON response the field is `nextPageToken` (`ListBucketOperationsResponse`); pass its value as `pageToken`. |

### `storagebatchoperations.projects.locations.jobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` of the job to cancel. Format: `projects/{project_id}/locations/global/jobs/{job_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |

### `storagebatchoperations.projects.locations.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `jobId` | query | string | yes | Required. A unique identifier for the job. `job_id` must be up to 128 characters and must include only characters available in DNS names, as defined by RFC-1123. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID in case you need to retry your request. Requests with same `request_id` are ignored for at least 60 minutes since the first request. The request ID must be a valid UUID with the exception that zero UUID isn't supported (00000000-0000-0000-0000-000000000000). |

### `storagebatchoperations.projects.locations.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` of the job to delete. Format: `projects/{project_id}/locations/global/jobs/{job_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |
| `force` | query | boolean | no | Optional. If set to true, any child bucket operations of the job are deleted. We recommend setting this to `true`. You can't mutate bucket operations directly, so only the `jobs.delete` permission is required to delete a job (and its child bucket operations). |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID in case you need to retry your request. Requests with same `request_id` are ignored for at least 60 minutes since the first request. The request ID must be a valid UUID with the exception that zero UUID isn't supported (00000000-0000-0000-0000-000000000000). |

### `storagebatchoperations.projects.locations.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The `name` of the job to retrieve. Format: `projects/{project_id}/locations/global/jobs/{job_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |

### `storagebatchoperations.projects.locations.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: projects/{project_id}/locations/global. |
| `filter` | query | string | no | Optional. Filters results as defined by https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Field to sort by. Supported fields are `name` and `create_time`. |
| `pageSize` | query | integer (int32) | no | Optional. The list page size. The default page size is 100. |
| `pageToken` | query | string | no | Optional. The list page token. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |

### `storagebatchoperations.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `storagebatchoperations.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `storagebatchoperations.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `storagebatchoperations.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `storagebatchoperations.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1 of `storagebatchoperations` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/storagebatchoperations.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260923) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/storagebatchoperations.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/storagebatchoperations/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `storagebatchoperations.projects.locations.jobs.bucketOperations.list` is "Lists BucketOperations in a given project and job.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/jobs/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `storagebatchoperations.projects.locations.jobs.list` is "Lists Jobs in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://storagebatchoperations.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
