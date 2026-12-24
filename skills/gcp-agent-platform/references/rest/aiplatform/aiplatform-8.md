---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 8/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.models.mergeVersionAliases`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:mergeVersionAliases`
- Merges a set of aliases for a Model version.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1MergeVersionAliasesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1mergeversionaliasesrequest), [`GoogleCloudAiplatformV1beta1MergeVersionAliasesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1mergeversionaliasesrequest); Response: [`GoogleCloudAiplatformV1Model` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1model), [`GoogleCloudAiplatformV1beta1Model` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1model)

### `aiplatform.projects.locations.models.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.models.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.models.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.models.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.models.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.models.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a Model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Model` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1model), [`GoogleCloudAiplatformV1beta1Model` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1model); Response: [`GoogleCloudAiplatformV1Model` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1model), [`GoogleCloudAiplatformV1beta1Model` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1model)
- Request body fields that not every version has (Discovery documents): `dataStats`, `pipelineJob` (v1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.models.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.models.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.models.updateExplanationDataset`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:updateExplanationDataset`
- Incrementally update the dataset used for an examples model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1UpdateExplanationDatasetRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1updateexplanationdatasetrequest), [`GoogleCloudAiplatformV1beta1UpdateExplanationDatasetRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1updateexplanationdatasetrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.models.upload`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/models:upload`
- Uploads a Model artifact into Vertex AI.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1UploadModelRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1uploadmodelrequest), [`GoogleCloudAiplatformV1beta1UploadModelRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1uploadmodelrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.aggregate`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/analyzedSessions:aggregate`
- Aggregates AnalyzedSessions across MonitoredAgents. To aggregate across all MonitoredAgents in a location, use the following format for the parent field: `projects/{project}/locations/{location}/monitoredAgents/-`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1aggregateanalyzedsessionsresponse), [`GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1aggregateanalyzedsessionsresponse)

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.analyzedInvocations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the details of a specific AnalyzedInvocation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1AnalyzedInvocation` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1analyzedinvocation), [`GoogleCloudAiplatformV1beta1AnalyzedInvocation` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1analyzedinvocation)

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.analyzedInvocations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/analyzedInvocations`
- Lists AnalyzedInvocations in a MonitoredAgent's AnalyzedSession.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListAnalyzedInvocationsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listanalyzedinvocationsresponse), [`GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listanalyzedinvocationsresponse)

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the details of a specific AnalyzedSession.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1AnalyzedSession` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1analyzedsession), [`GoogleCloudAiplatformV1beta1AnalyzedSession` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1analyzedsession)

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/analyzedSessions`
- Lists AnalyzedSessions in a MonitoredAgent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListAnalyzedSessionsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listanalyzedsessionsresponse), [`GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listanalyzedsessionsresponse)

### `aiplatform.projects.locations.monitoredAgents.clearTrainingData`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:clearTrainingData`
- Clears (purges) the trained model artifacts derived from a MonitoredAgent's data. The purged model is rebuilt by the next scheduled training run. To clear every MonitoredAgent in a location's scope, use the `-` wildcard agent segment for the name field: `projects/{project}/locations/{location}/monitoredAgents/-` This is the on-demand data-deletion path for customers who have deleted the underlying logs / observability data a model was trained on. It deletes only the derived model artifacts (it does NOT delete the scope or stop monitoring). To stop monitoring an agent entirely, disable it via DisableMonitoredAgent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ClearTrainingDataRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cleartrainingdatarequest), [`GoogleCloudAiplatformV1beta1ClearTrainingDataRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cleartrainingdatarequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.monitoredAgents.disable`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:disable`
- Disables a specific MonitoredAgent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DisableMonitoredAgentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1disablemonitoredagentrequest), [`GoogleCloudAiplatformV1beta1DisableMonitoredAgentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1disablemonitoredagentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.monitoredAgents.enable`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:enable`
- Enables a specific MonitoredAgent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1EnableMonitoredAgentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1enablemonitoredagentrequest), [`GoogleCloudAiplatformV1beta1EnableMonitoredAgentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1enablemonitoredagentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.monitoredAgents.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the details of a specific MonitoredAgent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1MonitoredAgent` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1monitoredagent), [`GoogleCloudAiplatformV1beta1MonitoredAgent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1monitoredagent)

### `aiplatform.projects.locations.monitoredAgents.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/monitoredAgents`
- Lists MonitoredAgents in a specific Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListMonitoredAgentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listmonitoredagentsresponse), [`GoogleCloudAiplatformV1beta1ListMonitoredAgentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listmonitoredagentsresponse)

### `aiplatform.projects.locations.nasJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a NasJob. Starts asynchronous cancellation on the NasJob. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use JobService.GetNasJob or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the NasJob is not deleted; instead it becomes a job with a NasJob.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`, and NasJob.state is set to `CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelNasJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelnasjobrequest), [`GoogleCloudAiplatformV1beta1CancelNasJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelnasjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.nasJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/nasJobs`
- Creates a NasJob
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1NasJob` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1nasjob), [`GoogleCloudAiplatformV1beta1NasJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1nasjob); Response: [`GoogleCloudAiplatformV1NasJob` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1nasjob), [`GoogleCloudAiplatformV1beta1NasJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1nasjob)

### `aiplatform.projects.locations.nasJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a NasJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.nasJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a NasJob
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1NasJob` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1nasjob), [`GoogleCloudAiplatformV1beta1NasJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1nasjob)

### `aiplatform.projects.locations.nasJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/nasJobs`
- Lists NasJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListNasJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listnasjobsresponse), [`GoogleCloudAiplatformV1beta1ListNasJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listnasjobsresponse)

### `aiplatform.projects.locations.nasJobs.nasTrialDetails.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a NasTrialDetail.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1NasTrialDetail` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1nastrialdetail), [`GoogleCloudAiplatformV1beta1NasTrialDetail` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1nastrialdetail)

### `aiplatform.projects.locations.nasJobs.nasTrialDetails.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/nasTrialDetails`
- List top NasTrialDetails of a NasJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListNasTrialDetailsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listnastrialdetailsresponse), [`GoogleCloudAiplatformV1beta1ListNasTrialDetailsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listnastrialdetailsresponse)

