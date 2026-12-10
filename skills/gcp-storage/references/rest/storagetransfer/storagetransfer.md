---
source: https://storagetransfer.googleapis.com/$discovery/rest?version=v1
---

# Storage Transfer API REST API (storagetransfer)

## Signature / Usage

Base URL: `https://storagetransfer.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `storagetransfer.googleServiceAccounts.get`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/googleServiceAccounts/{projectId}`
- Returns the Google service account that is used by Storage Transfer Service to access buckets in the project where transfers run or in other projects. Each Google service account is associated with one Google Cloud project. Users should add this service account to the Google Cloud Storage bucket ACLs to grant access to Storage Transfer Service. This service account is created and owned by Storage Transfer Service and can only be used by Storage Transfer Service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleServiceAccount`

### `storagetransfer.projects.agentPools.create`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/projects/{+projectId}/agentPools`
- Creates an agent pool resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentPool`; Response: `AgentPool`

### `storagetransfer.projects.agentPools.delete`

- Versions: v1
- `DELETE https://storagetransfer.googleapis.com/v1/{+name}`
- Deletes an agent pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `storagetransfer.projects.agentPools.get`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/{+name}`
- Gets an agent pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AgentPool`

### `storagetransfer.projects.agentPools.list`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/projects/{+projectId}/agentPools`
- Lists agent pools.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAgentPoolsResponse`

### `storagetransfer.projects.agentPools.patch`

- Versions: v1
- `PATCH https://storagetransfer.googleapis.com/v1/{+name}`
- Updates an existing agent pool resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentPool`; Response: `AgentPool`

### `storagetransfer.transferJobs.create`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/transferJobs`
- Creates a transfer job that runs periodically.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TransferJob`; Response: `TransferJob`

### `storagetransfer.transferJobs.delete`

- Versions: v1
- `DELETE https://storagetransfer.googleapis.com/v1/{+jobName}`
- Deletes a transfer job. Deleting a transfer job sets its status to DELETED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `storagetransfer.transferJobs.get`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/{+jobName}`
- Gets a transfer job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TransferJob`

