---
source:
  - https://cloudscheduler.googleapis.com/$discovery/rest?version=v1
  - https://cloudscheduler.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Scheduler API REST API (cloudscheduler)

## Signature / Usage

Base URL: `https://cloudscheduler.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudscheduler.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `cloudscheduler.projects.locations.getCmekConfig`

- Versions: v1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}`
- Gets the Scheduler config in the project/region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CmekConfig`

### `cloudscheduler.projects.locations.jobs.create`

- Versions: v1, v1beta1
- `POST https://cloudscheduler.googleapis.com/v1/{+parent}/jobs`
- Creates a job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1); Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)
- Request body fields that not every version has (Discovery documents): `legacyAppEngineCron` (v1beta1 only). Send only the fields of the version you call.

### `cloudscheduler.projects.locations.jobs.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudscheduler.googleapis.com/v1/{+name}`
- Deletes a job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `cloudscheduler.projects.locations.jobs.get`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}`
- Gets a job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)

### `cloudscheduler.projects.locations.jobs.list`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+parent}/jobs`
- Lists jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListJobsResponse`](../../rest-schemas/cloudscheduler/cloudscheduler.md#listjobsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudscheduler.projects.locations.jobs.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudscheduler.googleapis.com/v1/{+name}`
- Updates a job. If successful, the updated Job is returned. If the job does not exist, `NOT_FOUND` is returned. If UpdateJob does not successfully return, it is possible for the job to be in an Job.State.UPDATE_FAILED state. A job in this state may not be executed. If this happens, retry the UpdateJob request until a successful response is received.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1); Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)
- Request body fields that not every version has (Discovery documents): `legacyAppEngineCron` (v1beta1 only). Send only the fields of the version you call.

### `cloudscheduler.projects.locations.jobs.pause`

- Versions: v1, v1beta1
- `POST https://cloudscheduler.googleapis.com/v1/{+name}:pause`
- Pauses a job. If a job is paused then the system will stop executing the job until it is re-enabled via ResumeJob. The state of the job is stored in state; if paused it will be set to Job.State.PAUSED. A job must be in Job.State.ENABLED to be paused.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PauseJobRequest`; Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)

### `cloudscheduler.projects.locations.jobs.resume`

- Versions: v1, v1beta1
- `POST https://cloudscheduler.googleapis.com/v1/{+name}:resume`
- Resume a job. This method reenables a job after it has been Job.State.PAUSED. The state of a job is stored in Job.state; after calling this method it will be set to Job.State.ENABLED. A job must be in Job.State.PAUSED to be resumed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResumeJobRequest`; Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)

### `cloudscheduler.projects.locations.jobs.run`

- Versions: v1, v1beta1
- `POST https://cloudscheduler.googleapis.com/v1/{+name}:run`
- Forces a job to run now. When this method is called, Cloud Scheduler will dispatch the job, even if the job is already running.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`RunJobRequest` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#runjobrequest), [`RunJobRequest` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#runjobrequest-v1beta1); Response: [`Job` (v1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job), [`Job` (v1beta1)](../../rest-schemas/cloudscheduler/cloudscheduler.md#job-v1beta1)
- Request body fields that not every version has (Discovery documents): `legacyAppEngineCron` (v1beta1 only). Send only the fields of the version you call.

### `cloudscheduler.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `cloudscheduler.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://cloudscheduler.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `cloudscheduler.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudscheduler.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `cloudscheduler.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudscheduler.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://cloudscheduler.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `cloudscheduler.projects.locations.updateCmekConfig`

- Versions: v1
- `PATCH https://cloudscheduler.googleapis.com/v1/{+name}`
- Initializes or Updates the a scheduler config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CmekConfig`; Response: `Operation`

### Example request

Generated from the Discovery entry of `cloudscheduler.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: cloudscheduler.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudscheduler.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `cloudscheduler.projects.locations.getCmekConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The config name. For example: projects/PROJECT_ID/locations/LOCATION_ID/cmekConfig Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfig`. |

### `cloudscheduler.projects.locations.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location name. For example: `projects/PROJECT_ID/locations/LOCATION_ID`. |

### `cloudscheduler.projects.locations.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |
| `legacyAppEngineCron` | query | boolean | no | This field is used to manage the legacy App Engine Cron jobs using the Cloud Scheduler API. If the field is set to true, the job in the \__cron queue with the corresponding name will be deleted instead. Only in v1beta1 (not in v1). |

### `cloudscheduler.projects.locations.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |

### `cloudscheduler.projects.locations.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location name. For example: `projects/PROJECT_ID/locations/LOCATION_ID`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The maximum page size is 500. If unspecified, the page size will be the maximum. Fewer jobs than requested might be returned, even if more jobs exist; use next_page_token to determine if more jobs exist. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`). |
| `pageToken` | query | string | no | A token identifying a page of results the server will return. To request the first page results, page_token must be empty. To request the next page of results, page_token must be the value of next_page_token returned from the previous call to ListJobs. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |
| `filter` | query | string | no | `filter` can be used to specify a subset of jobs. If `filter` equals `target_config="HttpConfig"`, then the http target jobs are retrieved. If `filter` equals `target_config="PubSubConfig"`, then the Pub/Sub target jobs are retrieved. If `filter` equals `labels.foo=value1 labels.foo=value2` then only jobs which are labeled with foo=value1 AND foo=value2 will be returned. Only in v1beta1 (not in v1). |
| `legacyAppEngineCron` | query | boolean | no | This field is used to manage the legacy App Engine Cron jobs using the Cloud Scheduler API. If the field is set to true, the jobs in the \__cron queue will be listed instead. Only in v1beta1 (not in v1). |

### `cloudscheduler.projects.locations.jobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Optionally caller-specified in CreateJob, after which it becomes output only. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. \* `PROJECT_ID` can contain letters (\[A-Za-z\]), numbers (\[0-9\]), hyphens (-), colons (:), or periods (.). For more information, see Identifying projects \* `LOCATION_ID` is the canonical ID for the job's location. The list of available locations can be obtained by calling locations.list. For more information, see Cloud Scheduler locations. \* `JOB_ID` can contain only letters (\[A-Za-z\]), numbers (\[0-9\]), hyphens (-), or underscores (\_). The maximum length is 500 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | A mask used to specify which fields of the job are being updated. |

### `cloudscheduler.projects.locations.jobs.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. |

### `cloudscheduler.projects.locations.jobs.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. |

### `cloudscheduler.projects.locations.jobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/jobs/JOB_ID`. |

### `cloudscheduler.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `cloudscheduler.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudscheduler.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudscheduler.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudscheduler.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `cloudscheduler.projects.locations.updateCmekConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The config resource name which includes the project and location and must end in 'cmekConfig', in the format projects/PROJECT_ID/locations/LOCATION_ID/cmekConfig\` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to be updated in this request. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `cloudscheduler` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudscheduler.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudscheduler.v1.json, v1beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudscheduler.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudscheduler/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`cloudscheduler` v1 revision 20261106, v1beta1 revision 20261106) each list 8 endpoints of the form `https://cloudscheduler.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us-central1`, `us-east1`, `us-east4`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://cloudscheduler.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://cloudscheduler.us-central1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://cloudscheduler.googleapis.com/$discovery/rest?version=v1, https://cloudscheduler.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
