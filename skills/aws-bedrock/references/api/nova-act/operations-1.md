---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/nova-act/service/2025-08-22/nova-act-2025-08-22.json
---

# Nova Act Service operations (nova-act)

## Signature / Usage

Operations of `nova-act` (sdkId `Nova Act`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAct`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}/sessions/{sessionId}/acts HTTP/1.1
```

## Options / Props

### `CreateAct`

- Creates a new AI task (act) within a session that can interact with tools and perform specific actions.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}/sessions/{sessionId}/acts` (success 201)
- CLI: `aws nova-act create-act`
- boto3: `create_act` (client `nova-act`)
- IAM actions: `nova-act:CreateAct`
- Idempotent

Request (`CreateActRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the session. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run containing the session. |
| `sessionId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session to create the act in. |
| `task` | string | body | yes | length 1..10000; sensitive | The task description that defines what the act should accomplish. |
| `toolSpecs` | list<[ToolSpec](shapes-1.md#toolspec)> | body | no | length ..100 | A list of tool specifications that the act can invoke to complete its task. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateActResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the created act. |
| `status` | [ActStatus](shapes-1.md#actstatus) | body |  | The initial status of the act after creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSession`

- Creates a new session context within a workflow run to manage conversation state and acts.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}/sessions` (success 201)
- CLI: `aws nova-act create-session`
- boto3: `create_session` (client `nova-act`)
- IAM actions: `nova-act:CreateSession`
- Idempotent

Request (`CreateSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the workflow run. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run to create the session in. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the created session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkflowDefinition`

- Creates a new workflow definition template that can be used to execute multiple workflow runs.
- HTTP: `PUT /workflow-definitions` (success 201)
- CLI: `aws nova-act create-workflow-definition`
- boto3: `create_workflow_definition` (client `nova-act`)
- IAM actions: `nova-act:CreateWorkflowDefinition`
- Idempotent

Request (`CreateWorkflowDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition. Must be unique within your account and region. |
| `description` | string | body | no | length 1..4000; sensitive | An optional description of the workflow definition's purpose and functionality. |
| `exportConfig` | [WorkflowExportConfig](shapes-1.md#workflowexportconfig) | body | no |  | Configuration for exporting workflow execution data to Amazon Simple Storage Service. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateWorkflowDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkflowDefinitionStatus](shapes-1.md#workflowdefinitionstatus) | body |  | The current status of the workflow definition after creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkflowRun`

- Creates a new execution instance of a workflow definition with specified parameters.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs` (success 201)
- CLI: `aws nova-act create-workflow-run`
- boto3: `create_workflow_run` (client `nova-act`)
- IAM actions: `nova-act:CreateWorkflowRun`
- Idempotent

Request (`CreateWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition to execute. |
| `modelId` | string | body | yes | length 1..100 | The ID of the AI model to use for workflow execution. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `logGroupName` | string | body | no | length 1..512; pattern `^[a-zA-Z0-9_/.-]+$` | The CloudWatch log group name for storing workflow execution logs. |
| `clientInfo` | [ClientInfo](shapes-1.md#clientinfo) | body | yes |  | Information about the client making the request, including compatibility version and SDK version. |

Response (`CreateWorkflowRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowRunId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the created workflow run. |
| `status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | body |  | The initial status of the workflow run after creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkflowDefinition`

- Deletes a workflow definition and all associated resources. This operation cannot be undone.
- HTTP: `DELETE /workflow-definitions/{workflowDefinitionName}` (success 202)
- CLI: `aws nova-act delete-workflow-definition`
- boto3: `delete_workflow_definition` (client `nova-act`)
- IAM actions: `nova-act:DeleteWorkflowDefinition`
- Idempotent

Request (`DeleteWorkflowDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition to delete. |

Response (`DeleteWorkflowDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkflowDefinitionStatus](shapes-1.md#workflowdefinitionstatus) | body |  | The status of the workflow definition after deletion request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkflowRun`

- Terminates and cleans up a workflow run, stopping all associated acts and sessions.
- HTTP: `DELETE /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}` (success 202)
- CLI: `aws nova-act delete-workflow-run`
- boto3: `delete_workflow_run` (client `nova-act`)
- IAM actions: `nova-act:DeleteWorkflowRun`
- Idempotent

Request (`DeleteWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the workflow run. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run to delete. |

Response (`DeleteWorkflowRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | body |  | The status of the workflow run after deletion request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWorkflowDefinition`

- Retrieves the details and configuration of a specific workflow definition.
- HTTP: `GET /workflow-definitions/{workflowDefinitionName}` (success 200)
- CLI: `aws nova-act get-workflow-definition`
- boto3: `get_workflow_definition` (client `nova-act`)
- IAM actions: `nova-act:GetWorkflowDefinition`
- Read-only

Request (`GetWorkflowDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition to retrieve. |

Response (`GetWorkflowDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition. |
| `arn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-us-gov):nova-act:[a-z0-9-]+:[0-9]{12}:workflow-definition/[a-zA-Z0-9_-]{1,40}$` | The Amazon Resource Name (ARN) of the workflow definition. |
| `createdAt` | timestamp | body |  | The timestamp when the workflow definition was created. |
| `description` | string | body | length 1..4000; sensitive | The description of the workflow definition. |
| `exportConfig` | [WorkflowExportConfig](shapes-1.md#workflowexportconfig) | body |  | The export configuration for the workflow definition. |
| `status` | [WorkflowDefinitionStatus](shapes-1.md#workflowdefinitionstatus) | body |  | The current status of the workflow definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWorkflowRun`

- Retrieves the current state, configuration, and execution details of a workflow run.
- HTTP: `GET /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}` (success 200)
- CLI: `aws nova-act get-workflow-run`
- boto3: `get_workflow_run` (client `nova-act`)
- IAM actions: `nova-act:GetWorkflowRun`
- Read-only

Request (`GetWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the workflow run. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run to retrieve. |

Response (`GetWorkflowRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowRunArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-us-gov):nova-act:[a-z0-9-]+:[0-9]{12}:workflow-definition/[a-zA-Z0-9_-]{1,40}/workflow-run/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the workflow run. |
| `workflowRunId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run. |
| `status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | body |  | The current execution status of the workflow run. |
| `startedAt` | timestamp | body |  | The timestamp when the workflow run started execution. |
| `endedAt` | timestamp | body |  | The timestamp when the workflow run completed execution, if applicable. |
| `modelId` | string | body | length 1..100 | The ID of the AI model being used for this workflow run. |
| `logGroupName` | string | body | length 1..512; pattern `^[a-zA-Z0-9_/.-]+$` | The CloudWatch log group name for this workflow run's logs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeActStep`

- Executes the next step of an act, processing tool call results and returning new tool calls if needed.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}/sessions/{sessionId}/acts/{actId}/invoke-step/` (success 200)
- CLI: `aws nova-act invoke-act-step`
- boto3: `invoke_act_step` (client `nova-act`)
- IAM actions: `nova-act:InvokeActStep`

Request (`InvokeActStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the act. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run containing the act. |
| `sessionId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session containing the act. |
| `actId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the act to invoke the next step for. |
| `callResults` | list<[CallResult](shapes-1.md#callresult)> | body | yes | length 1..100 | The results from previous tool calls that the act requested. |
| `previousStepId` | string | body | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the previous step, used for tracking execution flow. |

Response (`InvokeActStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `calls` | list<[Call](shapes-1.md#call)> | body |  | A list of tool calls that the act wants to execute in this step. |
| `stepId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for this execution step. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListActs`

- Lists all acts within a specific session with their current status and execution details.
- HTTP: `POST /workflow-definitions/{workflowDefinitionName}/acts` (success 200)
- CLI: `aws nova-act list-acts`
- boto3: `list_acts` (client `nova-act`)
- IAM actions: `nova-act:ListActs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `actSummaries`
- Read-only

Request (`ListActsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the session. |
| `workflowRunId` | string | query `workflowRunId` | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run containing the session. |
| `sessionId` | string | query `sessionId` | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session to list acts for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of acts to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | body | no |  | The sort order for the returned acts (ascending or descending). |

Response (`ListActsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actSummaries` | list<[ActSummary](shapes-1.md#actsummary)> | body |  | A list of summary information for acts in the session. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListModels`

- Lists all available AI models that can be used for workflow execution, including their status and compatibility information.
- HTTP: `POST /models` (success 200)
- CLI: `aws nova-act list-models`
- boto3: `list_models` (client `nova-act`)
- IAM actions: `nova-act:ListModels`
- Read-only

Request (`ListModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientCompatibilityVersion` | integer | query `clientCompatibilityVersion` | yes |  | The client compatibility version to filter models by compatibility. |

Response (`ListModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelSummaries` | list<[ModelSummary](shapes-1.md#modelsummary)> | body |  | A list of available AI models with their status and compatibility information. |
| `modelAliases` | list<[ModelAlias](shapes-1.md#modelalias)> | body |  | A list of model aliases that provide stable references to model versions. |
| `compatibilityInformation` | [CompatibilityInformation](shapes-1.md#compatibilityinformation) | body |  | Information about client compatibility and supported models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListSessions`

- Lists all sessions within a specific workflow run.
- HTTP: `POST /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}` (success 200)
- CLI: `aws nova-act list-sessions`
- boto3: `list_sessions` (client `nova-act`)
- IAM actions: `nova-act:ListSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sessionSummaries`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the workflow run. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run to list sessions for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of sessions to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | body | no |  | The sort order for the returned sessions (ascending or descending). |

Response (`ListSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionSummaries` | list<[SessionSummary](shapes-1.md#sessionsummary)> | body |  | A list of summary information for sessions in the workflow run. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkflowDefinitions`

- Lists all workflow definitions in your account with optional filtering and pagination.
- HTTP: `POST /workflow-definitions` (success 200)
- CLI: `aws nova-act list-workflow-definitions`
- boto3: `list_workflow_definitions` (client `nova-act`)
- IAM actions: `nova-act:ListWorkflowDefinitions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workflowDefinitionSummaries`
- Read-only

Request (`ListWorkflowDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of workflow definitions to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | body | no |  | The sort order for the returned workflow definitions (ascending or descending). |

Response (`ListWorkflowDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowDefinitionSummaries` | list<[WorkflowDefinitionSummary](shapes-1.md#workflowdefinitionsummary)> | body |  | A list of summary information for workflow definitions. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkflowRuns`

- Lists all workflow runs for a specific workflow definition with optional filtering and pagination.
- HTTP: `POST /workflow-definitions/{workflowDefinitionName}/workflow-runs` (success 200)
- CLI: `aws nova-act list-workflow-runs`
- boto3: `list_workflow_runs` (client `nova-act`)
- IAM actions: `nova-act:ListWorkflowRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workflowRunSummaries`
- Read-only

Request (`ListWorkflowRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition to list workflow runs for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of workflow runs to return in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | body | no |  | The sort order for the returned workflow runs (ascending or descending). |

Response (`ListWorkflowRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowRunSummaries` | list<[WorkflowRunSummary](shapes-1.md#workflowrunsummary)> | body |  | A list of summary information for workflow runs. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for retrieving the next page of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAct`

- Updates an existing act's configuration, status, or error information.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}/sessions/{sessionId}/acts/{actId}` (success 200)
- CLI: `aws nova-act update-act`
- boto3: `update_act` (client `nova-act`)
- IAM actions: `nova-act:UpdateAct`
- Idempotent

Request (`UpdateActRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the act. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run containing the act. |
| `sessionId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session containing the act. |
| `actId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the act to update. |
| `status` | [ActStatus](shapes-1.md#actstatus) | body | yes |  | The new status to set for the act. |
| `error` | [ActError](shapes-1.md#acterror) | body | no |  | Error information to associate with the act, if applicable. |

Response (`UpdateActResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkflowRun`

- Updates the configuration or state of an active workflow run.
- HTTP: `PUT /workflow-definitions/{workflowDefinitionName}/workflow-runs/{workflowRunId}` (success 200)
- CLI: `aws nova-act update-workflow-run`
- boto3: `update_workflow_run` (client `nova-act`)
- IAM actions: `nova-act:UpdateWorkflowRun`
- Idempotent

Request (`UpdateWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowDefinitionName` | string | uri | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition containing the workflow run. |
| `workflowRunId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run to update. |
| `status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | body | yes |  | The new status to set for the workflow run. |

Response (`UpdateWorkflowRunResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/nova-act/service/2025-08-22/nova-act-2025-08-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_nova-act.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/nova-act/2025-08-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/nova-act/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
