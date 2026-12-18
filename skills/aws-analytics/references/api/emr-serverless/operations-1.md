---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json
---

# EMR Serverless operations (emr-serverless)

## Signature / Usage

Operations of `emr-serverless` (sdkId `EMR Serverless`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelJobRun`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /applications/{applicationId}/jobruns/{jobRunId} HTTP/1.1
```

## Options / Props

### `CancelJobRun`

- Cancels a job run.
- HTTP: `DELETE /applications/{applicationId}/jobruns/{jobRunId}`
- CLI: `aws emr-serverless cancel-job-run`
- boto3: `cancel_job_run` (client `emr-serverless`)
- IAM actions: `emr-serverless:CancelJobRun`
- Idempotent

Request (`CancelJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application on which the job run will be canceled. |
| `jobRunId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run to cancel. |
| `shutdownGracePeriodInSeconds` | integer | query `shutdownGracePeriodInSeconds` | no |  | The duration in seconds to wait before forcefully terminating the job after cancellation is requested. |

Response (`CancelJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the application ID on which the job run is cancelled. |
| `jobRunId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the cancelled job run. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApplication`

- Creates an application.
- HTTP: `POST /applications`
- CLI: `aws emr-serverless create-application`
- boto3: `create_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:CreateApplication`, `emr-serverless:TagResource`
- Idempotent

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | no | length 1..64; pattern `^[A-Za-z0-9._/#-]+$` | The name of the application. |
| `releaseLabel` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release associated with the application. |
| `type` | string | body | yes | length 1..64 | The type of application you want to start, such as Spark or Hive. |
| `clientToken` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9._-]+$` | The client idempotency token of the application to create. Its value must be unique for each request. |
| `initialCapacity` | map<string, [InitialCapacityConfig](shapes-1.md#initialcapacityconfig)> | body | no | length 0..10 | The capacity to initialize when the application is created. |
| `maximumCapacity` | [MaximumAllowedResources](shapes-1.md#maximumallowedresources) | body | no |  | The maximum capacity to allocate when the application is created. This is cumulative across all workers at any given point in time, not just when an application is created. No new resources will be created once any one of the defined limits is hit. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags assigned to the application. |
| `autoStartConfiguration` | [AutoStartConfig](shapes-1.md#autostartconfig) | body | no |  | The configuration for an application to automatically start on job submission. |
| `autoStopConfiguration` | [AutoStopConfig](shapes-1.md#autostopconfig) | body | no |  | The configuration for an application to automatically stop after a certain amount of time being idle. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | body | no |  | The network configuration for customer VPC connectivity. |
| `architecture` | string | body | no |  | The CPU architecture of an application. |
| `imageConfiguration` | [ImageConfigurationInput](shapes-1.md#imageconfigurationinput) | body | no |  | The image configuration for all worker types. You can either set this parameter or `imageConfiguration` for each worker type in `workerTypeSpecifications`. |
| `workerTypeSpecifications` | map<string, [WorkerTypeSpecificationInput](shapes-1.md#workertypespecificationinput)> | body | no |  | The key-value pairs that specify worker type to `WorkerTypeSpecificationInput`. This parameter must contain all valid worker types for a Spark or Hive application. Valid worker types include `Driver` and `Executor` for Spark applications and `HiveDriver` and `TezTask` for Hive applications. You can either set image details in this parameter for each worker type, or in `imageConfiguration` for all worker types. |
| `runtimeConfiguration` | list<[Configuration](shapes-1.md#configuration)> | body | no | length 0..100 | The [Configuration](https://docs.aws.amazon.com/emr-serverless/latest/APIReference/API_Configuration.html) specifications to use when creating an application. Each configuration consists of a classification and properties. This configuration is applied to all the job runs submitted under the application. |
| `monitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | body | no |  | The configuration setting for monitoring. |
| `diskEncryptionConfiguration` | [DiskEncryptionConfiguration](shapes-1.md#diskencryptionconfiguration) | body | no |  | The configuration object that allows encrypting local disks. |
| `interactiveConfiguration` | [InteractiveConfiguration](shapes-1.md#interactiveconfiguration) | body | no |  | The interactive configuration object that enables the interactive use cases to use when running an application. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | body | no |  | The scheduler configuration for batch and streaming jobs running on this application. Supported with release labels emr-7.0.0 and above. |
| `identityCenterConfiguration` | [IdentityCenterConfigurationInput](shapes-1.md#identitycenterconfigurationinput) | body | no |  | The IAM Identity Center Configuration accepts the Identity Center instance parameter required to enable trusted identity propagation. This configuration allows identity propagation between integrated services and the Identity Center instance. |
| `jobLevelCostAllocationConfiguration` | [JobLevelCostAllocationConfiguration](shapes-1.md#joblevelcostallocationconfiguration) | body | no |  | The configuration object that enables job level cost allocation. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the application ID. |
| `name` | string | body | length 1..64; pattern `^[A-Za-z0-9._/#-]+$` | The output contains the name of the application. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+$` | The output contains the ARN of the application. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplication`

- Deletes an application. An application has to be in a stopped or created state in order to be deleted.
- HTTP: `DELETE /applications/{applicationId}`
- CLI: `aws emr-serverless delete-application`
- boto3: `delete_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:DeleteApplication`
- Idempotent

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that will be deleted. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplication`

- Displays detailed information about a specified application.
- HTTP: `GET /applications/{applicationId}`
- CLI: `aws emr-serverless get-application`
- boto3: `get_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:GetApplication`
- Read-only

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that will be described. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `application` | [Application](shapes-1.md#application) | body |  | The output displays information about the specified application. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDashboardForJobRun`

- Creates and returns a URL that you can use to access the application UIs for a job run.<br>For jobs in a running state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI.<br>Note:<br>The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you must invoke the API again to generate a new URL.
- HTTP: `GET /applications/{applicationId}/jobruns/{jobRunId}/dashboard`
- CLI: `aws emr-serverless get-dashboard-for-job-run`
- boto3: `get_dashboard_for_job_run` (client `emr-serverless`)
- IAM actions: `emr-serverless:AccessSystemProfileLogs`, `emr-serverless:GetDashboardForJobRun`, `glue:GetDatabases`, `glue:SearchTables`

Request (`GetDashboardForJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application. |
| `jobRunId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run. |
| `attempt` | integer | query `attempt` | no | range 1.. | An optimal parameter that indicates the amount of attempts for the job. If not specified, this value defaults to the attempt of the latest job. |
| `accessSystemProfileLogs` | boolean | query `accessSystemProfileLogs` | no |  | Allows access to system profile logs for Lake Formation-enabled jobs. Default is false. |

Response (`GetDashboardForJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `url` | string | body | length 1..2048 | The URL to view job run's dashboard. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetJobRun`

- Displays detailed information about a job run.
- HTTP: `GET /applications/{applicationId}/jobruns/{jobRunId}`
- CLI: `aws emr-serverless get-job-run`
- boto3: `get_job_run` (client `emr-serverless`)
- IAM actions: `emr-serverless:GetJobRun`
- Read-only

Request (`GetJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application on which the job run is submitted. |
| `jobRunId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run. |
| `attempt` | integer | query `attempt` | no | range 1.. | An optimal parameter that indicates the amount of attempts for the job. If not specified, this value defaults to the attempt of the latest job. |

Response (`GetJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobRun` | [JobRun](shapes-1.md#jobrun) | body |  | The output displays information about the job run. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourceDashboard`

- Returns a URL that you can use to access the application UIs for a specified resource, such as a session.<br>For resources in a running state, the application UI is a live user interface such as the Spark web UI. For terminated resources, the application UI is a persistent application user interface such as the Spark History Server.<br>Note:<br>The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you must invoke the API again to generate a new URL.
- HTTP: `GET /applications/{applicationId}/dashboard`
- CLI: `aws emr-serverless get-resource-dashboard`
- boto3: `get_resource_dashboard` (client `emr-serverless`)
- IAM actions: `emr-serverless:AccessSystemProfileLogs`, `emr-serverless:GetResourceDashboard`, `glue:GetDatabases`, `glue:SearchTables`
- Read-only

Request (`GetResourceDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the resource belongs to. |
| `resourceId` | string | query `resourceId` | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the resource. |
| `resourceType` | string | query `resourceType` | yes |  | The type of resource to access the dashboard for. Currently, only `Session` is supported. |
| `accessSystemProfileLogs` | boolean | query `accessSystemProfileLogs` | no |  | Allows access to system profile logs for Lake Formation-enabled sessions. Default is false. |

Response (`GetResourceDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `url` | string | body | length 1..2048 | A URL to the resource dashboard. For an active resource, this URL opens the live application UI. For a terminated resource, this URL opens the persistent application UI. This value is not included in the response if the URL is not available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSession`

- Displays detailed information about a session.
- HTTP: `GET /applications/{applicationId}/sessions/{sessionId}`
- CLI: `aws emr-serverless get-session`
- boto3: `get_session` (client `emr-serverless`)
- IAM actions: `emr-serverless:GetSession`
- Read-only

Request (`GetSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the session belongs to. |
| `sessionId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the session. |

Response (`GetSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `session` | [Session](shapes-1.md#session) | body |  | The output displays information about the session. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSessionEndpoint`

- Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the endpoint and token to connect a client to the session. Call this operation again when the authentication token expires to obtain a new token.
- HTTP: `GET /applications/{applicationId}/sessions/{sessionId}/endpoint`
- CLI: `aws emr-serverless get-session-endpoint`
- boto3: `get_session_endpoint` (client `emr-serverless`)
- IAM actions: `emr-serverless:GetSessionEndpoint`
- Read-only

Request (`GetSessionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the session belongs to. |
| `sessionId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the session. |

Response (`GetSessionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the application. |
| `sessionId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the session. |
| `endpoint` | string | body | length 1..256 | The endpoint URL for connecting to the session. |
| `authToken` | string | body | length 1..8000; sensitive | The authentication token for connecting to the session endpoint. Call `GetSessionEndpoint` again to obtain a new token before it expires. |
| `authTokenExpiresAt` | timestamp | body |  | The expiration time of the authentication token. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplications`

- Lists applications based on a set of parameters.
- HTTP: `GET /applications`
- CLI: `aws emr-serverless list-applications`
- boto3: `list_applications` (client `emr-serverless`)
- IAM actions: `emr-serverless:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `applications`
- Read-only

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The token for the next set of application results. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of applications that can be listed. |
| `states` | list<string> | query `states` | no | length 1..7 | An optional filter for application states. Note that if this filter contains multiple states, the resulting list will be grouped by the state. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applications` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | The output lists the specified applications. |
| `nextToken` | string | body | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The output displays the token for the next set of application results. This is required for pagination and is available as a response of the previous request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobRunAttempts`

- Lists all attempt of a job run.
- HTTP: `GET /applications/{applicationId}/jobruns/{jobRunId}/attempts`
- CLI: `aws emr-serverless list-job-run-attempts`
- boto3: `list_job_run_attempts` (client `emr-serverless`)
- IAM actions: `emr-serverless:ListJobRunAttempts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobRunAttempts`
- Read-only

Request (`ListJobRunAttemptsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application for which to list job runs. |
| `jobRunId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run to list. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The token for the next set of job run attempt results. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of job run attempts to list. |

Response (`ListJobRunAttemptsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobRunAttempts` | list<[JobRunAttemptSummary](shapes-1.md#jobrunattemptsummary)> | body |  | The array of the listed job run attempt objects. |
| `nextToken` | string | body | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The output displays the token for the next set of application results. This is required for pagination and is available as a response of the previous request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobRuns`

- Lists job runs based on a set of parameters.
- HTTP: `GET /applications/{applicationId}/jobruns`
- CLI: `aws emr-serverless list-job-runs`
- boto3: `list_job_runs` (client `emr-serverless`)
- IAM actions: `emr-serverless:ListJobRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobRuns`
- Read-only

Request (`ListJobRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application for which to list the job run. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The token for the next set of job run results. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of job runs that can be listed. |
| `createdAtAfter` | timestamp | query `createdAtAfter` | no |  | The lower bound of the option to filter by creation date and time. |
| `createdAtBefore` | timestamp | query `createdAtBefore` | no |  | The upper bound of the option to filter by creation date and time. |
| `states` | list<string> | query `states` | no | length 0..8 | An optional filter for job run states. Note that if this filter contains multiple states, the resulting list will be grouped by the state. |
| `mode` | string | query `mode` | no |  | The mode of the job runs to list. |

Response (`ListJobRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobRuns` | list<[JobRunSummary](shapes-1.md#jobrunsummary)> | body |  | The output lists information about the specified job runs. |
| `nextToken` | string | body | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The output displays the token for the next set of job run results. This is required for pagination and is available as a response of the previous request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSessions`

- Lists sessions for the specified application. You can filter sessions by state and creation time.
- HTTP: `GET /applications/{applicationId}/sessions`
- CLI: `aws emr-serverless list-sessions`
- boto3: `list_sessions` (client `emr-serverless`)
- IAM actions: `emr-serverless:ListSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sessions`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application to list sessions for. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The token for the next set of session results. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of sessions to return in each page of results. |
| `states` | list<string> | query `states` | no | length 1..8 | An optional filter for session states. Note that if this filter contains multiple states, the resulting list will be grouped by the state. |
| `createdAtAfter` | timestamp | query `createdAtAfter` | no |  | The lower bound of the option to filter by creation date and time. |
| `createdAtBefore` | timestamp | query `createdAtBefore` | no |  | The upper bound of the option to filter by creation date and time. |

Response (`ListSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessions` | list<[SessionSummary](shapes-1.md#sessionsummary)> | body |  | The output lists information about the specified sessions. |
| `nextToken` | string | body | length 1..1024; pattern `^[A-Za-z0-9_=-]+$` | The output displays the token for the next set of session results. This is required for pagination and is available as a response of the previous request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags assigned to the resources.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws emr-serverless list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `emr-serverless`)
- IAM actions: `emr-serverless:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+(\/jobruns\/[0-9a-zA-Z]+\|\/sessions\/[0-9a-zA-Z]+)?$` | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon EMR Serverless applications and job runs. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | The tags for the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartApplication`

- Starts a specified application and initializes initial capacity if configured.
- HTTP: `POST /applications/{applicationId}/start`
- CLI: `aws emr-serverless start-application`
- boto3: `start_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:StartApplication`
- Idempotent

Request (`StartApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application to start. |

Response (`StartApplicationResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartJobRun`

- Starts a job run.
- HTTP: `POST /applications/{applicationId}/jobruns`
- CLI: `aws emr-serverless start-job-run`
- boto3: `start_job_run` (client `emr-serverless`)
- IAM actions: `emr-serverless:StartJobRun`, `emr-serverless:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application on which to run the job. |
| `clientToken` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9._-]+$` | The client idempotency token of the job run to start. Its value must be unique for each request. |
| `executionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN for the job run. |
| `executionIamPolicy` | [JobRunExecutionIamPolicy](shapes-1.md#jobrunexecutioniampolicy) | body | no |  | You can pass an optional IAM policy. The resulting job IAM role permissions will be an intersection of this policy and the policy associated with your job execution role. |
| `jobDriver` | [JobDriver](shapes-1.md#jobdriver) | body | no |  | The job driver for the job run. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | body | no |  | The configuration overrides for the job run. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags assigned to the job run. |
| `executionTimeoutMinutes` | long | body | no | range 0..1000000 | The maximum duration, in minutes, for the job run. If the job run exceeds this duration, Amazon EMR Serverless cancels it automatically.<br>For BATCH mode job runs, the maximum value is 10080 minutes (7 days) starting with Amazon EMR release 7.11. Setting a value of 0 to disable the timeout is no longer supported for BATCH mode job runs. |
| `name` | string | body | no | length 1..256; pattern `.*\S.*` | The optional job run name. This doesn't have to be unique. |
| `mode` | string | body | no |  | The mode of the job run when it starts. |
| `retryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | body | no |  | The retry policy when job run starts. |
| `flexExecution` | [FlexExecution](shapes-1.md#flexexecution) | body | no |  | The Amazon EMR Serverless Flex settings for the job run. If you don't specify these settings, the job run doesn't use Flex capacity. |

Response (`StartJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output displays the application ID on which the job run was submitted. |
| `jobRunId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the started job run. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | This output displays the ARN of the job run.. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartSession`

- Creates and starts a new session on the specified application. The application must be in the `STARTED` state or have `AutoStart` enabled, and have interactive sessions enabled. This operation is supported for EMR release 7.13.0 and later.
- HTTP: `POST /applications/{applicationId}/sessions`
- CLI: `aws emr-serverless start-session`
- boto3: `start_session` (client `emr-serverless`)
- IAM actions: `emr-serverless:StartSession`, `emr-serverless:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application on which to start the session. |
| `clientToken` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9._-]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token, the server returns the successful response without performing the operation again. |
| `executionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN for the session. Amazon EMR Serverless uses this role to access Amazon Web Services resources on your behalf during session execution. |
| `configurationOverrides` | [SessionConfigurationOverrides](shapes-1.md#sessionconfigurationoverrides) | body | no |  | The configuration overrides for the session. Only runtime configuration overrides are supported. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags to assign to the session. |
| `idleTimeoutMinutes` | long | body | no | range 0..1000000 | The idle timeout in minutes for the session. After the session remains idle for this duration, Amazon EMR Serverless automatically terminates it. |
| `name` | string | body | no | length 1..256; pattern `.*\S.*` | The optional name for the session. |

Response (`StartSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the application ID on which the session was started. |
| `sessionId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the session. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/sessions\/[0-9a-zA-Z]+$` | The output contains the ARN of the session. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopApplication`

- Stops a specified application and releases initial capacity if configured. All scheduled and running jobs must be completed or cancelled before stopping an application.
- HTTP: `POST /applications/{applicationId}/stop`
- CLI: `aws emr-serverless stop-application`
- boto3: `stop_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:StopApplication`
- Idempotent

Request (`StopApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application to stop. |

Response (`StopApplicationResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web Services resources by attributes such as purpose, owner, or environment. When you have many resources of the same type, you can quickly identify a specific resource based on the tags you've assigned to it.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws emr-serverless tag-resource`
- boto3: `tag_resource` (client `emr-serverless`)
- IAM actions: `emr-serverless:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+(\/jobruns\/[0-9a-zA-Z]+\|\/sessions\/[0-9a-zA-Z]+)?$` | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon EMR Serverless applications and job runs. |
| `tags` | map<string, string> | body | yes | length 0..200 | The tags to add to the resource. A tag is an array of key-value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TerminateSession`

- Terminates the specified session. After you terminate a session, it enters the `TERMINATING` state and then the `TERMINATED` state. You can still access the Spark History Server for a terminated session through the `GetResourceDashboard` operation.
- HTTP: `DELETE /applications/{applicationId}/sessions/{sessionId}`
- CLI: `aws emr-serverless terminate-session`
- boto3: `terminate_session` (client `emr-serverless`)
- IAM actions: `emr-serverless:TerminateSession`
- Idempotent

Request (`TerminateSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the session belongs to. |
| `sessionId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the session to terminate. |

Response (`TerminateSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the application ID on which the session was terminated. |
| `sessionId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the terminated session. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from resources.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws emr-serverless untag-resource`
- boto3: `untag_resource` (client `emr-serverless`)
- IAM actions: `emr-serverless:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+(\/jobruns\/[0-9a-zA-Z]+\|\/sessions\/[0-9a-zA-Z]+)?$` | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon EMR Serverless applications and job runs. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApplication`

- Updates a specified application. An application has to be in a stopped or created state in order to be updated.
- HTTP: `PATCH /applications/{applicationId}`
- CLI: `aws emr-serverless update-application`
- boto3: `update_application` (client `emr-serverless`)
- IAM actions: `emr-serverless:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application to update. |
| `clientToken` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9._-]+$` | The client idempotency token of the application to update. Its value must be unique for each request. |
| `initialCapacity` | map<string, [InitialCapacityConfig](shapes-1.md#initialcapacityconfig)> | body | no | length 0..10 | The capacity to initialize when the application is updated. |
| `maximumCapacity` | [MaximumAllowedResources](shapes-1.md#maximumallowedresources) | body | no |  | The maximum capacity to allocate when the application is updated. This is cumulative across all workers at any given point in time during the lifespan of the application. No new resources will be created once any one of the defined limits is hit. |
| `autoStartConfiguration` | [AutoStartConfig](shapes-1.md#autostartconfig) | body | no |  | The configuration for an application to automatically start on job submission. |
| `autoStopConfiguration` | [AutoStopConfig](shapes-1.md#autostopconfig) | body | no |  | The configuration for an application to automatically stop after a certain amount of time being idle. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | body | no |  |  |
| `architecture` | string | body | no |  | The CPU architecture of an application. |
| `imageConfiguration` | [ImageConfigurationInput](shapes-1.md#imageconfigurationinput) | body | no |  | The image configuration to be used for all worker types. You can either set this parameter or `imageConfiguration` for each worker type in `WorkerTypeSpecificationInput`. |
| `workerTypeSpecifications` | map<string, [WorkerTypeSpecificationInput](shapes-1.md#workertypespecificationinput)> | body | no |  | The key-value pairs that specify worker type to `WorkerTypeSpecificationInput`. This parameter must contain all valid worker types for a Spark or Hive application. Valid worker types include `Driver` and `Executor` for Spark applications and `HiveDriver` and `TezTask` for Hive applications. You can either set image details in this parameter for each worker type, or in `imageConfiguration` for all worker types. |
| `interactiveConfiguration` | [InteractiveConfiguration](shapes-1.md#interactiveconfiguration) | body | no |  | The interactive configuration object that contains new interactive use cases when the application is updated. |
| `releaseLabel` | string | body | no | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release label for the application. You can change the release label to use a different release of Amazon EMR. |
| `runtimeConfiguration` | list<[Configuration](shapes-1.md#configuration)> | body | no | length 0..100 | The [Configuration](https://docs.aws.amazon.com/emr-serverless/latest/APIReference/API_Configuration.html) specifications to use when updating an application. Each configuration consists of a classification and properties. This configuration is applied across all the job runs submitted under the application. |
| `monitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | body | no |  | The configuration setting for monitoring. |
| `diskEncryptionConfiguration` | [DiskEncryptionConfiguration](shapes-1.md#diskencryptionconfiguration) | body | no |  | The configuration object that allows encrypting local disks. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | body | no |  | The scheduler configuration for batch and streaming jobs running on this application. Supported with release labels emr-7.0.0 and above. |
| `identityCenterConfiguration` | [IdentityCenterConfigurationInput](shapes-1.md#identitycenterconfigurationinput) | body | no |  | Specifies the IAM Identity Center configuration used to enable or disable trusted identity propagation. When provided, this configuration determines how the application interacts with IAM Identity Center for user authentication and access control. |
| `jobLevelCostAllocationConfiguration` | [JobLevelCostAllocationConfiguration](shapes-1.md#joblevelcostallocationconfiguration) | body | no |  | The configuration object that enables job level cost allocation. |

Response (`UpdateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `application` | [Application](shapes-1.md#application) | body |  | Information about the updated application. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/emr-serverless/2021-07-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr-serverless/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