### `aiplatform.projects.locations.notebookExecutionJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/notebookExecutionJobs`
- Creates a NotebookExecutionJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1NotebookExecutionJob` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookexecutionjob), [`GoogleCloudAiplatformV1beta1NotebookExecutionJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookexecutionjob); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookExecutionJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a NotebookExecutionJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookExecutionJobs.generateAccessToken`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:generateAccessToken`
- Internal only: Called from Compute Engine instance to obtain EUC for owner Anonymous access: authenticates caller using VM identity JWT. Design doc: (internal link)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest`; Response: `GoogleCloudAiplatformV1beta1GenerateAccessTokenResponse`

### `aiplatform.projects.locations.notebookExecutionJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a NotebookExecutionJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1NotebookExecutionJob` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookexecutionjob), [`GoogleCloudAiplatformV1beta1NotebookExecutionJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookexecutionjob)

### `aiplatform.projects.locations.notebookExecutionJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/notebookExecutionJobs`
- Lists NotebookExecutionJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListNotebookExecutionJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listnotebookexecutionjobsresponse), [`GoogleCloudAiplatformV1beta1ListNotebookExecutionJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listnotebookexecutionjobsresponse)

### `aiplatform.projects.locations.notebookExecutionJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookExecutionJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookExecutionJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookExecutionJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.notebookExecutionJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookExecutionJobs.reportEvent`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:reportEvent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ReportExecutionEventRequest`; Response: `GoogleCloudAiplatformV1beta1ReportExecutionEventResponse`

### `aiplatform.projects.locations.notebookRuntimeTemplates.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/notebookRuntimeTemplates`
- Creates a NotebookRuntimeTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1NotebookRuntimeTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookruntimetemplate), [`GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookruntimetemplate); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimeTemplates.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a NotebookRuntimeTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimeTemplates.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a NotebookRuntimeTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1NotebookRuntimeTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookruntimetemplate), [`GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookruntimetemplate)

### `aiplatform.projects.locations.notebookRuntimeTemplates.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.notebookRuntimeTemplates.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/notebookRuntimeTemplates`
- Lists NotebookRuntimeTemplates in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListNotebookRuntimeTemplatesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listnotebookruntimetemplatesresponse), [`GoogleCloudAiplatformV1beta1ListNotebookRuntimeTemplatesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listnotebookruntimetemplatesresponse)

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimeTemplates.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a NotebookRuntimeTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1NotebookRuntimeTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookruntimetemplate), [`GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookruntimetemplate); Response: [`GoogleCloudAiplatformV1NotebookRuntimeTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookruntimetemplate), [`GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookruntimetemplate)

### `aiplatform.projects.locations.notebookRuntimeTemplates.setDefault`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/notebookRuntimeTemplates:setDefault`
- Sets the default NotebookRuntimeTemplate for a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1setdefaultnotebookruntimetemplaterequest), [`GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1setdefaultnotebookruntimetemplaterequest); Response: [`GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1setdefaultnotebookruntimetemplateresponse), [`GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1setdefaultnotebookruntimetemplateresponse)

### `aiplatform.projects.locations.notebookRuntimeTemplates.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.notebookRuntimeTemplates.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.notebookRuntimes.assign`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/notebookRuntimes:assign`
- Assigns a NotebookRuntime to a user for a particular Notebook file. This method will either returns an existing assignment or generates a new one.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AssignNotebookRuntimeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1assignnotebookruntimerequest), [`GoogleCloudAiplatformV1beta1AssignNotebookRuntimeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1assignnotebookruntimerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a NotebookRuntime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.generateAccessToken`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:generateAccessToken`
- Internal only: Called from Compute Engine instance to obtain EUC for owner Anonymous access: authenticates caller using VM identity JWT. Design doc: (internal link)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest`; Response: `GoogleCloudAiplatformV1beta1GenerateAccessTokenResponse`

### `aiplatform.projects.locations.notebookRuntimes.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a NotebookRuntime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1NotebookRuntime` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1notebookruntime), [`GoogleCloudAiplatformV1beta1NotebookRuntime` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1notebookruntime)

### `aiplatform.projects.locations.notebookRuntimes.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/notebookRuntimes`
- Lists NotebookRuntimes in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListNotebookRuntimesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listnotebookruntimesresponse), [`GoogleCloudAiplatformV1beta1ListNotebookRuntimesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listnotebookruntimesresponse)

### `aiplatform.projects.locations.notebookRuntimes.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookRuntimes.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.notebookRuntimes.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.notebookRuntimes.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.reportEvent`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:reportEvent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ReportRuntimeEventRequest`; Response: `GoogleCloudAiplatformV1beta1ReportRuntimeEventResponse`

### `aiplatform.projects.locations.notebookRuntimes.start`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:start`
- Starts a NotebookRuntime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StartNotebookRuntimeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1startnotebookruntimerequest), [`GoogleCloudAiplatformV1beta1StartNotebookRuntimeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1startnotebookruntimerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.stop`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:stop`
- Stops a NotebookRuntime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StopNotebookRuntimeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1stopnotebookruntimerequest), [`GoogleCloudAiplatformV1beta1StopNotebookRuntimeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1stopnotebookruntimerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.notebookRuntimes.upgrade`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:upgrade`
- Upgrades a NotebookRuntime.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1UpgradeNotebookRuntimeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1upgradenotebookruntimerequest), [`GoogleCloudAiplatformV1beta1UpgradeNotebookRuntimeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1upgradenotebookruntimerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.activate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:activate`
- Activates an OnlineEvaluator.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ActivateOnlineEvaluatorRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1activateonlineevaluatorrequest), [`GoogleCloudAiplatformV1beta1ActivateOnlineEvaluatorRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1activateonlineevaluatorrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/onlineEvaluators`
- Creates an OnlineEvaluator in the given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1OnlineEvaluator` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1onlineevaluator), [`GoogleCloudAiplatformV1beta1OnlineEvaluator` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1onlineevaluator); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes an OnlineEvaluator.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of an OnlineEvaluator.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1OnlineEvaluator` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1onlineevaluator), [`GoogleCloudAiplatformV1beta1OnlineEvaluator` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1onlineevaluator)

