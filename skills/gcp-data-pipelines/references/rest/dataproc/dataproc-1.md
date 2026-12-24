---
source: https://dataproc.googleapis.com/$discovery/rest?version=v1
---

# Cloud Dataproc API REST API (dataproc) (part 1/2)

## Signature / Usage

Base URL: `https://dataproc.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dataproc.projects.locations.autoscalingPolicies.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/autoscalingPolicies`
- Creates new autoscaling policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `AutoscalingPolicy`; Response: `AutoscalingPolicy`

### `dataproc.projects.locations.autoscalingPolicies.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes an autoscaling policy. It is an error to delete an autoscaling policy that is in use by one or more clusters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.autoscalingPolicies.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Retrieves autoscaling policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `AutoscalingPolicy`

### `dataproc.projects.locations.autoscalingPolicies.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.locations.autoscalingPolicies.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/autoscalingPolicies`
- Lists autoscaling policies in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `ListAutoscalingPoliciesResponse`

### `dataproc.projects.locations.autoscalingPolicies.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.locations.autoscalingPolicies.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.locations.autoscalingPolicies.update`

- Versions: v1
- `PUT https://dataproc.googleapis.com/v1/{+name}`
- Updates (replaces) autoscaling policy.Disabled check for update_mask, because all updates will be full replacements.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `AutoscalingPolicy`; Response: `AutoscalingPolicy`

### `dataproc.projects.locations.batches.analyze`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:analyze`
- Analyze a Batch for possible recommendations and insights.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `AnalyzeBatchRequest`; Response: `Operation`

### `dataproc.projects.locations.batches.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/batches`
- Creates a batch workload that executes asynchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `Batch`; Response: `Operation`

### `dataproc.projects.locations.batches.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes the batch workload resource. If the batch is not in a CANCELLED, SUCCEEDED or FAILED State, the delete operation fails and the response returns FAILED_PRECONDITION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.batches.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the batch workload resource representation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Batch`

### `dataproc.projects.locations.batches.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/batches`
- Lists batch workloads.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListBatchesResponse`

### `dataproc.projects.locations.batches.sparkApplications.access`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:access`
- Obtain high level information corresponding to a single Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessEnvironmentInfo`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessEnvironmentInfo`
- Obtain environment details for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationEnvironmentInfoResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessJob`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessJob`
- Obtain data corresponding to a spark job for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationJobResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessNativeBuildInfo`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessNativeBuildInfo`
- Obtain build data for Native Job
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationNativeBuildInfoResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessNativeSqlQuery`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessNativeSqlQuery`
- Obtain data corresponding to a particular Native SQL Query for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationNativeSqlQueryResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessSqlPlan`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessSqlPlan`
- Obtain Spark Plan Graph for a Spark Application SQL execution. Limits the number of clusters returned as part of the graph to 10000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationSqlSparkPlanGraphResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessSqlQuery`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessSqlQuery`
- Obtain data corresponding to a particular SQL Query for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationSqlQueryResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessStageAttempt`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessStageAttempt`
- Obtain data corresponding to a spark stage attempt for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationStageAttemptResponse`

### `dataproc.projects.locations.batches.sparkApplications.accessStageRddGraph`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessStageRddGraph`
- Obtain RDD operation graph for a Spark Application Stage. Limits the number of clusters returned as part of the graph to 10000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSparkApplicationStageRddOperationGraphResponse`

### `dataproc.projects.locations.batches.sparkApplications.computeTuningConfig`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:computeTuningConfig`
- Returns autotuning configuration for a specific query plan id and cohort id. Called by Spark during query planning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ComputeTuningConfigResponse`

### `dataproc.projects.locations.batches.sparkApplications.search`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/sparkApplications:search`
- Obtain high level information and list of Spark Applications corresponding to a batch
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationsResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchExecutorStageSummary`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchExecutorStageSummary`
- Obtain executor summary with respect to a spark stage attempt.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationExecutorStageSummaryResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchExecutors`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchExecutors`
- Obtain data corresponding to executors for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationExecutorsResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchJobs`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchJobs`
- Obtain list of spark jobs corresponding to a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationJobsResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchNativeSqlQueries`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchNativeSqlQueries`
- Obtain data corresponding to Native SQL Queries for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationNativeSqlQueriesResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchSqlQueries`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchSqlQueries`
- Obtain data corresponding to SQL Queries for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationSqlQueriesResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchStageAttemptTasks`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStageAttemptTasks`
- Obtain data corresponding to tasks for a spark stage attempt for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationStageAttemptTasksResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchStageAttempts`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStageAttempts`
- Obtain data corresponding to a spark stage attempts for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationStageAttemptsResponse`

### `dataproc.projects.locations.batches.sparkApplications.searchStages`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStages`
- Obtain data corresponding to stages for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSparkApplicationStagesResponse`

### `dataproc.projects.locations.batches.sparkApplications.summarizeExecutors`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeExecutors`
- Obtain summary of Executor Summary for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSparkApplicationExecutorsResponse`

### `dataproc.projects.locations.batches.sparkApplications.summarizeJobs`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeJobs`
- Obtain summary of Jobs for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSparkApplicationJobsResponse`

### `dataproc.projects.locations.batches.sparkApplications.summarizeStageAttemptTasks`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeStageAttemptTasks`
- Obtain summary of Tasks for a Spark Application Stage Attempt
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSparkApplicationStageAttemptTasksResponse`

### `dataproc.projects.locations.batches.sparkApplications.summarizeStages`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeStages`
- Obtain summary of Stages for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSparkApplicationStagesResponse`

### `dataproc.projects.locations.batches.sparkApplications.write`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:write`
- Write wrapper objects from dataplane to spanner
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WriteSparkApplicationContextRequest`; Response: `WriteSparkApplicationContextResponse`

### `dataproc.projects.locations.operations.cancel`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.operations.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Operation`

