---
source: https://datapipelines.googleapis.com/$discovery/rest?version=v1
---

# Data pipelines API REST API (datapipelines)

## Signature / Usage

Base URL: `https://datapipelines.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datapipelines.projects.locations.pipelines.create`

- Versions: v1
- `POST https://datapipelines.googleapis.com/v1/{+parent}/pipelines`
- Creates a pipeline. For a batch pipeline, you can pass scheduler information. Data Pipelines uses the scheduler information to create an internal scheduler that runs jobs periodically. If the internal scheduler is not configured, you can use RunPipeline to run jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatapipelinesV1Pipeline`; Response: `GoogleCloudDatapipelinesV1Pipeline`

### `datapipelines.projects.locations.pipelines.delete`

- Versions: v1
- `DELETE https://datapipelines.googleapis.com/v1/{+name}`
- Deletes a pipeline. If a scheduler job is attached to the pipeline, it will be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datapipelines.projects.locations.pipelines.get`

- Versions: v1
- `GET https://datapipelines.googleapis.com/v1/{+name}`
- Looks up a single pipeline. Returns a "NOT_FOUND" error if no such pipeline exists. Returns a "FORBIDDEN" error if the caller doesn't have permission to access it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatapipelinesV1Pipeline`

### `datapipelines.projects.locations.pipelines.jobs.list`

- Versions: v1
- `GET https://datapipelines.googleapis.com/v1/{+parent}/jobs`
- Lists jobs for a given pipeline. Throws a "FORBIDDEN" error if the caller doesn't have permission to access it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatapipelinesV1ListJobsResponse`

### `datapipelines.projects.locations.pipelines.list`

- Versions: v1
- `GET https://datapipelines.googleapis.com/v1/{+parent}/pipelines`
- Lists pipelines. Returns a "FORBIDDEN" error if the caller doesn't have permission to access it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatapipelinesV1ListPipelinesResponse`

### `datapipelines.projects.locations.pipelines.patch`

- Versions: v1
- `PATCH https://datapipelines.googleapis.com/v1/{+name}`
- Updates a pipeline. If successful, the updated Pipeline is returned. Returns `NOT_FOUND` if the pipeline doesn't exist. If UpdatePipeline does not return successfully, you can retry the UpdatePipeline request until you receive a successful response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatapipelinesV1Pipeline`; Response: `GoogleCloudDatapipelinesV1Pipeline`

### `datapipelines.projects.locations.pipelines.run`

- Versions: v1
- `POST https://datapipelines.googleapis.com/v1/{+name}:run`
- Creates a job for the specified pipeline directly. You can use this method when the internal scheduler is not configured and you want to trigger the job directly or through an external system. Returns a "NOT_FOUND" error if the pipeline doesn't exist. Returns a "FORBIDDEN" error if the user doesn't have permission to access the pipeline or run jobs for the pipeline.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatapipelinesV1RunPipelineRequest`; Response: `GoogleCloudDatapipelinesV1RunPipelineResponse`

### `datapipelines.projects.locations.pipelines.stop`

- Versions: v1
- `POST https://datapipelines.googleapis.com/v1/{+name}:stop`
- Freezes pipeline execution permanently. If there's a corresponding scheduler entry, it's deleted, and the pipeline state is changed to "ARCHIVED". However, pipeline metadata is retained.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatapipelinesV1StopPipelineRequest`; Response: `GoogleCloudDatapipelinesV1Pipeline`

### Example request

Generated from the Discovery entry of `datapipelines.projects.locations.pipelines.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/pipelines/PIPELINE HTTP/1.1
Host: datapipelines.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datapipelines.projects.locations.pipelines.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location name. For example: `projects/PROJECT_ID/locations/LOCATION_ID`. |

### `datapipelines.projects.locations.pipelines.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. |

### `datapipelines.projects.locations.pipelines.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. |

### `datapipelines.projects.locations.pipelines.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. |
| `pageSize` | query | integer (int32) | no | The maximum number of entities to return. The service may return fewer than this value, even if there are additional pages. If unspecified, the max limit will be determined by the backend implementation. |
| `pageToken` | query | string | no | A page token, received from a previous `ListJobs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListJobs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatapipelinesV1ListJobsResponse`); pass its value as `pageToken`. |

### `datapipelines.projects.locations.pipelines.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location name. For example: `projects/PROJECT_ID/locations/LOCATION_ID`. |
| `filter` | query | string | no | An expression for filtering the results of the request. If unspecified, all pipelines will be returned. Multiple filters can be applied and must be comma separated. Fields eligible for filtering are: + `type`: The type of the pipeline (streaming or batch). Allowed values are `ALL`, `BATCH`, and `STREAMING`. + `status`: The activity status of the pipeline. Allowed values are `ALL`, `ACTIVE`, `ARCHIVED`, and `PAUSED`. For example, to limit results to active batch processing pipelines: type:BATCH,status:ACTIVE |
| `pageSize` | query | integer (int32) | no | The maximum number of entities to return. The service may return fewer than this value, even if there are additional pages. If unspecified, the max limit is yet to be determined by the backend implementation. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPipelines` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPipelines` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatapipelinesV1ListPipelinesResponse`); pass its value as `pageToken`. |

### `datapipelines.projects.locations.pipelines.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. \* `PROJECT_ID` can contain letters (\[A-Za-z\]), numbers (\[0-9\]), hyphens (-), colons (:), and periods (.). For more information, see Identifying projects (https://cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects). \* `LOCATION_ID` is the canonical ID for the pipeline's location. The list of available locations can be obtained by calling `google.cloud.location.Locations.ListLocations`. Note that the Data Pipelines service is not available in all regions. It depends on Cloud Scheduler, an App Engine application, so it's only available in App Engine regions (https://cloud.google.com/about/locations#region). \* `PIPELINE_ID` is the ID of the pipeline. Must be unique for the selected project and location. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `datapipelines.projects.locations.pipelines.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. |

### `datapipelines.projects.locations.pipelines.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. |

## Notes

- Generated from the Discovery document(s) v1 of `datapipelines` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datapipelines.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260614) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datapipelines.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datapipelines/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://datapipelines.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