### `aiplatform.projects.locations.onlineEvaluators.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/onlineEvaluators`
- Lists the OnlineEvaluators for the given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListOnlineEvaluatorsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listonlineevaluatorsresponse), [`GoogleCloudAiplatformV1beta1ListOnlineEvaluatorsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listonlineevaluatorsresponse)

### `aiplatform.projects.locations.onlineEvaluators.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.onlineEvaluators.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.onlineEvaluators.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.onlineEvaluators.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the fields of an OnlineEvaluator.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1OnlineEvaluator` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1onlineevaluator), [`GoogleCloudAiplatformV1beta1OnlineEvaluator` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-20.md#googlecloudaiplatformv1beta1onlineevaluator); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.onlineEvaluators.suspend`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:suspend`
- Suspends an OnlineEvaluator. When an OnlineEvaluator is suspended, it won't run any evaluations until it is activated again.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SuspendOnlineEvaluatorRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1suspendonlineevaluatorrequest), [`GoogleCloudAiplatformV1beta1SuspendOnlineEvaluatorRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1suspendonlineevaluatorrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/persistentResources`
- Creates a PersistentResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PersistentResource` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1persistentresource), [`GoogleCloudAiplatformV1beta1PersistentResource` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1persistentresource); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a PersistentResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a PersistentResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1PersistentResource` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1persistentresource), [`GoogleCloudAiplatformV1beta1PersistentResource` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1persistentresource)

### `aiplatform.projects.locations.persistentResources.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/persistentResources`
- Lists PersistentResources in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListPersistentResourcesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listpersistentresourcesresponse), [`GoogleCloudAiplatformV1beta1ListPersistentResourcesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listpersistentresourcesresponse)

### `aiplatform.projects.locations.persistentResources.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.persistentResources.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.persistentResources.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.persistentResources.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a PersistentResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PersistentResource` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1persistentresource), [`GoogleCloudAiplatformV1beta1PersistentResource` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1persistentresource); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.persistentResources.reboot`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:reboot`
- Reboots a PersistentResource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RebootPersistentResourceRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1rebootpersistentresourcerequest), [`GoogleCloudAiplatformV1beta1RebootPersistentResourceRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1rebootpersistentresourcerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.pipelineJobs.batchCancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/pipelineJobs:batchCancel`
- Batch cancel PipelineJobs. Firstly the server will check if all the jobs are in non-terminal states, and skip the jobs that are already terminated. If the operation failed, none of the pipeline jobs are cancelled. The server will poll the states of all the pipeline jobs periodically to check the cancellation status. This operation will return an LRO.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchCancelPipelineJobsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcancelpipelinejobsrequest), [`GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcancelpipelinejobsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.pipelineJobs.batchDelete`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/pipelineJobs:batchDelete`
- Batch deletes PipelineJobs The Operation is atomic. If it fails, none of the PipelineJobs are deleted. If it succeeds, all of the PipelineJobs are deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchDeletePipelineJobsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchdeletepipelinejobsrequest), [`GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchdeletepipelinejobsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.pipelineJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a PipelineJob. Starts asynchronous cancellation on the PipelineJob. The server makes a best effort to cancel the pipeline, but success is not guaranteed. Clients can use PipelineService.GetPipelineJob or other methods to check whether the cancellation succeeded or whether the pipeline completed despite cancellation. On successful cancellation, the PipelineJob is not deleted; instead it becomes a pipeline with a PipelineJob.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`, and PipelineJob.state is set to `CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelPipelineJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelpipelinejobrequest), [`GoogleCloudAiplatformV1beta1CancelPipelineJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelpipelinejobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.pipelineJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/pipelineJobs`
- Creates a PipelineJob. A PipelineJob will run immediately when created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PipelineJob` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pipelinejob), [`GoogleCloudAiplatformV1beta1PipelineJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pipelinejob); Response: [`GoogleCloudAiplatformV1PipelineJob` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pipelinejob), [`GoogleCloudAiplatformV1beta1PipelineJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pipelinejob)
- Request body fields that not every version has (Discovery documents): `originalPipelineJobId`, `pipelineTaskRerunConfigs` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `satisfiesPzi`, `satisfiesPzs` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `aiplatform.projects.locations.pipelineJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a PipelineJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.pipelineJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a PipelineJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1PipelineJob` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pipelinejob), [`GoogleCloudAiplatformV1beta1PipelineJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pipelinejob)

### `aiplatform.projects.locations.pipelineJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/pipelineJobs`
- Lists PipelineJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListPipelineJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listpipelinejobsresponse), [`GoogleCloudAiplatformV1beta1ListPipelineJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listpipelinejobsresponse)

### `aiplatform.projects.locations.pipelineJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.pipelineJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.pipelineJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.pipelineJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.pipelineJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.publishers.files.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the given file. Returns the deleted file's ID rather than an empty body. See `DeleteFileResponse`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1DeleteFileResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1deletefileresponse), [`GoogleCloudAiplatformV1beta1DeleteFileResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1deletefileresponse)

### `aiplatform.projects.locations.publishers.files.download`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/content`
- Downloads the contents of the given file. Only files marked `downloadable` can be retrieved this way; user-uploaded files are not downloadable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1DownloadFileResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1downloadfileresponse), [`GoogleCloudAiplatformV1beta1DownloadFileResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1downloadfileresponse)

### `aiplatform.projects.locations.publishers.files.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the metadata for the given file.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ClaudeFile` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1claudefile), [`GoogleCloudAiplatformV1beta1ClaudeFile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1claudefile)

### `aiplatform.projects.locations.publishers.files.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/publishers/{publishersId}/files`
- Lists the files owned by the requesting project and location. Supports two mutually exclusive modes: paginated listing via an opaque `page` cursor, or batch fetch by `ids`. See `ListFilesRequest`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListFilesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listfilesresponse), [`GoogleCloudAiplatformV1beta1ListFilesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listfilesresponse)

### `aiplatform.projects.locations.publishers.files.upload`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/publishers/{publishersId}/files`
- Uploads a file that can be referenced by ID from subsequent Claude model requests.
- Media upload (simple): `POST https://aiplatform.googleapis.com/upload/v1/{+parent}/publishers/{publishersId}/files` with `uploadType=media` (the body is the file content only) or `uploadType=multipart` (a `multipart/related` body with the JSON metadata part followed by the content part)
- Media upload limits: accepted media types: `*/*`; maximum size: 524288000 bytes
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CreateFileRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1createfilerequest), [`GoogleCloudAiplatformV1beta1CreateFileRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1createfilerequest); Response: [`GoogleCloudAiplatformV1ClaudeFile` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1claudefile), [`GoogleCloudAiplatformV1beta1ClaudeFile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1claudefile)