### `dataproc.projects.locations.operations.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListOperationsResponse`

### `dataproc.projects.locations.sessionTemplates.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/sessionTemplates`
- Create a session template synchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SessionTemplate`; Response: `SessionTemplate`

### `dataproc.projects.locations.sessionTemplates.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes a session template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.sessionTemplates.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the resource representation for a session template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SessionTemplate`

### `dataproc.projects.locations.sessionTemplates.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/sessionTemplates`
- Lists session templates.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListSessionTemplatesResponse`

### `dataproc.projects.locations.sessionTemplates.patch`

- Versions: v1
- `PATCH https://dataproc.googleapis.com/v1/{+name}`
- Updates the session template synchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SessionTemplate`; Response: `SessionTemplate`

### `dataproc.projects.locations.sessions.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/sessions`
- Create an interactive session asynchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `Session`; Response: `Operation`

### `dataproc.projects.locations.sessions.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes the interactive session resource. If the session is not in terminal state, it is terminated, and then deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Operation`

### `dataproc.projects.locations.sessions.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the resource representation for an interactive session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Session`

### `dataproc.projects.locations.sessions.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/sessions`
- Lists interactive sessions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListSessionsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.access`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:access`
- Obtain high level information corresponding to a single Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessEnvironmentInfo`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessEnvironmentInfo`
- Obtain environment details for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationEnvironmentInfoResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessJob`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessJob`
- Obtain data corresponding to a spark job for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationJobResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessNativeBuildInfo`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessNativeBuildInfo`
- Obtain data corresponding to Native Build Information for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationNativeBuildInfoResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessNativeSqlQuery`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessNativeSqlQuery`
- Obtain data corresponding to a particular Native SQL Query for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationNativeSqlQueryResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessSqlPlan`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessSqlPlan`
- Obtain Spark Plan Graph for a Spark Application SQL execution. Limits the number of clusters returned as part of the graph to 10000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationSqlSparkPlanGraphResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessSqlQuery`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessSqlQuery`
- Obtain data corresponding to a particular SQL Query for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationSqlQueryResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessStageAttempt`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessStageAttempt`
- Obtain data corresponding to a spark stage attempt for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationStageAttemptResponse`

### `dataproc.projects.locations.sessions.sparkApplications.accessStageRddGraph`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:accessStageRddGraph`
- Obtain RDD operation graph for a Spark Application Stage. Limits the number of clusters returned as part of the graph to 10000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `AccessSessionSparkApplicationStageRddOperationGraphResponse`

### `dataproc.projects.locations.sessions.sparkApplications.search`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/sparkApplications:search`
- Obtain high level information and list of Spark Applications corresponding to a batch
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchExecutorStageSummary`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchExecutorStageSummary`
- Obtain executor summary with respect to a spark stage attempt.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationExecutorStageSummaryResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchExecutors`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchExecutors`
- Obtain data corresponding to executors for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationExecutorsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchJobs`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchJobs`
- Obtain list of spark jobs corresponding to a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationJobsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchNativeSqlQueries`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchNativeSqlQueries`
- Obtain data corresponding to Native SQL Queries for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationNativeSqlQueriesResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchSqlQueries`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchSqlQueries`
- Obtain data corresponding to SQL Queries for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationSqlQueriesResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchStageAttemptTasks`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStageAttemptTasks`
- Obtain data corresponding to tasks for a spark stage attempt for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationStageAttemptTasksResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchStageAttempts`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStageAttempts`
- Obtain data corresponding to a spark stage attempts for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationStageAttemptsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.searchStages`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:searchStages`
- Obtain data corresponding to stages for a Spark Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SearchSessionSparkApplicationStagesResponse`

### `dataproc.projects.locations.sessions.sparkApplications.summarizeExecutors`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeExecutors`
- Obtain summary of Executor Summary for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSessionSparkApplicationExecutorsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.summarizeJobs`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeJobs`
- Obtain summary of Jobs for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSessionSparkApplicationJobsResponse`

### `dataproc.projects.locations.sessions.sparkApplications.summarizeStageAttemptTasks`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeStageAttemptTasks`
- Obtain summary of Tasks for a Spark Application Stage Attempt
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSessionSparkApplicationStageAttemptTasksResponse`

### `dataproc.projects.locations.sessions.sparkApplications.summarizeStages`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}:summarizeStages`
- Obtain summary of Stages for a Spark Application
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `SummarizeSessionSparkApplicationStagesResponse`

### `dataproc.projects.locations.sessions.sparkApplications.write`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:write`
- Write wrapper objects from dataplane to spanner
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WriteSessionSparkApplicationContextRequest`; Response: `WriteSessionSparkApplicationContextResponse`

### `dataproc.projects.locations.sessions.terminate`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:terminate`
- Terminates the interactive session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TerminateSessionRequest`; Response: `Operation`

### `dataproc.projects.locations.workflowTemplates.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates`
- Creates new workflow template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `WorkflowTemplate`

### `dataproc.projects.locations.workflowTemplates.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes a workflow template. It does not cancel in-progress workflows.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.locations.workflowTemplates.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Retrieves the latest workflow template.Can retrieve previously instantiated template by specifying optional version parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `WorkflowTemplate`

