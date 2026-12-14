---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/nova-act/service/2025-08-22/nova-act-2025-08-22.json
---

# Nova Act Service data types (nova-act)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `nova-act`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/nova-act/service/2025-08-22/nova-act-2025-08-22.json#L3194-L3204 (shape `TraceLocationType`, lines 3194-3204 of the model file, verbatim):

```json
    "com.amazonaws.novaact#TraceLocationType": {
      "type": "enum",
      "members": {
        "S3": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "S3"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | You don't have sufficient permissions to perform this action. Verify your IAM permissions and try again. |

### ActError

- Kind: structure
- Error information when an act fails to execute successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..10000; sensitive | A human-readable description of the error that occurred. |
| `type` | string | no | length 1..100 | The type or category of error that occurred. |

### ActStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PENDING_CLIENT_ACTION` |  |
| `PENDING_HUMAN_ACTION` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### ActSummary

- Kind: structure
- Summary information about an act, including its status and execution timing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowRunId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run containing this act. |
| `sessionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session containing this act. |
| `actId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the act. |
| `status` | [ActStatus](shapes-1.md#actstatus) | yes |  | The current execution status of the act. |
| `startedAt` | timestamp | yes |  | The timestamp when the act started execution. |
| `endedAt` | timestamp | no |  | The timestamp when the act completed execution, if applicable. |
| `traceLocation` | [TraceLocation](shapes-1.md#tracelocation) | no |  | The location where trace information for this act is stored. |

### Call

- Kind: structure
- A request for the client to execute a specific tool with given parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `callId` | string | yes | length 1..100 | A unique identifier for this tool call, used to match results back to requests. |
| `input` | document | yes | sensitive | The input parameters for the tool call, formatted according to the tool's schema. |
| `name` | string | yes |  | The name of the tool to invoke, following the pattern 'tool.{toolName}' or 'browser.{browserAction}'. |

### CallResult

- Kind: structure
- The result returned from executing a tool call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `callId` | string | no | length 1..100 | The identifier of the tool call that this result corresponds to. |
| `content` | list<[CallResultContent](shapes-1.md#callresultcontent)> | yes | length 1..100 | The content returned by the tool execution, which can include text or other media types. |

### CallResultContent

- Kind: union
- Content returned from a tool call execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | Text content returned from the tool execution. |

### ClientInfo

- Kind: structure
- Information about the client making API requests, used for compatibility checking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `compatibilityVersion` | integer | yes |  | The compatibility version of the client, used to ensure API compatibility. |
| `sdkVersion` | string | no | pattern `^[\s\S]+$` | The version of the SDK being used by the client. |

### CompatibilityInformation

- Kind: structure
- Information about client compatibility and supported model versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientCompatibilityVersion` | integer | yes |  | The client compatibility version that was requested. |
| `supportedModelIds` | list<string> | yes |  | A list of model IDs that are supported for the client compatibility version. |
| `message` | string | no | pattern `^[\s\S]+$` | Additional information about compatibility requirements or recommendations. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The requested operation conflicts with the current state of the resource. |
| `resourceId` | string | yes | pattern `^[\s\S]+$` | The identifier of the resource that caused the conflict. |
| `resourceType` | string | yes | pattern `^[\s\S]+$` | The type of resource that caused the conflict. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Please try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The service encountered an internal error. Try again later. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |
| `reason` | [InternalServerExceptionReason](shapes-1.md#internalserverexceptionreason) | no |  | The reason for the internal server error. |

### InternalServerExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `InvalidModelGeneration` |  |
| `RequestTokenLimitExceeded` |  |

### ModelAlias

- Kind: structure
- An alias that provides a stable reference to a model version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasName` | string | yes | length 1..100 | The name of the model alias. |
| `latestModelId` | string | yes | length 1..100 | The model ID that this alias currently points to. |
| `resolvedModelId` | string | no | length 1..100 | The resolved model ID after alias resolution. |

### ModelLifecycle

- Kind: structure
- Lifecycle information for an AI model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ModelStatus](shapes-1.md#modelstatus) | yes |  | The current lifecycle status of the model. |

### ModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `LEGACY` |  |
| `DEPRECATED` |  |
| `PREVIEW` |  |

### ModelSummary

- Kind: structure
- Summary information about an available AI model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..100 | The unique identifier of the model. |
| `modelLifecycle` | [ModelLifecycle](shapes-1.md#modellifecycle) | yes |  | The lifecycle information for the model. |
| `minimumCompatibilityVersion` | integer | yes |  | The minimum client compatibility version required to use this model. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The specified resource was not found. |
| `resourceId` | string | yes | pattern `^[\s\S]+$` | The identifier of the resource that wasn't found. |
| `resourceType` | string | yes | pattern `^[\s\S]+$` | The type of resource that wasn't found. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The request would exceed one or more service quotas for your account. |
| `resourceId` | string | yes | pattern `^[\s\S]+$` | The identifier of the resource that exceeded the quota. |
| `resourceType` | string | yes | pattern `^[\s\S]+$` | The type of resource that exceeded the quota. |
| `serviceCode` | string | yes | pattern `^[\s\S]+$` | The service code for the quota that was exceeded. |
| `quotaCode` | string | yes | pattern `^[\s\S]+$` | The code for the specific quota that was exceeded. |

### SessionSummary

- Kind: structure
- Summary information about a session within a workflow run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the session. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to too many requests. Please try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The request was denied due to request throttling. |
| `serviceCode` | string | no | pattern `^[\s\S]+$` | The service code where throttling occurred. |
| `quotaCode` | string | no | pattern `^[\s\S]+$` | The quota code related to the throttling. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the throttled request. |

### ToolInputSchema

- Kind: union
- The schema definition for tool input parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `json` | document | no |  | The JSON schema that defines the expected input format for the tool. |

### ToolSpec

- Kind: structure
- Specification for a tool that acts can invoke, including its name, description, and input schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique name of the tool that acts will use to invoke it. |
| `description` | string | yes | length 1..10000; sensitive | A description of what the tool does and how it should be used. |
| `inputSchema` | [ToolInputSchema](shapes-1.md#toolinputschema) | yes | sensitive | The JSON schema that defines the expected input format for the tool. |

### TraceLocation

- Kind: structure
- Information about where trace data is stored for debugging and monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `locationType` | [TraceLocationType](shapes-1.md#tracelocationtype) | yes |  | The type of storage location for the trace data. |
| `location` | string | yes | pattern `^[\s\S]+$` | The specific location where the trace data is stored. |

### TraceLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input parameters for the request are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | The input fails to satisfy the constraints specified by the service. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Information about a field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[\s\S]+$` | The name of the field that failed validation. |
| `message` | string | yes | pattern `^[\s\S]+$` | A description of the validation error for this field. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FieldValidationFailed` |  |
| `InvalidStatus` |  |
| `GuardrailIntervened` |  |

### WorkflowDefinitionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### WorkflowDefinitionSummary

- Kind: structure
- Summary information about a workflow definition, used in list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowDefinitionArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov):nova-act:[a-z0-9-]+:[0-9]{12}:workflow-definition/[a-zA-Z0-9_-]{1,40}$` | The Amazon Resource Name (ARN) of the workflow definition. |
| `workflowDefinitionName` | string | yes | length 1..40; pattern `^[a-zA-Z0-9_-]{1,40}$` | The name of the workflow definition. |
| `createdAt` | timestamp | yes |  | The timestamp when the workflow definition was created. |
| `status` | [WorkflowDefinitionStatus](shapes-1.md#workflowdefinitionstatus) | yes |  | The current status of the workflow definition. |

### WorkflowExportConfig

- Kind: structure
- Configuration settings for exporting workflow execution data and logs to Amazon Simple Storage Service (Amazon S3).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.-]*[a-z0-9]$` | The name of your Amazon S3 bucket, that Nova Act uses to export your workflow data. Note that the IAM role used to access Nova Act must also have write permissions to this bucket. |
| `s3KeyPrefix` | string | no | length 1..100; pattern `^[a-zA-Z0-9!\-_.*'()]+(?:/[a-zA-Z0-9!\-_.*'()]+)*$` | An optional prefix for Amazon S3 object keys to organize exported data. |

### WorkflowRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |
| `DELETING` |  |

### WorkflowRunSummary

- Kind: structure
- Summary information about a workflow run, including execution status and timing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowRunArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov):nova-act:[a-z0-9-]+:[0-9]{12}:workflow-definition/[a-zA-Z0-9_-]{1,40}/workflow-run/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the workflow run. |
| `workflowRunId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the workflow run. |
| `status` | [WorkflowRunStatus](shapes-1.md#workflowrunstatus) | yes |  | The current execution status of the workflow run. |
| `startedAt` | timestamp | yes |  | The timestamp when the workflow run started execution. |
| `endedAt` | timestamp | no |  | The timestamp when the workflow run completed execution, if applicable. |
| `traceLocation` | [TraceLocation](shapes-1.md#tracelocation) | no |  | The location where trace information for this workflow run is stored. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/nova-act/service/2025-08-22/nova-act-2025-08-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