### `aiplatform.projects.locations.publishers.models.batchEmbedContents`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:batchEmbedContents`
- Generates embeddings directly from multiple contents.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1BatchEmbedContentsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchembedcontentsrequest), [`GoogleCloudAiplatformV1beta1BatchEmbedContentsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchembedcontentsrequest); Response: [`GoogleCloudAiplatformV1BatchEmbedContentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchembedcontentsresponse), [`GoogleCloudAiplatformV1beta1BatchEmbedContentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchembedcontentsresponse)

### `aiplatform.projects.locations.publishers.models.computeTokens`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:computeTokens`
- Return a list of tokens based on the input text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ComputeTokensRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1computetokensrequest), [`GoogleCloudAiplatformV1beta1ComputeTokensRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1computetokensrequest); Response: [`GoogleCloudAiplatformV1ComputeTokensResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1computetokensresponse), [`GoogleCloudAiplatformV1beta1ComputeTokensResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1computetokensresponse)

### `aiplatform.projects.locations.publishers.models.countTokens`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:countTokens`
- Perform a token counting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CountTokensRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1counttokensrequest), [`GoogleCloudAiplatformV1beta1CountTokensRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1counttokensrequest); Response: [`GoogleCloudAiplatformV1CountTokensResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1counttokensresponse), [`GoogleCloudAiplatformV1beta1CountTokensResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1counttokensresponse)

### `aiplatform.projects.locations.publishers.models.embedContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:embedContent`
- Embed content with multimodal inputs.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1EmbedContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1embedcontentrequest), [`GoogleCloudAiplatformV1beta1EmbedContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1embedcontentrequest); Response: [`GoogleCloudAiplatformV1EmbedContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1embedcontentresponse), [`GoogleCloudAiplatformV1beta1EmbedContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1embedcontentresponse)

### `aiplatform.projects.locations.publishers.models.export`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/{+name}:export`
- Exports a publisher model to a user provided Google Cloud Storage bucket.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ExportPublisherModelRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.publishers.models.fetchPredictOperation`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:fetchPredictOperation`
- Fetch an asynchronous online prediction operation.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1FetchPredictOperationRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1fetchpredictoperationrequest), [`GoogleCloudAiplatformV1beta1FetchPredictOperationRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1fetchpredictoperationrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.publishers.models.fetchPublisherModelConfig`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}:fetchPublisherModelConfig`
- Fetches the configs of publisher models.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1PublisherModelConfig`