### `dataproc.projects.locations.workflowTemplates.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.locations.workflowTemplates.instantiate`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:instantiate`
- Instantiates a template and begins execution.The returned Operation can be used to track execution of workflow by polling operations.get. The Operation will complete when entire workflow is finished.The running workflow can be aborted via operations.cancel. This will cause any inflight jobs to be cancelled and workflow-owned clusters to be deleted.The Operation.metadata will be WorkflowMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#workflowmetadata). Also see Using WorkflowMetadata (https://cloud.google.com/dataproc/docs/concepts/workflows/debugging#using_workflowmetadata).On successful completion, Operation.response will be Empty.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `InstantiateWorkflowTemplateRequest`; Response: `Operation`

### `dataproc.projects.locations.workflowTemplates.instantiateInline`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates:instantiateInline`
- Instantiates a template and begins execution.This method is equivalent to executing the sequence CreateWorkflowTemplate, InstantiateWorkflowTemplate, DeleteWorkflowTemplate.The returned Operation can be used to track execution of workflow by polling operations.get. The Operation will complete when entire workflow is finished.The running workflow can be aborted via operations.cancel. This will cause any inflight jobs to be cancelled and workflow-owned clusters to be deleted.The Operation.metadata will be WorkflowMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#workflowmetadata). Also see Using WorkflowMetadata (https://cloud.google.com/dataproc/docs/concepts/workflows/debugging#using_workflowmetadata).On successful completion, Operation.response will be Empty.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `Operation`

### `dataproc.projects.locations.workflowTemplates.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates`
- Lists workflows that match the specified filter in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListWorkflowTemplatesResponse`

### `dataproc.projects.locations.workflowTemplates.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.locations.workflowTemplates.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.locations.workflowTemplates.update`

- Versions: v1
- `PUT https://dataproc.googleapis.com/v1/{+name}`
- Updates (replaces) workflow template. The updated template must contain version that matches the current server version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `WorkflowTemplate`

### `dataproc.projects.regions.autoscalingPolicies.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/autoscalingPolicies`
- Creates new autoscaling policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `AutoscalingPolicy`; Response: `AutoscalingPolicy`

### `dataproc.projects.regions.autoscalingPolicies.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes an autoscaling policy. It is an error to delete an autoscaling policy that is in use by one or more clusters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.regions.autoscalingPolicies.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Retrieves autoscaling policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `AutoscalingPolicy`

### `dataproc.projects.regions.autoscalingPolicies.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.autoscalingPolicies.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/autoscalingPolicies`
- Lists autoscaling policies in the parent `projects/{projectsId}/regions/{regionsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `ListAutoscalingPoliciesResponse`

### `dataproc.projects.regions.autoscalingPolicies.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.autoscalingPolicies.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.regions.autoscalingPolicies.update`

- Versions: v1
- `PUT https://dataproc.googleapis.com/v1/{+name}`
- Updates (replaces) autoscaling policy.Disabled check for update_mask, because all updates will be full replacements.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `AutoscalingPolicy`; Response: `AutoscalingPolicy`

### `dataproc.projects.regions.clusters.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters`
- Creates a cluster in a project. The returned Operation.metadata will be ClusterOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#clusteroperationmetadata).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `Cluster`; Response: `Operation`

### `dataproc.projects.regions.clusters.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}`
- Deletes a cluster in a project. The returned Operation.metadata will be ClusterOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#clusteroperationmetadata).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Operation`

### `dataproc.projects.regions.clusters.diagnose`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}:diagnose`
- Gets cluster diagnostic information. The returned Operation.metadata will be ClusterOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#clusteroperationmetadata). After the operation completes, Operation.response contains DiagnoseClusterResults (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#diagnoseclusterresults).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `DiagnoseClusterRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}`
- Gets the resource representation for a cluster in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Cluster`

### `dataproc.projects.regions.clusters.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.clusters.injectCredentials`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+project}/{+region}/{+cluster}:injectCredentials`
- Inject encrypted credentials into all of the VMs in a cluster.The target cluster must be a personal auth cluster assigned to the user who is issuing the RPC.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `InjectCredentialsRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters`
- Lists all regions/{region}/clusters in a project alphabetically.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListClustersResponse`

### `dataproc.projects.regions.clusters.nodeGroups.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/nodeGroups`
- Creates a node group in a cluster. The returned Operation.metadata is NodeGroupOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#nodegroupoperationmetadata).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `NodeGroup`; Response: `Operation`

### `dataproc.projects.regions.clusters.nodeGroups.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the resource representation for a node group in a cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `NodeGroup`

### `dataproc.projects.regions.clusters.nodeGroups.repair`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:repair`
- Repair nodes in a node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `RepairNodeGroupRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.nodeGroups.resize`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:resize`
- Resizes a node group in a cluster. The returned Operation.metadata is NodeGroupOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#nodegroupoperationmetadata).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `ResizeNodeGroupRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.patch`

- Versions: v1
- `PATCH https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}`
- Updates a cluster in a project. The returned Operation.metadata will be ClusterOperationMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#clusteroperationmetadata). The cluster must be in a RUNNING state or an error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `Cluster`; Response: `Operation`

### `dataproc.projects.regions.clusters.repair`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}:repair`
- Repairs a cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `RepairClusterRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.clusters.start`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}:start`
- Starts a cluster in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `StartClusterRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.stop`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/clusters/{clusterName}:stop`
- Stops a cluster in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `StopClusterRequest`; Response: `Operation`