### `storagetransfer.transferJobs.list`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/transferJobs`
- Lists transfer jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTransferJobsResponse`

### `storagetransfer.transferJobs.patch`

- Versions: v1
- `PATCH https://storagetransfer.googleapis.com/v1/{+jobName}`
- Updates a transfer job. Updating a job's transfer spec does not affect transfer operations that are running already. \*\*Note:\*\* The job's status field can be modified using this RPC (for example, to set a job's status to DELETED, DISABLED, or ENABLED).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateTransferJobRequest`; Response: `TransferJob`

### `storagetransfer.transferJobs.run`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/{+jobName}:run`
- Starts a new operation for the specified transfer job. A `TransferJob` has a maximum of one active `TransferOperation`. If this method is called while a `TransferOperation` is active, an error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunTransferJobRequest`; Response: `Operation`

### `storagetransfer.transferOperations.cancel`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/{+name}:cancel`
- Cancels a transfer. Use the transferOperations.get method to check if the cancellation succeeded or if the operation completed despite the `cancel` request. When you cancel an operation, the currently running transfer is interrupted. For recurring transfer jobs, the next instance of the transfer job will still run. For example, if your job is configured to run every day at 1pm and you cancel Monday's operation at 1:05pm, Monday's transfer will stop. However, a transfer job will still be attempted on Tuesday. This applies only to currently running operations. If an operation is not currently running, `cancel` does nothing. \*Caution:\* Canceling a transfer job can leave your data in an unknown state. We recommend that you restore the state at both the destination and the source after the `cancel` request completes so that your data is in a consistent state. When you cancel a job, the next job computes a delta of files and may repair any inconsistent state. For instance, if you run a job every day, and today's job found 10 new files and transferred five files before you canceled the job, tomorrow's transfer operation will compute a new delta with the five files that were not copied today plus any new files discovered tomorrow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `storagetransfer.transferOperations.get`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `storagetransfer.transferOperations.list`

- Versions: v1
- `GET https://storagetransfer.googleapis.com/v1/{+name}`
- Lists transfer operations. Operations are ordered by their creation time in reverse chronological order.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `storagetransfer.transferOperations.pause`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/{+name}:pause`
- Pauses a transfer operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PauseTransferOperationRequest`; Response: `Empty`

### `storagetransfer.transferOperations.resume`

- Versions: v1
- `POST https://storagetransfer.googleapis.com/v1/{+name}:resume`
- Resumes a transfer operation that is paused.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResumeTransferOperationRequest`; Response: `Empty`

### Example request

Generated from the Discovery entry of `storagetransfer.googleServiceAccounts.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/googleServiceAccounts/PROJECT_ID HTTP/1.1
Host: storagetransfer.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `storagetransfer.googleServiceAccounts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud project that the Google service account is associated with. |

### `storagetransfer.projects.agentPools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud project that owns the agent pool. |
| `agentPoolId` | query | string | yes | Required. The ID of the agent pool to create. The `agent_pool_id` must meet the following requirements: \* Length of 128 characters or less. \* Not start with the string `goog`. \* Start with a lowercase ASCII character, followed by: \* Zero or more: lowercase Latin alphabet characters, numerals, hyphens (`-`), periods (`.`), underscores (`_`), or tildes (`~`). \* One or more numerals or lowercase ASCII characters. As expressed by the regular expression: `^(?!goog)[a-z]([a-z0-9-._~]*[a-z0-9])?$`. |

### `storagetransfer.projects.agentPools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the agent pool to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/agentPools/{agentPoolsId}`. |

### `storagetransfer.projects.agentPools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the agent pool to get. Format for this method (from its `flatPath`): `projects/{projectsId}/agentPools/{agentPoolsId}`. |

### `storagetransfer.projects.agentPools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud project that owns the job. |
| `filter` | query | string | no | An optional list of query parameters specified as JSON text in the form of: `{"agentPoolNames":["agentpool1","agentpool2",...]}` Since `agentPoolNames` support multiple values, its values must be specified with array notation. When the filter is either empty or not provided, the list returns all agent pools for the project. |
| `pageSize` | query | integer (int32) | no | The list page size. The max allowed value is `256`. |
| `pageToken` | query | string | no | The list page token. In the REST JSON response the field is `nextPageToken` (`ListAgentPoolsResponse`); pass its value as `pageToken`. |

### `storagetransfer.projects.agentPools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies a unique string that identifies the agent pool. Format: `projects/{project_id}/agentPools/{agent_pool_id}` |
| `updateMask` | query | string (google-fieldmask) | no | The field mask (https://developers.google.com/protocol-buffers/docs/reference/google.protobuf) of the fields in `agentPool` to update in this request. The following `agentPool` fields can be updated: \* display_name \* bandwidth_limit |

### `storagetransfer.transferJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `jobName` | path | string | yes | Required. The job to delete. Format for this method (from its `flatPath`): `transferJobs/{transferJobsId}`. |
| `projectId` | query | string | yes | Required. The ID of the Google Cloud project that owns the job. |

### `storagetransfer.transferJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `jobName` | path | string | yes | Required. The job to get. Format for this method (from its `flatPath`): `transferJobs/{transferJobsId}`. |
| `projectId` | query | string | yes | Required. The ID of the Google Cloud project that owns the job. |

### `storagetransfer.transferJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | yes | Required. A list of query parameters specified as JSON text in the form of: { "projectId":"my_project_id", "jobNames":\["jobid1","jobid2",...\], "jobStatuses":\["status1","status2",...\], "dataBackend":"QUERY_REPLICATION_CONFIGS", "sourceBucket":"source-bucket-name", "sinkBucket":"sink-bucket-name", } The JSON formatting in the example is for display only; provide the query parameters without spaces or line breaks. \* `projectId` is required. \* Since `jobNames` and `jobStatuses` support multiple values, their values must be specified with array notation. `jobNames` and `jobStatuses` are optional. Valid values are case-insensitive: \* ENABLED \* DISABLED \* DELETED \* Specify `"dataBackend":"QUERY_REPLICATION_CONFIGS"` to return a list of cross-bucket replication jobs. \* Limit the results to jobs from a particular bucket with `sourceBucket` and/or to a particular bucket with `sinkBucket`. |
| `pageSize` | query | integer (int32) | no | The list page size. The max allowed value is 256. |
| `pageToken` | query | string | no | The list page token. In the REST JSON response the field is `nextPageToken` (`ListTransferJobsResponse`); pass its value as `pageToken`. |

### `storagetransfer.transferJobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `jobName` | path | string | yes | Required. The name of job to update. Format for this method (from its `flatPath`): `transferJobs/{transferJobsId}`. |

### `storagetransfer.transferJobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `jobName` | path | string | yes | Required. The name of the transfer job. Format for this method (from its `flatPath`): `transferJobs/{transferJobsId}`. |

### `storagetransfer.transferOperations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `transferOperations/{transferOperationsId}`. |

### `storagetransfer.transferOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `transferOperations/{transferOperationsId}`. |

### `storagetransfer.transferOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the type being listed; must be `transferOperations`. Format for this method (from its `flatPath`): `transferOperations`. |
| `filter` | query | string | yes | Required. A list of query parameters specified as JSON text in the form of: `{"projectId":"my_project_id", "jobNames":["jobid1","jobid2",...], "jobNamePattern": "job_name_pattern", "operationNames":["opid1","opid2",...], "operationNamePattern": "operation_name_pattern", "minCreationTime": "min_creation_time", "maxCreationTime": "max_creation_time", "transferStatuses":["status1","status2",...]}` Since `jobNames`, `operationNames`, and `transferStatuses` support multiple values, they must be specified with array notation. `projectId` is the only argument that is required. If specified, `jobNamePattern` and `operationNamePattern` must match the full job or operation name respectively. '\*' is a wildcard matching 0 or more characters. `minCreationTime` and `maxCreationTime` should be timestamps encoded as a string in the RFC 3339 (https://www.ietf.org/rfc/rfc3339.txt) format. The valid values for `transferStatuses` are case-insensitive: IN_PROGRESS, PAUSED, SUCCESS, FAILED, and ABORTED. |
| `pageSize` | query | integer (int32) | no | The list page size. The max allowed value is 256. |
| `pageToken` | query | string | no | The list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `storagetransfer.transferOperations.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the transfer operation. Format for this method (from its `flatPath`): `transferOperations/{transferOperationsId}`. |

### `storagetransfer.transferOperations.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the transfer operation. Format for this method (from its `flatPath`): `transferOperations/{transferOperationsId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `storagetransfer` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/storagetransfer.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260619) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/storagetransfer.v1.json). Resources on this page: googleServiceAccounts, projects, transferJobs, transferOperations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/storagetransfer/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Source: https://storagetransfer.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