### `aiplatform.projects.locations.publishers.models.generateContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:generateContent`
- Generate content with multimodal inputs.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1GenerateContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentrequest), [`GoogleCloudAiplatformV1beta1GenerateContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentrequest); Response: [`GoogleCloudAiplatformV1GenerateContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentresponse), [`GoogleCloudAiplatformV1beta1GenerateContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentresponse)

### `aiplatform.projects.locations.publishers.models.getIamPolicy`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.publishers.models.invoke.invoke`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}/invoke/{+invokeId}`
- Forwards arbitrary HTTP requests for both streaming and non-streaming cases. To use this method, invoke_route_prefix must be set to allow the paths that will be specified in the request.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1InvokeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1invokerequest), [`GoogleCloudAiplatformV1beta1InvokeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1invokerequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.models.predict`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:predict`
-
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1PredictRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictrequest), [`GoogleCloudAiplatformV1beta1PredictRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictrequest); Response: [`GoogleCloudAiplatformV1PredictResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictresponse), [`GoogleCloudAiplatformV1beta1PredictResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictresponse)

### `aiplatform.projects.locations.publishers.models.predictLongRunning`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:predictLongRunning`
-
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1PredictLongRunningRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictlongrunningrequest), [`GoogleCloudAiplatformV1beta1PredictLongRunningRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictlongrunningrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.publishers.models.rawPredict`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:rawPredict`
- Perform an online prediction with an arbitrary HTTP payload. The response includes the following HTTP headers: \* `X-Vertex-AI-Endpoint-Id`: ID of the Endpoint that served this prediction. \* `X-Vertex-AI-Deployed-Model-Id`: ID of the Endpoint's DeployedModel that served this prediction.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1RawPredictRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1rawpredictrequest), [`GoogleCloudAiplatformV1beta1RawPredictRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1rawpredictrequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.models.serverStreamingPredict`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:serverStreamingPredict`
- Perform a server-side streaming online prediction request for Vertex LLM streaming.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1StreamingPredictRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamingpredictrequest), [`GoogleCloudAiplatformV1beta1StreamingPredictRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamingpredictrequest); Response: [`GoogleCloudAiplatformV1StreamingPredictResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamingpredictresponse), [`GoogleCloudAiplatformV1beta1StreamingPredictResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamingpredictresponse)

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.models.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/models/MODEL/operations/OPERATION HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.models.mergeVersionAliases` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model version to merge aliases, with a version ID explicitly included. Example: `projects/{project}/locations/{location}/models/{model}@1234` |

### `aiplatform.projects.locations.models.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.models.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.models.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.models.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.models.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.models.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Model. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. For the `FieldMask` definition, see google.protobuf.FieldMask. |

### `aiplatform.projects.locations.models.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |

### `aiplatform.projects.locations.models.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.models.updateExplanationDataset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The resource name of the Model to update. Format: `projects/{project}/locations/{location}/models/{model}` |

### `aiplatform.projects.locations.models.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location into which to upload the Model. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.aggregate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent MonitoredAgent resource. Use the `-` wildcard for the monitored_agent segment to aggregate across multiple agents in the location. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |
| `filter` | query | string | no | Optional. Filter expression restricting which AnalyzedSessions are included in the aggregation. Supports a subset of the `ListAnalyzedSessionsRequest.filter` grammar: a closed `detection_time` window with both bounds required. The `severity` clause is not supported here. If empty, the aggregation covers the last 3 days. Example: detection_time >= "2024-01-01T00:00:00Z" AND detection_time <= "2024-01-08T00:00:00Z" |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100; values above 100 will be coerced to 100. If unspecified, at most 10 MonitoredAgents will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.analyzedInvocations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AnalyzedInvocation resource. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}/analyzedSessions/{analyzed_session}/analyzedInvocations/{analyzed_invocation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/monitoredAgents/{monitoredAgentsId}/analyzedSessions/{analyzedSessionsId}/analyzedInvocations/{analyzedInvocationsId}`. |

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.analyzedInvocations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent AnalyzedSession resource. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}/analyzedSessions/{analyzed_session}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of analyzed invocations to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAnalyzedInvocations` call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListAnalyzedInvocationsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AnalyzedSession resource. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}/analyzedSessions/{analyzed_session}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/monitoredAgents/{monitoredAgentsId}/analyzedSessions/{analyzedSessionsId}`. |
| `view` | query | string enum | no | Optional. Resource view to control which fields are returned. Values: `ANALYZED_SESSION_VIEW_UNSPECIFIED`, `ANALYZED_SESSION_VIEW_BASIC`, `ANALYZED_SESSION_VIEW_FULL`. |

### `aiplatform.projects.locations.monitoredAgents.analyzedSessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent MonitoredAgent resource. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |
| `filter` | query | string | no | Optional. Filter expression restricting which AnalyzedSessions are returned. Supports a subset of AIP-160: a closed `detection_time` window (both bounds required), an equality on `severity`, an equality on `agent_type`, and an equality on `session_id`, joined by `AND`. Each clause is optional, may appear at most once, and may appear in any order. The `severity` value is the \*\*canonical\*\* `Severity` enum name -- `SEVERITY_CRITICAL`, `SEVERITY_HIGH`, `SEVERITY_MEDIUM` or `SEVERITY_LOW`. Short forms such as `"CRITICAL"` are rejected, as is `SEVERITY_UNSPECIFIED`. It matches sessions whose \*maximum\* severity equals that bucket: a session that fires at both LOW and CRITICAL matches `severity = "SEVERITY_CRITICAL"`, not `severity = "SEVERITY_LOW"`. The `agent_type` value is the canonical `AgentResource.AgentType` enum name -- `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AWS`, `AZURE`, `AGENT_TYPE_OTHER` or `AGENT_TYPE_UNSPECIFIED` -- and matches sessions run by an agent on that runtime. Unlike `severity`, `agent_type` accepts its `UNSPECIFIED` value. The two are not analogous: a session always has a computed severity bucket, so `SEVERITY_UNSPECIFIED` is never returned and filtering on it could only match nothing. `AGENT_TYPE_UNSPECIFIED` \*is\* returned -- it is what `AnalyzedSession.agent_type` reports for an agent whose runtime was never recorded -- so it must remain filterable. The `session_id` value is a case-sensitive exact match (no substring or prefix matching) on `AnalyzedSession.session_id`. Unlike `severity` and `agent_type` it is not a closed enum, so any non-empty value is accepted; an empty value (`session_id = ""`) is rejected rather than treated as "no filter". Example (time window, severity and runtime): detection_time >= "2024-01-01T00:00:00Z" AND detection_time <= "2024-01-08T00:00:00Z" AND severity = "SEVERITY_CRITICAL" AND agent_type = "CLOUD_RUN_SERVICE" If empty, results are restricted to the last 7 days with no severity, runtime, or session restriction. Other fields, additional operators, set membership (`IN`), and boolean combinations (`OR`, `NOT`, parentheses) are not yet supported. |
| `orderBy` | query | string | no | Optional. Comma-separated list of fields to sort by, following AIP-132 syntax. The default sort direction is ascending; append " desc" to a field to sort descending. Supported fields (any other field yields INVALID_ARGUMENT): \* `latest_detection_time` - the session's most-recent flagged detection time. `latest_detection_time desc` puts the newest sessions first. \* `max_severity_rank` - the session's bucketed maximum severity, ranked LOW=1 < MEDIUM=2 < HIGH=3 < CRITICAL=4. `max_severity_rank desc` puts the most-severe sessions first. \* `agent_display_name` - the MonitoredAgent's display name. Sorted as a STRING (case-sensitive, code-point order). If empty, defaults to `latest_detection_time desc`. Multi-field sort (for example, `max_severity_rank desc, latest_detection_time desc`) is supported. The `order_by` value MUST match the value used on the call that minted any supplied `page_token` (AIP-158). Mismatches yield INVALID_ARGUMENT. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of analyzed sessions to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAnalyzedSessions` call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListAnalyzedSessionsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. Resource view to control which fields are returned. Values: `ANALYZED_SESSION_VIEW_UNSPECIFIED`, `ANALYZED_SESSION_VIEW_BASIC`, `ANALYZED_SESSION_VIEW_FULL`. |

### `aiplatform.projects.locations.monitoredAgents.clearTrainingData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The MonitoredAgent whose trained model artifacts to purge. Use the `-` wildcard agent segment to purge every MonitoredAgent in the scope. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |

### `aiplatform.projects.locations.monitoredAgents.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the MonitoredAgent resource to be disabled. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |

### `aiplatform.projects.locations.monitoredAgents.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the MonitoredAgent resource to be enabled. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |

### `aiplatform.projects.locations.monitoredAgents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the MonitoredAgent resource. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/monitoredAgents/{monitoredAgentsId}`. |

### `aiplatform.projects.locations.monitoredAgents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the MonitoredAgents from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An AIP-160 filter, currently restricted to a single equality predicate on `state`. The value must be the exact, case-sensitive name of a `MonitoredAgent.EnablementState` value: `ACTIVE`, `DISABLED`, `ENABLING`, or `ENABLEMENT_STATE_UNSPECIFIED`. A blank or absent filter returns every MonitoredAgent in the parent regardless of state; any other value returns `INVALID_ARGUMENT`. Example: state = ACTIVE |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100; values above 100 will be coerced to 100. If unspecified, at most 10 MonitoredAgents will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListMonitoredAgentsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.nasJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NasJob to cancel. Format: `projects/{project}/locations/{location}/nasJobs/{nas_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nasJobs/{nasJobsId}`. |

### `aiplatform.projects.locations.nasJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the NasJob in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.nasJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NasJob resource to be deleted. Format: `projects/{project}/locations/{location}/nasJobs/{nas_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nasJobs/{nasJobsId}`. |