### `dataproc.projects.regions.clusters.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.regions.jobs.cancel`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs/{jobId}:cancel`
- Starts a job cancellation request. To access the job resource after cancellation, call regions/{region}/jobs.list (https://cloud.google.com/dataproc/docs/reference/rest/v1/projects.regions.jobs/list) or regions/{region}/jobs.get (https://cloud.google.com/dataproc/docs/reference/rest/v1/projects.regions.jobs/get).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `CancelJobRequest`; Response: `Job`

### `dataproc.projects.regions.jobs.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs/{jobId}`
- Deletes the job from the project. If the job is active, the delete fails, and the response returns FAILED_PRECONDITION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.regions.jobs.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs/{jobId}`
- Gets the resource representation for a job in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Job`

### `dataproc.projects.regions.jobs.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.jobs.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs`
- Lists regions/{region}/jobs in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListJobsResponse`

### `dataproc.projects.regions.jobs.patch`

- Versions: v1
- `PATCH https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs/{jobId}`
- Updates a job in a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `Job`; Response: `Job`

### `dataproc.projects.regions.jobs.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### Example request

Generated from the Discovery entry of `dataproc.projects.locations.autoscalingPolicies.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/autoscalingPolicies/AUTOSCALING_POLICY HTTP/1.1
Host: dataproc.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dataproc.projects.locations.autoscalingPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The "resource name" of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.create, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.autoscalingPolicies.create, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dataproc.projects.locations.autoscalingPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.delete, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies.delete, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.autoscalingPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.get, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies.get, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.autoscalingPolicies.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.autoscalingPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The "resource name" of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.list, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.autoscalingPolicies.list, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in each response. Must be less than or equal to 1000. Defaults to 100. |
| `pageToken` | query | string | no | Optional. The page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAutoscalingPoliciesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.autoscalingPolicies.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.autoscalingPolicies.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.autoscalingPolicies.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.locations.batches.analyze` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to analyze in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID" |

### `dataproc.projects.locations.batches.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this batch will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `batchId` | query | string | no | Optional. The ID to use for the batch, which will become the final component of the batch's resource name.This value must be 4-63 characters. Valid characters are /\[a-z\]\[0-9\]-/. |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the service receives two CreateBatchRequests with the same request_id, the second request is ignored and the operation that corresponds to the first Batch created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The value must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.locations.batches.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}`. |

### `dataproc.projects.locations.batches.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}`. |

### `dataproc.projects.locations.batches.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of batches. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter for the batches to return in the response.A filter is a logical expression constraining the values of various fields in each batch resource. Filters are case sensitive, and may contain multiple clauses combined with logical operators (AND/OR). Supported fields: \* batch_id \* batch_uuid \* state \* create_time \* labels \* runtime_info.cohort_info.cohort e.g. state = RUNNING and create_time < "2023-01-01T00:00:00Z" filters for batches in state RUNNING that were created before 2023-01-01. state = RUNNING and labels.environment=production filters for batches in state in a RUNNING state that have a production environment label.See https://google.aip.dev/assets/misc/ebnf-filtering.txt for a detailed description of the filter syntax and a list of supported comparisons. |
| `orderBy` | query | string | no | Optional. Field(s) on which to sort the list of batches.Currently the only supported sort orders are unspecified (empty) and create_time desc to sort by most recently created batches first.See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of batches to return in each response. The service may return fewer than this value. The default page size is 20; the maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A page token received from a previous ListBatches call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListBatchesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.batches.sparkApplications.access` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessEnvironmentInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessJob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `jobId` | query | string (int64) | yes | Required. Job ID to fetch data for. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessNativeBuildInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessNativeSqlQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessSqlPlan` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.accessSqlQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `details` | query | boolean | no | Optional. Lists/ hides details of Spark plan nodes. True is set to list and false to hide. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `planDescription` | query | boolean | no | Optional. Enables/ disables physical plan description on demand |

### `dataproc.projects.locations.batches.sparkApplications.accessStageAttempt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.batches.sparkApplications.accessStageRddGraph` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.batches.sparkApplications.computeTuningConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the spark application to retrieve autotuning configuration for in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" |
| `executionId` | query | string (int64) | yes | Required. Spark execution ID for the query. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `semanticQueryId` | query | string | yes | Required. Spark semantic query ID. |

### `dataproc.projects.locations.batches.sparkApplications.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}`. |
| `applicationStatus` | query | string enum | no | Optional. Search only applications in the chosen state. Values: `APPLICATION_STATUS_UNSPECIFIED`, `APPLICATION_STATUS_RUNNING`, `APPLICATION_STATUS_COMPLETED`. |
| `maxEndTime` | query | string (google-datetime) | no | Optional. Latest end timestamp to list. |
| `maxTime` | query | string (google-datetime) | no | Optional. Latest start timestamp to list. |
| `minEndTime` | query | string (google-datetime) | no | Optional. Earliest end timestamp to list. |
| `minTime` | query | string (google-datetime) | no | Optional. Earliest start timestamp to list. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of applications to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSparkApplications call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationsResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.batches.sparkApplications.searchExecutorStageSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of executors to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous AccessSparkApplicationExecutorsList call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationExecutorStageSummaryResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.batches.sparkApplications.searchExecutors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `executorStatus` | query | string enum | no | Optional. Filter to select whether active/ dead or all executors should be selected. Values: `EXECUTOR_STATUS_UNSPECIFIED`, `EXECUTOR_STATUS_ACTIVE`, `EXECUTOR_STATUS_DEAD`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of executors to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous AccessSparkApplicationExecutorsList call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationExecutorsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.searchJobs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `jobStatus` | query | string enum | no | Optional. List only jobs in the specific state. Values: `JOB_EXECUTION_STATUS_UNSPECIFIED`, `JOB_EXECUTION_STATUS_RUNNING`, `JOB_EXECUTION_STATUS_SUCCEEDED`, `JOB_EXECUTION_STATUS_FAILED`, `JOB_EXECUTION_STATUS_UNKNOWN`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of jobs to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSparkApplicationJobs call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationJobsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.searchNativeSqlQueries` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of queries to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSparkApplicationNativeSqlQueries call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationNativeSqlQueriesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.searchSqlQueries` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `details` | query | boolean | no | Optional. Lists/ hides details of Spark plan nodes. True is set to list and false to hide. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of queries to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSparkApplicationSqlQueries call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationSqlQueriesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `planDescription` | query | boolean | no | Optional. Enables/ disables physical plan description on demand |

### `dataproc.projects.locations.batches.sparkApplications.searchStageAttemptTasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of tasks to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous ListSparkApplicationStageAttemptTasks call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationStageAttemptTasksResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `sortRuntime` | query | boolean | no | Optional. Sort the tasks by runtime. |
| `stageAttemptId` | query | integer (int32) | no | Optional. Stage Attempt ID |
| `stageId` | query | string (int64) | no | Optional. Stage ID |
| `taskStatus` | query | string enum | no | Optional. List only tasks in the state. Values: `TASK_STATUS_UNSPECIFIED`, `TASK_STATUS_RUNNING`, `TASK_STATUS_SUCCESS`, `TASK_STATUS_FAILED`, `TASK_STATUS_KILLED`, `TASK_STATUS_PENDING`. |

### `dataproc.projects.locations.batches.sparkApplications.searchStageAttempts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of stage attempts (paging based on stage_attempt_id) to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSparkApplicationStageAttempts call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationStageAttemptsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageId` | query | string (int64) | yes | Required. Stage ID for which attempts are to be fetched |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.batches.sparkApplications.searchStages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of stages (paging based on stage_id) to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous FetchSparkApplicationStagesList call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSparkApplicationStagesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageStatus` | query | string enum | no | Optional. List only stages in the given state. Values: `STAGE_STATUS_UNSPECIFIED`, `STAGE_STATUS_ACTIVE`, `STAGE_STATUS_COMPLETE`, `STAGE_STATUS_FAILED`, `STAGE_STATUS_PENDING`, `STAGE_STATUS_SKIPPED`. |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.batches.sparkApplications.summarizeExecutors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.summarizeJobs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.summarizeStageAttemptTasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.batches.sparkApplications.summarizeStages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the batch to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Batch) resource reference. |

### `dataproc.projects.locations.batches.sparkApplications.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the spark application to write data about in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/batches/BATCH_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batches/{batchesId}/sparkApplications/{sparkApplicationsId}`. |

### `dataproc.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `dataproc.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `dataproc.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `dataproc.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be true when reading across collections. This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `dataproc.projects.locations.sessionTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this session template will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dataproc.projects.locations.sessionTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session template resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessionTemplates/{sessionTemplatesId}`. |

### `dataproc.projects.locations.sessionTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session template to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessionTemplates/{sessionTemplatesId}`. |

### `dataproc.projects.locations.sessionTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns this collection of session templates. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter for the session templates to return in the response. Filters are case sensitive and have the following syntax:field = value AND field = value ... |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of sessions to return in each response. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token received from a previous ListSessions call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListSessionTemplatesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.sessionTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the session template. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessionTemplates/{sessionTemplatesId}`. |

### `dataproc.projects.locations.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this session will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the service receives two CreateSessionRequests (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.CreateSessionRequest)s with the same ID, the second request is ignored, and the first Session is created and stored in the backend.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The value must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |
| `sessionId` | query | string | yes | Required. The ID to use for the session, which becomes the final component of the session's resource name.This value must be 4-63 characters. Valid characters are /\[a-z\]\[0-9\]-/ (restored from the source proto; see Notes). |

### `dataproc.projects.locations.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}`. |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the service receives two DeleteSessionRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.DeleteSessionRequest)s with the same ID, the second request is ignored.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The value must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.locations.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}`. |

### `dataproc.projects.locations.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of sessions. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter for the sessions to return in the response.A filter is a logical expression constraining the values of various fields in each session resource. Filters are case sensitive, and may contain multiple clauses combined with logical operators (AND, OR). Supported fields are session_id, session_uuid, state, create_time, and labels.Example: state = ACTIVE and create_time < "2023-01-01T00:00:00Z" is a filter for sessions in an ACTIVE state that were created before 2023-01-01. state = ACTIVE and labels.environment=production is a filter for sessions in an ACTIVE state that have a production environment label.See https://google.aip.dev/assets/misc/ebnf-filtering.txt for a detailed description of the filter syntax and a list of supported comparators. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of sessions to return in each response. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token received from a previous ListSessions call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListSessionsResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.sessions.sparkApplications.access` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessEnvironmentInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessJob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `jobId` | query | string (int64) | yes | Required. Job ID to fetch data for. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessNativeBuildInfo` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessNativeSqlQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessSqlPlan` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.accessSqlQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `details` | query | boolean | no | Optional. Lists/ hides details of Spark plan nodes. True is set to list and false to hide. |
| `executionId` | query | string (int64) | yes | Required. Execution ID |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `planDescription` | query | boolean | no | Optional. Enables/ disables physical plan description on demand |

### `dataproc.projects.locations.sessions.sparkApplications.accessStageAttempt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.sessions.sparkApplications.accessStageRddGraph` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.sessions.sparkApplications.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}`. |
| `applicationStatus` | query | string enum | no | Optional. Search only applications in the chosen state. Values: `APPLICATION_STATUS_UNSPECIFIED`, `APPLICATION_STATUS_RUNNING`, `APPLICATION_STATUS_COMPLETED`. |
| `maxEndTime` | query | string (google-datetime) | no | Optional. Latest end timestamp to list. |
| `maxTime` | query | string (google-datetime) | no | Optional. Latest start timestamp to list. |
| `minEndTime` | query | string (google-datetime) | no | Optional. Earliest end timestamp to list. |
| `minTime` | query | string (google-datetime) | no | Optional. Earliest start timestamp to list. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of applications to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplications call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationsResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.sessions.sparkApplications.searchExecutorStageSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of executors to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationExecutorStageSummary call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationExecutorStageSummaryResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.sessions.sparkApplications.searchExecutors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `executorStatus` | query | string enum | no | Optional. Filter to select whether active/ dead or all executors should be selected. Values: `EXECUTOR_STATUS_UNSPECIFIED`, `EXECUTOR_STATUS_ACTIVE`, `EXECUTOR_STATUS_DEAD`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of executors to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationExecutors call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationExecutorsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.searchJobs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `jobIds` | query | repeated string (int64) | no | Optional. List of Job IDs to filter by if provided. |
| `jobStatus` | query | string enum | no | Optional. List only jobs in the specific state. Values: `JOB_EXECUTION_STATUS_UNSPECIFIED`, `JOB_EXECUTION_STATUS_RUNNING`, `JOB_EXECUTION_STATUS_SUCCEEDED`, `JOB_EXECUTION_STATUS_FAILED`, `JOB_EXECUTION_STATUS_UNKNOWN`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of jobs to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationJobs call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationJobsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.searchNativeSqlQueries` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of queries to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationSqlQueries call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationNativeSqlQueriesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.searchSqlQueries` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `details` | query | boolean | no | Optional. Lists/ hides details of Spark plan nodes. True is set to list and false to hide. |
| `operationIds` | query | repeated string | no | Optional. List of Spark Connect operation IDs to filter by if provided. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of queries to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationSqlQueries call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationSqlQueriesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `planDescription` | query | boolean | no | Optional. Enables/ disables physical plan description on demand |

### `dataproc.projects.locations.sessions.sparkApplications.searchStageAttemptTasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of tasks to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationStageAttemptTasks call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationStageAttemptTasksResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `sortRuntime` | query | boolean | no | Optional. Sort the tasks by runtime. |
| `stageAttemptId` | query | integer (int32) | no | Optional. Stage Attempt ID |
| `stageId` | query | string (int64) | no | Optional. Stage ID |
| `taskStatus` | query | string enum | no | Optional. List only tasks in the state. Values: `TASK_STATUS_UNSPECIFIED`, `TASK_STATUS_RUNNING`, `TASK_STATUS_SUCCESS`, `TASK_STATUS_FAILED`, `TASK_STATUS_KILLED`, `TASK_STATUS_PENDING`. |

### `dataproc.projects.locations.sessions.sparkApplications.searchStageAttempts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of stage attempts (paging based on stage_attempt_id) to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationStageAttempts call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationStageAttemptsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageId` | query | string (int64) | yes | Required. Stage ID for which attempts are to be fetched |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.sessions.sparkApplications.searchStages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of stages (paging based on stage_id) to return in each response. The service may return fewer than this. The default page size is 10; the maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous SearchSessionSparkApplicationStages call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchSessionSparkApplicationStagesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageIds` | query | repeated string (int64) | no | Optional. List of Stage IDs to filter by if provided. |
| `stageStatus` | query | string enum | no | Optional. List only stages in the given state. Values: `STAGE_STATUS_UNSPECIFIED`, `STAGE_STATUS_ACTIVE`, `STAGE_STATUS_COMPLETE`, `STAGE_STATUS_FAILED`, `STAGE_STATUS_PENDING`, `STAGE_STATUS_SKIPPED`. |
| `summaryMetricsMask` | query | string (google-fieldmask) | no | Optional. The list of summary metrics fields to include. Empty list will default to skip all summary metrics fields. Example, if the response should include TaskQuantileMetrics, the request should have task_quantile_metrics in summary_metrics_mask field. In the REST URL, send each path in lowerCamelCase: `taskQuantileMetrics` (see Notes). |

### `dataproc.projects.locations.sessions.sparkApplications.summarizeExecutors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.summarizeJobs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `jobIds` | query | repeated string (int64) | no | Optional. List of Job IDs to filter by if provided. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |

### `dataproc.projects.locations.sessions.sparkApplications.summarizeStageAttemptTasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageAttemptId` | query | integer (int32) | yes | Required. Stage Attempt ID |
| `stageId` | query | string (int64) | yes | Required. Stage ID |

### `dataproc.projects.locations.sessions.sparkApplications.summarizeStages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the session to retrieve in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |
| `parent` | query | string | yes | Required. Parent (Session) resource reference. |
| `stageIds` | query | repeated string (int64) | no | Optional. List of Stage IDs to filter by if provided. |

### `dataproc.projects.locations.sessions.sparkApplications.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the spark application to write data about in the format "projects/PROJECT_ID/locations/DATAPROC_REGION/sessions/SESSION_ID/sparkApplications/APPLICATION_ID" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}/sparkApplications/{sparkApplicationsId}`. |

### `dataproc.projects.locations.sessions.terminate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session resource to terminate. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sessions/{sessionsId}`. |

### `dataproc.projects.locations.workflowTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.create, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.create, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dataproc.projects.locations.workflowTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.delete, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |
| `version` | query | integer (int32) | no | Optional. The version of workflow template to delete. If specified, will only delete the template if the current server version matches specified version. |

### `dataproc.projects.locations.workflowTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.get, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.get, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |
| `version` | query | integer (int32) | no | Optional. The version of workflow template to retrieve. Only previously instantiated versions can be retrieved.If unspecified, retrieves the current version. |

### `dataproc.projects.locations.workflowTemplates.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.locations.workflowTemplates.instantiate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.locations.workflowTemplates.instantiateInline` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates,instantiateinline, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.instantiateinline, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A tag that prevents multiple concurrent workflow instances with the same tag from running. This mitigates risk of concurrent instances started due to retries.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The tag must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.locations.workflowTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates,list, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.list, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in each response. |
| `pageToken` | query | string | no | Optional. The page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListWorkflowTemplatesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.locations.workflowTemplates.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.locations.workflowTemplates.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.locations.workflowTemplates.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The "resource name" of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.create, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.autoscalingPolicies.create, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}`. |

### `dataproc.projects.regions.autoscalingPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.delete, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies.delete, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.get, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies.get, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The "resource name" of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies.list, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.autoscalingPolicies.list, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in each response. Must be less than or equal to 1000. Defaults to 100. |
| `pageToken` | query | string | no | Optional. The page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListAutoscalingPoliciesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.regions.autoscalingPolicies.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.autoscalingPolicies.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/autoscalingPolicies/{autoscalingPoliciesId}`. |

### `dataproc.projects.regions.clusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `actionOnFailedPrimaryWorkers` | query | string enum | no | Optional. Failure action when primary worker creation fails. Values: `FAILURE_ACTION_UNSPECIFIED`, `NO_ACTION`, `DELETE`. `FAILURE_ACTION_UNSPECIFIED` defaults to `NO_ACTION`. |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the server receives two CreateClusterRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.CreateClusterRequest)s with the same id, then the second request will be ignored and the first google.longrunning.Operation created and stored in the backend is returned.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.regions.clusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |
| `clusterUuid` | query | string | no | Optional. Specifying the cluster_uuid means the RPC should fail (with error NOT_FOUND) if cluster with specified UUID does not exist. |
| `gracefulTerminationTimeout` | query | string (google-duration) | no | Optional. The graceful termination timeout for the deletion of the cluster. Indicate the time the request will wait to complete the running jobs on the cluster before its forceful deletion. Default value is 0 indicating that the user has not enabled the graceful termination. Value can be between 60 second and 6 Hours, in case the graceful termination is enabled. (There is no separate flag to check the enabling or disabling of graceful termination, it can be checked by the values in the field). |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the server receives two DeleteClusterRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.DeleteClusterRequest)s with the same id, then the second request will be ignored and the first google.longrunning.Operation created and stored in the backend is returned.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.regions.clusters.diagnose` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |

### `dataproc.projects.regions.clusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |

### `dataproc.projects.regions.clusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/clusters/{clustersId}`. |

### `dataproc.projects.regions.clusters.injectCredentials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. The ID of the Google Cloud Platform project the cluster belongs to, of the form projects/. |
| `region` | path | string | yes | Required. The region containing the cluster, of the form regions/. |
| `cluster` | path | string | yes | Required. The cluster, in the form clusters/. |

### `dataproc.projects.regions.clusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `filter` | query | string | no | Optional. A filter constraining the clusters to list. Filters are case-sensitive and have the following syntax:field = value AND field = value ...where field is one of status.state, clusterName, or labels.\[KEY\], and \[KEY\] is a label key. value can be "\*" to match all values. status.state can be one of the following: ACTIVE, INACTIVE, CREATING, RUNNING, ERROR, DELETING, UPDATING, STOPPING, or STOPPED. ACTIVE contains the CREATING, UPDATING, and RUNNING states. INACTIVE contains the DELETING, ERROR, STOPPING, and STOPPED states. clusterName is the name of the cluster provided at creation time. Only the logical AND operator is supported; space-separated items are treated as having an implicit AND operator.Example filter:status.state = ACTIVE AND clusterName = mycluster AND labels.env = staging AND labels.starred = \* |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of clusters to return in each response. The service may return fewer than this value. If unspecified, the default value is 200. The maximum value is 1000. |
| `pageToken` | query | string | no | Optional. A page token received from a previous ListClusters call. Provide this token to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListClustersResponse`); pass its value as `pageToken`. |

### `dataproc.projects.regions.clusters.nodeGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this node group will be created. Format: projects/{project}/regions/{region}/clusters/{cluster} |
| `nodeGroupId` | query | string | no | Optional. An optional node group ID. Generated if not specified.The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). Cannot begin or end with underscore or hyphen. Must consist of from 3 to 33 characters. |
| `parentOperationId` | query | string | no | Optional. operation id of the parent operation sending the create request |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the server receives two CreateNodeGroupRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.CreateNodeGroupRequest) with the same ID, the second request is ignored and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.regions.clusters.nodeGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node group to retrieve. Format: projects/{project}/regions/{region}/clusters/{cluster}/nodeGroups/{nodeGroup} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/clusters/{clustersId}/nodeGroups/{nodeGroupsId}`. |

### `dataproc.projects.regions.clusters.nodeGroups.repair` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node group to resize. Format: projects/{project}/regions/{region}/clusters/{cluster}/nodeGroups/{nodeGroup} |

### `dataproc.projects.regions.clusters.nodeGroups.resize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node group to resize. Format: projects/{project}/regions/{region}/clusters/{cluster}/nodeGroups/{nodeGroup} |