### `aiplatform.projects.locations.nasJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NasJob resource. Format: `projects/{project}/locations/{location}/nasJobs/{nas_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nasJobs/{nasJobsId}`. |

### `aiplatform.projects.locations.nasJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the NasJobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `state` supports `=`, `!=` comparisons. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job\_\*"` * `state!="JOB_STATE_FAILED" OR display_name="my_job"` * `NOT display_name="my_job"` * `create_time>"2021-05-18T00:00:00Z"` * `labels.keyA=valueA` * `labels.keyB:\*\` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListNasJobsResponse.next_page_token of the previous JobService.ListNasJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListNasJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.nasJobs.nasTrialDetails.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NasTrialDetail resource. Format: `projects/{project}/locations/{location}/nasJobs/{nas_job}/nasTrialDetails/{nas_trial_detail}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nasJobs/{nasJobsId}/nasTrialDetails/{nasTrialDetailsId}`. |

### `aiplatform.projects.locations.nasJobs.nasTrialDetails.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the NasJob resource. Format: `projects/{project}/locations/{location}/nasJobs/{nas_job}` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListNasTrialDetailsResponse.next_page_token of the previous JobService.ListNasTrialDetails call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListNasTrialDetailsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.notebookExecutionJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the NotebookExecutionJob. Format: `projects/{project}/locations/{location}` |
| `notebookExecutionJobId` | query | string | no | Optional. User specified ID for the NotebookExecutionJob. |

### `aiplatform.projects.locations.notebookExecutionJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookExecutionJob resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}`. |

### `aiplatform.projects.locations.notebookExecutionJobs.generateAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource requesting the OAuth2 token. Format: `projects/{project}/locations/{location}/notebookRuntimes/{notebook_runtime}` `projects/{project}/locations/{location}/notebookExecutionJobs/{notebook_execution_job}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}`. In the text, `projects/{project}/locations/{location}/notebookRuntimes/{notebook_runtime}` (route of `aiplatform.projects.locations.notebookRuntimes.generateAccessToken`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.notebookExecutionJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookExecutionJob resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}`. |
| `view` | query | string enum | no | Optional. The NotebookExecutionJob view. Defaults to BASIC. Values: `NOTEBOOK_EXECUTION_JOB_VIEW_UNSPECIFIED`, `NOTEBOOK_EXECUTION_JOB_VIEW_BASIC`, `NOTEBOOK_EXECUTION_JOB_VIEW_FULL`. |

### `aiplatform.projects.locations.notebookExecutionJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the NotebookExecutionJobs. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. For field names both snake_case and camelCase are supported. \* `notebookExecutionJob` supports = and !=. `notebookExecutionJob` represents the NotebookExecutionJob ID. \* `displayName` supports = and != and regex. \* `schedule` supports = and != and regex. Some examples: \* `notebookExecutionJob="123"` \* `notebookExecutionJob="my-execution-job"` \* `displayName="myDisplayName"` and `displayName=~"myDisplayNameRegex"` |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `display_name` \* `create_time` \* `update_time` Example: `display_name, create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListNotebookExecutionJobsResponse.next_page_token of the previous NotebookService.ListNotebookExecutionJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListNotebookExecutionJobsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The NotebookExecutionJob view. Defaults to BASIC. Values: `NOTEBOOK_EXECUTION_JOB_VIEW_UNSPECIFIED`, `NOTEBOOK_EXECUTION_JOB_VIEW_BASIC`, `NOTEBOOK_EXECUTION_JOB_VIEW_FULL`. |

### `aiplatform.projects.locations.notebookExecutionJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookExecutionJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookExecutionJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookExecutionJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.notebookExecutionJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.notebookExecutionJobs.reportEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookExecutionJob resource. Format: `projects/{project}/locations/{location}/notebookExecutionJobs/{notebook_execution_jobs}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookExecutionJobs/{notebookExecutionJobsId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the NotebookRuntimeTemplate. Format: `projects/{project}/locations/{location}` |
| `notebookRuntimeTemplateId` | query | string | no | Optional. User specified ID for the notebook runtime template. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntimeTemplate resource to be deleted. Format: `projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntimeTemplate resource. Format: `projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.notebookRuntimeTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the NotebookRuntimeTemplates. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. For field names both snake_case and camelCase are supported. \* `notebookRuntimeTemplate` supports = and !=. `notebookRuntimeTemplate` represents the NotebookRuntimeTemplate ID, i.e. the last segment of the NotebookRuntimeTemplate's resource name. \* `display_name` supports = and != \* `labels` supports general map functions that is: \* `labels.key=value` - key:value equality \* `labels.key:* or labels:key - key existence * A key including a space must be quoted. `labels."a key"`. * `notebookRuntimeType` supports = and !=. notebookRuntimeType enum: [USER_DEFINED, ONE_CLICK]. * `machineType` supports = and !=. * `acceleratorType` supports = and !=. Some examples: * `notebookRuntimeTemplate=notebookRuntimeTemplate123` * `displayName="myDisplayName"` * `labels.myKey="myValue"` * `notebookRuntimeType=USER_DEFINED` * `machineType=e2-standard-4` * `acceleratorType=NVIDIA_TESLA_T4\` |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `display_name` \* `create_time` \* `update_time` Example: `display_name, create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListNotebookRuntimeTemplatesResponse.next_page_token of the previous NotebookService.ListNotebookRuntimeTemplates call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListNotebookRuntimeTemplatesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to read. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.notebookRuntimeTemplates.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the NotebookRuntimeTemplate. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. For the `FieldMask` definition, see google.protobuf.FieldMask. Input format: `{paths: "${updated_field}"}` Updatable fields: \* `encryption_spec.kms_key_name` \* `display_name` \* `software_config.post_startup_script_config.post_startup_script` \* `software_config.post_startup_script_config.post_startup_script_url` \* `software_config.post_startup_script_config.post_startup_script_behavior` \* `software_config.env` \* `software_config.colab_image.release_name` \* `software_config.custom_container_config.image_uri`. In the REST URL, send each path in lowerCamelCase: `encryptionSpec.kmsKeyName`, `displayName`, `softwareConfig.postStartupScriptConfig.postStartupScript`, `softwareConfig.postStartupScriptConfig.postStartupScriptUrl`, `softwareConfig.postStartupScriptConfig.postStartupScriptBehavior`, `softwareConfig.env`, `softwareConfig.colabImage.releaseName`, `softwareConfig.customContainerConfig.imageUri` (see Notes). |

### `aiplatform.projects.locations.notebookRuntimeTemplates.setDefault` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to set the default NotebookRuntimeTemplate. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.notebookRuntimeTemplates.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |

### `aiplatform.projects.locations.notebookRuntimeTemplates.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.notebookRuntimes.assign` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to get the NotebookRuntime assignment. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.notebookRuntimes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource to be deleted. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.notebookRuntimes.generateAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource requesting the OAuth2 token. Format: `projects/{project}/locations/{location}/notebookRuntimes/{notebook_runtime}` `projects/{project}/locations/{location}/notebookExecutionJobs/{notebook_execution_job}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. In the text, `projects/{project}/locations/{location}/notebookExecutionJobs/{notebook_execution_job}` (route of `aiplatform.projects.locations.notebookExecutionJobs.generateAccessToken`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.notebookRuntimes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.notebookRuntimes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the NotebookRuntimes. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. For field names both snake_case and camelCase are supported. \* `notebookRuntime` supports = and !=. `notebookRuntime` represents the NotebookRuntime ID, i.e. the last segment of the NotebookRuntime's resource name. \* `displayName` supports = and != and regex. \* `notebookRuntimeTemplate` supports = and !=. `notebookRuntimeTemplate` represents the NotebookRuntimeTemplate ID, i.e. the last segment of the NotebookRuntimeTemplate's resource name. \* `healthState` supports = and !=. healthState enum: \[HEALTHY, UNHEALTHY, HEALTH_STATE_UNSPECIFIED\]. \* `runtimeState` supports = and !=. runtimeState enum: \[RUNTIME_STATE_UNSPECIFIED, RUNNING, BEING_STARTED, BEING_STOPPED, STOPPED, BEING_UPGRADED, ERROR, INVALID\]. \* `runtimeUser` supports = and !=. \* API version is UI only: `uiState` supports = and !=. uiState enum: \[UI_RESOURCE_STATE_UNSPECIFIED, UI_RESOURCE_STATE_BEING_CREATED, UI_RESOURCE_STATE_ACTIVE, UI_RESOURCE_STATE_BEING_DELETED, UI_RESOURCE_STATE_CREATION_FAILED\]. \* `notebookRuntimeType` supports = and !=. notebookRuntimeType enum: \[USER_DEFINED, ONE_CLICK\]. \* `machineType` supports = and !=. \* `acceleratorType` supports = and !=. Some examples: \* `notebookRuntime="notebookRuntime123"` \* `displayName="myDisplayName"` and `displayName=~"myDisplayNameRegex"` \* `notebookRuntimeTemplate="notebookRuntimeTemplate321"` \* `healthState=HEALTHY` \* `runtimeState=RUNNING` \* `runtimeUser="test@google.com"` \* `uiState=UI_RESOURCE_STATE_BEING_DELETED` \* `notebookRuntimeType=USER_DEFINED` \* `machineType=e2-standard-4` \* `acceleratorType=NVIDIA_TESLA_T4` |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `display_name` \* `create_time` \* `update_time` Example: `display_name, create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListNotebookRuntimesResponse.next_page_token of the previous NotebookService.ListNotebookRuntimes call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListNotebookRuntimesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to read. |

### `aiplatform.projects.locations.notebookRuntimes.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimes.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimes.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.notebookRuntimes.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.notebookRuntimes.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.notebookRuntimes.reportEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource. Format: `projects/{project}/locations/{location}/notebookRuntimes/{notebook_runtime}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.notebookRuntimes.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource to be started. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.notebookRuntimes.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource to be stopped. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.notebookRuntimes.upgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the NotebookRuntime resource to be upgrade. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebookRuntimes/{notebookRuntimesId}`. |

### `aiplatform.projects.locations.onlineEvaluators.activate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OnlineEvaluator to activate. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. |

### `aiplatform.projects.locations.onlineEvaluators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the OnlineEvaluator will be created. Format: projects/{project}/locations/{location}. |

### `aiplatform.projects.locations.onlineEvaluators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OnlineEvaluator to delete. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}`. |

### `aiplatform.projects.locations.onlineEvaluators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OnlineEvaluator to retrieve. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}`. |