### `dataproc.projects.regions.clusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |
| `gracefulDecommissionTimeout` | query | string (google-duration) | no | Optional. Timeout for graceful YARN decommissioning. Graceful decommissioning allows removing nodes from the cluster without interrupting jobs in progress. Timeout specifies how long to wait for jobs in progress to finish before forcefully removing nodes (and potentially interrupting jobs). Default timeout is 0 (for forceful decommission), and the maximum allowed timeout is 1 day. (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)).Supported in image versions 1.2 and higher. |
| `requestId` | query | string | no | Optional. A unique ID used to identify the request. If the server receives two UpdateClusterRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.UpdateClusterRequest)s with the same id, then the second request will be ignored and the first google.longrunning.Operation created and stored in the backend is returned.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to Cluster, of the field to update. For example, to change the number of workers in a cluster to 5, the update_mask parameter would be specified as config.worker_config.num_instances, and the PATCH request body would specify the new value, as follows: { "config":{ "workerConfig":{ "numInstances":"5" } } } Similarly, to change the number of preemptible workers in a cluster to 5, the update_mask parameter would be config.secondary_worker_config.num_instances, and the PATCH request body would be set as follows: { "config":{ "secondaryWorkerConfig":{ "numInstances":"5" } } } Wildcard \* is not supported. Currently, only the following fields can be updated: labels: Updates labels config.worker_config.num_instances: Resizes primary worker group config.secondary_worker_config.num_instances: Resizes secondary worker group config.autoscaling_config.policy_uri: Uses, stops using, or changes autoscaling policies |