### `aiplatform.projects.locations.onlineEvaluators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the OnlineEvaluators to list. Format: projects/{project}/locations/{location}. |
| `filter` | query | string | no | Optional. Standard list filter. Supported fields: \* `create_time` \* `update_time` \* `agent_resource` Example: `create_time>"2026-01-01T00:00:00-04:00"` where the timestamp is in RFC 3339 format) Based on aip.dev/160. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by. The default sorting order is ascending. Use "desc" after a field name for descending. Supported fields: \* `create_time` \* `update_time` Example: `create_time desc`. Based on aip.dev/132. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of OnlineEvaluators to return. The service may return fewer than this value. If unspecified, at most 100 OnlineEvaluators will be returned. The maximum value is 100; values above 100 will be coerced to 100. Based on aip.dev/158. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Based on aip.dev/158. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListOnlineEvaluatorsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.onlineEvaluators.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.onlineEvaluators.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.onlineEvaluators.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.onlineEvaluators.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.onlineEvaluators.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.onlineEvaluators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the OnlineEvaluator. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/onlineEvaluators/{onlineEvaluatorsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `aiplatform.projects.locations.onlineEvaluators.suspend` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OnlineEvaluator to suspend. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. |

### `aiplatform.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `aiplatform.projects.locations.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.persistentResources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the PersistentResource in. Format: `projects/{project}/locations/{location}` |
| `persistentResourceId` | query | string | yes | Required. The ID to use for the PersistentResource, which become the final component of the PersistentResource's resource name. The maximum length is 63 characters, and valid characters are `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`. |

### `aiplatform.projects.locations.persistentResources.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PersistentResource to be deleted. Format: `projects/{project}/locations/{location}/persistentResources/{persistent_resource}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}`. |

### `aiplatform.projects.locations.persistentResources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PersistentResource resource. Format: `projects/{project_id_or_number}/locations/{location_id}/persistentResources/{persistent_resource_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}`. |

### `aiplatform.projects.locations.persistentResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the PersistentResources from. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListPersistentResourcesResponse.next_page_token of the previous PersistentResourceService.ListPersistentResource call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListPersistentResourcesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.persistentResources.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.persistentResources.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.persistentResources.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.persistentResources.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.persistentResources.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.persistentResources.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of a PersistentResource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/persistentResources/{persistentResourcesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specify the fields to be overwritten in the PersistentResource by the update method. |

### `aiplatform.projects.locations.persistentResources.reboot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PersistentResource resource. Format: `projects/{project_id_or_number}/locations/{location_id}/persistentResources/{persistent_resource_id}` |

### `aiplatform.projects.locations.pipelineJobs.batchCancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the PipelineJobs' parent resource. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.pipelineJobs.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the PipelineJobs' parent resource. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.pipelineJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PipelineJob to cancel. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}`. |

### `aiplatform.projects.locations.pipelineJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the PipelineJob in. Format: `projects/{project}/locations/{location}` |
| `pipelineJobId` | query | string | no | The ID to use for the PipelineJob, which will become the final component of the PipelineJob name. If not provided, an ID will be automatically generated. This value should be less than 128 characters, and valid characters are `/a-z-/`. |

### `aiplatform.projects.locations.pipelineJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PipelineJob resource to be deleted. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}`. |

### `aiplatform.projects.locations.pipelineJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PipelineJob resource. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}`. |

### `aiplatform.projects.locations.pipelineJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the PipelineJobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Lists the PipelineJobs that match the filter expression. The following fields are supported: \* `pipeline_name`: Supports `=` and `!=` comparisons. \* `display_name`: Supports `=`, `!=` comparisons, and `:` wildcard. \* `pipeline_job_user_id`: Supports `=`, `!=` comparisons, and `:` wildcard. for example, can check if pipeline's display_name contains \*step\* by doing display_name:\\"\*step\*\\" \* `state`: Supports `=` and `!=` comparisons. \* `create_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `update_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `end_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `labels`: Supports key-value equality and key presence. \* `template_uri`: Supports `=`, `!=` comparisons, and `:` wildcard. \* `template_metadata.version`: Supports `=`, `!=` comparisons, and `:` wildcard. Filter expressions can be combined together using logical operators (`AND` & `OR`). For example: `pipeline_name="test" AND create_time>"2020-05-18T13:30:00Z"`. The syntax to define filter expression is based on https://google.aip.dev/160. Examples: \* `create_time>"2021-05-18T00:00:00Z" OR update_time>"2020-05-18T00:00:00Z"` PipelineJobs created or updated after 2020-05-18 00:00:00 UTC. \* `labels.env = "prod"` PipelineJobs with label "env" set to "prod". |
| `orderBy` | query | string | no | A comma-separated list of fields to order by. The default sort order is in ascending order. Use "desc" after a field name for descending. You can have multiple order_by fields provided e.g. "create_time desc, end_time", "end_time, start_time, update_time" For example, using "create_time desc, end_time" will order results by create time in descending order, and if there are multiple jobs having the same create time, order them by the end time in ascending order. if order_by is not specified, it will order by default order is create time in descending order. Supported fields: \* `create_time` \* `update_time` \* `end_time` \* `start_time` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListPipelineJobsResponse.next_page_token of the previous PipelineService.ListPipelineJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListPipelineJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.pipelineJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.pipelineJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.pipelineJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.pipelineJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.pipelineJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.publishers.files.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the file to delete. Format: `projects/{project}/locations/{location}/publishers/{publisher}/files/{file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/files/{filesId}`. |

### `aiplatform.projects.locations.publishers.files.download` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the file to download. Format: `projects/{project}/locations/{location}/publishers/{publisher}/files/{file}` |

### `aiplatform.projects.locations.publishers.files.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the file to get. Format: `projects/{project}/locations/{location}/publishers/{publisher}/files/{file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/files/{filesId}`. |

### `aiplatform.projects.locations.publishers.files.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to list files under. Format: `projects/{project}/locations/{location}` |
| `publishersId` | path | string | yes | — |
| `limit` | query | integer (int32) | no | Optional. The number of files to return per page. Defaults to 20 if unset, maximum 1000. Mutually exclusive with `ids`. |
| `page` | query | string | no | Optional. Opaque pagination cursor. Pass the previous response's `next_page` to fetch the next page. Mutually exclusive with `ids`. |

### `aiplatform.projects.locations.publishers.files.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to create the file under. Format: `projects/{project}/locations/{location}` |
| `publishersId` | path | string | yes | — |

### `aiplatform.projects.locations.publishers.models.batchEmbedContents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` |

### `aiplatform.projects.locations.publishers.models.computeTokens` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to get lists of tokens and token ids. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. |

### `aiplatform.projects.locations.publishers.models.countTokens` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to perform token counting. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.publishers.models.embedContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/*/models/*` |

### `aiplatform.projects.locations.publishers.models.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Location to export the model weights from Format: `projects/{project}/locations/{location}` |
| `name` | path | string | yes | Required. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}@{version_id}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001` |

### `aiplatform.projects.locations.publishers.models.fetchPredictOperation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. In the text, `projects/{project}/locations/{location}/endpoints/{endpoint}` (route of `aiplatform.projects.locations.endpoints.fetchPredictOperation`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.publishers.models.fetchPublisherModelConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the publisher model, in the format of `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. |

### `aiplatform.projects.locations.publishers.models.generateContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The fully qualified name of the publisher model or tuned model endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. In the text, `projects/{project}/locations/{location}/endpoints/{endpoint}` (route of `aiplatform.projects.locations.endpoints.generateContent`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.publishers.models.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.publishers.models.invoke.invoke` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `invokeId` | path | string | yes | — |

### `aiplatform.projects.locations.publishers.models.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.publishers.models.predictLongRunning` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. In the text, `projects/{project}/locations/{location}/endpoints/{endpoint}` (route of `aiplatform.projects.locations.endpoints.predictLongRunning`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.publishers.models.rawPredict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.publishers.models.serverStreamingPredict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.models.countTokens` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.models.invoke.invoke` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.models.predict` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.models.rawPredict` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.models.serverStreamingPredict` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 20 methods (`aiplatform.projects.locations.models.operations.list` … `aiplatform.projects.locations.pipelineJobs.operations.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