### `dataproc.projects.regions.clusters.repair` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |

### `dataproc.projects.regions.clusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/clusters/{clustersId}`. |

### `dataproc.projects.regions.clusters.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |

### `dataproc.projects.regions.clusters.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project the cluster belongs to. |
| `region` | path | string | yes | Required. The region in which to handle the request. |
| `clusterName` | path | string | yes | Required. The cluster name. |

### `dataproc.projects.regions.clusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/clusters/{clustersId}`. |

### `dataproc.projects.regions.jobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |
| `jobId` | path | string | yes | Required. The job ID. |

### `dataproc.projects.regions.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |
| `jobId` | path | string | yes | Required. The job ID. |

### `dataproc.projects.regions.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |
| `jobId` | path | string | yes | Required. The job ID. |

### `dataproc.projects.regions.jobs.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/jobs/{jobsId}`. |

### `dataproc.projects.regions.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |
| `clusterName` | query | string | no | Optional. If set, the returned jobs list includes only jobs that were submitted to the named cluster. |
| `filter` | query | string | no | Optional. A filter constraining the jobs to list. Filters are case-sensitive and have the following syntax:field = value AND field = value ...where field is status.state or insertTime, or labels.\[KEY\], and \[KEY\] is a label key. value can be \* to match all values. status.state can be either ACTIVE or NON_ACTIVE. Allows insertTime to be a timestamp in RFC 3339 format in double quotes, such as 2025-01-01T00:00:00Z. Only the logical AND operator is supported; space-separated items are treated as having an implicit AND operator.Example filter:status.state = ACTIVE AND labels.env = staging AND labels.starred = \* AND insertTime <= "2025-01-01T00:00:00Z" |
| `jobStateMatcher` | query | string enum | no | Optional. Specifies enumerated categories of jobs to list. (default = match ALL jobs).If filter is provided, jobStateMatcher will be ignored. Values: `ALL`, `ACTIVE`, `NON_ACTIVE`. |
| `pageSize` | query | integer (int32) | no | Optional. The number of results to return in each response. |
| `pageToken` | query | string | no | Optional. The page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |

### `dataproc.projects.regions.jobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |
| `jobId` | path | string | yes | Required. The job ID. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to Job, of the field to update. For example, to update the labels of a Job the update_mask parameter would be specified as labels, and the PATCH request body would specify the new value. \*Note:\* Currently, labels is the only field that can be updated. |

### `dataproc.projects.regions.jobs.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/jobs/{jobsId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `dataproc` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataproc.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataproc.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dataproc/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `dataproc.projects.locations.autoscalingPolicies.list` is "Lists autoscaling policies in the project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `dataproc.projects.regions.autoscalingPolicies.list` is "Lists autoscaling policies in the project.", but the path pattern of `parent` is `^projects/[^/]+/regions/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `dataproc.projects.locations.autoscalingPolicies.update`, `name` in `dataproc.projects.locations.workflowTemplates.update`, `name` in `dataproc.projects.regions.autoscalingPolicies.update`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery document (`dataproc` v1, revision 20261201) also lists 46 endpoints of the form `https://dataproc.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://dataproc.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dataproc.europe-west3.rep.googleapis.com/`) and keep the path.
- Corrected from the source proto: the `sessionId` description of `dataproc.projects.locations.sessions.create` reads "Valid characters are /a-z-/." in the Discovery document; the proto comment reads "Valid characters are `/[a-z][0-9]-/`." (backticks added; `google/cloud/dataproc/v1/sessions.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/dataproc/v1/sessions.proto, commit `97f6460`, retrieved 2026-11-28), the text of the `batchId` description of the same document.
- Source: https://dataproc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` method marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-"." On this route the example value does not match the method's `flatPath` (the form of `name` in the table), and the Discovery document does not say whether this route supports reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `summaryMetricsMask` descriptions name the parameter by its proto field name, `summary_metrics_mask`; the Discovery document defines the query parameter as `summaryMetricsMask` (the name in the table), so use that name in the URL.

## Related

- [README.md](./README.md)
