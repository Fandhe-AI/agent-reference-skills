---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda operations (lambda) (part 3/4)

## Signature / Usage

Operations of `lambda` (sdkId `Lambda`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CancelDurableExecutionJob`

- Cancels a job. The job status changes to `CANCELLING`, and then to `CANCELLED`. If the job finishes before Lambda processes the cancellation, its status changes to `COMPLETED`, `FAILED`, or `TIMED_OUT` instead. Executions that the job already stopped stay stopped.<br>If the job status is already `CANCELLING` or `CANCELLED`, this operation returns a successful response with the current status. If the job already finished with the status `COMPLETED`, `FAILED`, or `TIMED_OUT`, this operation returns a `ResourceConflictException`.<br>For more information, see [Cancelling a job](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-cancel).
- HTTP: `POST /2025-12-01/functions/{FunctionName}/durable-execution-jobs/cancel` (success 200)
- CLI: `aws lambda cancel-durable-execution-job`
- boto3: `cancel_durable_execution_job` (client `lambda`)
- IAM actions: `lambda:CancelDurableExecutionJob`

Request (`CancelDurableExecutionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:<br>- Function name, such as `my-function` or `my-function:1` with a version.<br>- Function ARN, such as `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN, such as `123456789012:function:my-function`.<br>You can append a version number or `$LATEST` to any of the formats. For a function that uses Lambda Managed Instances, you can also append `$LATEST.PUBLISHED`. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>You don't need to specify a version. If you do, and the job wasn't started for that version or covers all versions, this operation returns a `ResourceNotFoundException`. |
| `JobId` | string | query `JobId` | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. `StopDurableExecutionsByFunction` returns this ID when it starts the job. |

Response (`CancelDurableExecutionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. |
| `JobStatus` | [DurableExecutionJobStatus](shapes-2.md#durableexecutionjobstatus) | body |  | The status of the job: `CANCELLING` or `CANCELLED`. |
| `JobType` | [DurableExecutionJobType](shapes-2.md#durableexecutionjobtype) | body |  | The type of job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateLayer`

- Creates an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) resource. You can add a description and tags to the layer. You can use tags with attribute-based access control (ABAC) to control access to the layer and its versions. For more information, see [Define permissions based on attributes with ABAC authorization](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html). To add a version to the layer, use PublishLayerVersion.<br>If the layer name has versions but no layer resource, those versions become versions of the new layer. Lambda uses the layer's tags for ABAC on requests for those versions. The versions and their permissions don't change. If a layer with this name already exists, `CreateLayer` returns `ResourceConflictException`.<br>The layer's `State` is `Pending` until the layer is ready. Use GetLayer to check when the `State` is `Active`.
- HTTP: `POST /2018-10-31/layers` (success 202)
- CLI: `aws lambda create-layer`
- boto3: `create_layer` (client `lambda`)
- IAM actions: `lambda:CreateLayer`, `lambda:TagResource`
- Idempotent

Request (`CreateLayerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | body | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `Description` | string | body | no | length 0..256 | A description of the layer. |
| `Tags` | map<string, string> | body | no |  | A list of tags to apply to the layer. |

Response (`CreateLayerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LayerName` | string | body | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the layer. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `Description` | string | body | length 0..256 | The description of the layer. |
| `State` | [LayerState](shapes-2.md#layerstate) | body |  | The current state of the layer. Possible values are `Pending`, `Active`, `Failed`, and `Deleting`. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the layer was last modified. |
| `StateReason` | string | body |  | The reason for the layer's current state. You get this value only when `State` is `Failed`. |
| `StateReasonCode` | [LayerStateReasonCode](shapes-2.md#layerstatereasoncode) | body |  | The reason code for the layer's current state. You get this value only when `State` is `Failed`. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update to the layer. CreateLayer doesn't return this value. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update to the layer. You get this value only when `LastUpdateStatus` is `Failed`. |
| `LastUpdateStatusReasonCode` | [LayerLastUpdateStatusReasonCode](shapes-2.md#layerlastupdatestatusreasoncode) | body |  | The reason code for the last update to the layer. You get this value only when `LastUpdateStatus` is `Failed`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteLayer`

- Deletes an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) resource and all of its versions. Lambda also deletes the permissions of each version and the tags of the layer.<br>The layer enters the `Deleting` state and might not be deleted immediately. You can't recover a deleted layer. After you delete a layer, it can take several minutes before you can create a layer with the same name. If the layer name has versions but no layer resource, `DeleteLayer` returns `ResourceNotFoundException`.
- HTTP: `DELETE /2018-10-31/layers/{LayerName}` (success 202)
- CLI: `aws lambda delete-layer`
- boto3: `delete_layer` (client `lambda`)
- IAM actions: `lambda:DeleteLayer`
- Idempotent

Request (`DeleteLayerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |

Response (`DeleteLayerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LayerName` | string | body | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the layer. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `Description` | string | body | length 0..256 | The description of the layer. |
| `State` | [LayerState](shapes-2.md#layerstate) | body |  | The current state of the layer. Possible values are `Pending`, `Active`, `Failed`, and `Deleting`. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the layer was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDurableExecutionJob`

- Returns details about a job, including its status. For a `StopDurableExecutionsByFunction` job, the response also includes the filters that you specified and how many executions the job has stopped. Lambda keeps a job for at least 90 days after it finishes.<br>For more information, see [Tracking jobs](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-track).
- HTTP: `GET /2025-12-01/functions/{FunctionName}/durable-execution-jobs/job` (success 200)
- CLI: `aws lambda get-durable-execution-job`
- boto3: `get_durable_execution_job` (client `lambda`)
- IAM actions: `lambda:GetDurableExecutionJob`
- Read-only

Request (`GetDurableExecutionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:<br>- Function name, such as `my-function` or `my-function:1` with a version.<br>- Function ARN, such as `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN, such as `123456789012:function:my-function`.<br>You can append a version number or `$LATEST` to any of the formats. For a function that uses Lambda Managed Instances, you can also append `$LATEST.PUBLISHED`. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>You don't need to specify a version. If you do, and the job wasn't started for that version or covers all versions, this operation returns a `ResourceNotFoundException`. |
| `JobId` | string | query `JobId` | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. `StopDurableExecutionsByFunction` returns this ID when it starts the job. |

Response (`GetDurableExecutionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. |
| `JobStatus` | [DurableExecutionJobStatus](shapes-2.md#durableexecutionjobstatus) | body |  | The job has one of the following statuses:<br>- `IN_PROGRESS` – The job is running. A job is active while its status is `IN_PROGRESS` or `CANCELLING`.<br>- `CANCELLING` – A `CancelDurableExecutionJob` request is cancelling the job. The job then changes to `CANCELLED`, or to `COMPLETED`, `FAILED`, or `TIMED_OUT` if it finishes before Lambda processes the cancellation.<br>- `CANCELLED` – A `CancelDurableExecutionJob` request cancelled the job.<br>- `COMPLETED` – The job processed every matching execution that it found.<br>- `FAILED` – The job failed. For details, see `FailureReason` in the `GetDurableExecutionJob` response.<br>- `TIMED_OUT` – The job didn't finish within 12 hours. |
| `JobType` | [DurableExecutionJobType](shapes-2.md#durableexecutionjobtype) | body |  | The type of job. |
| `StartTimestamp` | timestamp | body |  | The date and time when the job started, in Unix timestamp format. |
| `EndTimestamp` | timestamp | body |  | The date and time when the job finished, in Unix timestamp format. This field isn't present until the job reaches a final status. |
| `FailureReason` | string | body | length 0..1024 | The reason that the job failed or timed out. This field is only present when the job status is `FAILED` or `TIMED_OUT`. For more information, see [Find out why a job failed](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-why-failed). |
| `StopDurableExecutionsByFunctionDetails` | [StopDurableExecutionsByFunctionDetails](shapes-2.md#stopdurableexecutionsbyfunctiondetails) | body |  | The filters and progress of a `StopDurableExecutionsByFunction` job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetLayer`

- Gets information about an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) resource, including its state and description. To get information about a version of the layer, use GetLayerVersion.<br>If the layer name has versions but no layer resource, GetLayer returns `ResourceNotFoundException`. To get information about those versions, use ListLayerVersions and GetLayerVersion.
- HTTP: `GET /2018-10-31/layers/{LayerName}` (success 200)
- CLI: `aws lambda get-layer`
- boto3: `get_layer` (client `lambda`)
- IAM actions: `lambda:GetLayer`
- Read-only

Request (`GetLayerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |

Response (`GetLayerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LayerName` | string | body | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the layer. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `Description` | string | body | length 0..256 | The description of the layer. |
| `State` | [LayerState](shapes-2.md#layerstate) | body |  | The current state of the layer. Possible values are `Pending`, `Active`, `Failed`, and `Deleting`. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the layer was last modified. |
| `StateReason` | string | body |  | The reason for the layer's current state. You get this value only when `State` is `Failed`. |
| `StateReasonCode` | [LayerStateReasonCode](shapes-2.md#layerstatereasoncode) | body |  | The reason code for the layer's current state. You get this value only when `State` is `Failed`. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update to the layer. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update to the layer. You get this value only when `LastUpdateStatus` is `Failed`. |
| `LastUpdateStatusReasonCode` | [LayerLastUpdateStatusReasonCode](shapes-2.md#layerlastupdatestatusreasoncode) | body |  | The reason code for the last update to the layer. You get this value only when `LastUpdateStatus` is `Failed`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDurableExecutionJobs`

- Returns the jobs for a Lambda durable function, newest first. You can filter the results by job status, job type, and whether the job is a dry run.<br>If you specify a version in `FunctionName` or `Qualifier`, this operation returns only the jobs that you started for that version, not jobs that cover all versions. If you don't specify a version, this operation returns every job for the function. A job that you just started might not appear right away. To get a job by ID, call `GetDurableExecutionJob`.<br>For more information, see [Tracking jobs](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-track).
- HTTP: `GET /2025-12-01/functions/{FunctionName}/durable-execution-jobs` (success 200)
- CLI: `aws lambda list-durable-execution-jobs`
- boto3: `list_durable_execution_jobs` (client `lambda`)
- IAM actions: `lambda:ListDurableExecutionJobs`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `Jobs`
- Read-only

Request (`ListDurableExecutionJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:<br>- Function name, such as `my-function` or `my-function:1` with a version.<br>- Function ARN, such as `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN, such as `123456789012:function:my-function`.<br>You can append a version number or `$LATEST` to any of the formats. For a function that uses Lambda Managed Instances, you can also append `$LATEST.PUBLISHED`. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Return only the jobs that you started for this function version. Specify a version number or `$LATEST`. For a function that uses Lambda Managed Instances, you can also specify `$LATEST.PUBLISHED`. You can't specify an alias. If you also specify a version in `FunctionName`, the two values must match. |
| `JobStatuses` | list<[DurableExecutionJobStatus](shapes-2.md#durableexecutionjobstatus)> | query `JobStatuses` | no | length 1..6 | Return only the jobs that have one of these statuses. Each status can appear only once. Specify any of the following values:<br>- `IN_PROGRESS` – The job is running. A job is active while its status is `IN_PROGRESS` or `CANCELLING`.<br>- `CANCELLING` – A `CancelDurableExecutionJob` request is cancelling the job. The job then changes to `CANCELLED`, or to `COMPLETED`, `FAILED`, or `TIMED_OUT` if it finishes before Lambda processes the cancellation.<br>- `CANCELLED` – A `CancelDurableExecutionJob` request cancelled the job.<br>- `COMPLETED` – The job processed every matching execution that it found.<br>- `FAILED` – The job failed. For details, see `FailureReason` in the `GetDurableExecutionJob` response.<br>- `TIMED_OUT` – The job didn't finish within 12 hours. |
| `JobType` | [DurableExecutionJobType](shapes-2.md#durableexecutionjobtype) | query `JobType` | no |  | Return only the jobs of this type. |
| `DryRun` | boolean | query `DryRun` | no |  | Specifies whether to return only dry-run jobs (`true`) or only jobs that stop executions (`false`). If you don't specify this parameter, the response includes both. |
| `Marker` | string | query `Marker` | no |  | Specify the pagination token that's returned by a previous request to retrieve the next page of results. Use the same `FunctionName`, `Qualifier`, and filters as the previous request. A pagination token expires after 24 hours. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..1000; model default `100` | The maximum number of jobs to return (1-1000). The default is 100. |

Response (`ListDurableExecutionJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Jobs` | list<[DurableExecutionJob](shapes-2.md#durableexecutionjob)> | body |  | A list of jobs. |
| `NextMarker` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PauseDurableExecution`

- Pauses a running [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html). While an execution is paused, Lambda doesn't invoke your function, but pending operations such as waits and callbacks continue to complete.<br>If an invocation is in progress, the execution status changes to `PAUSING` until the invocation reaches its next checkpoint, and then changes to `PAUSED`. This operation returns a successful response while the execution status is still `RUNNING`, and the status changes when Lambda processes the request. For more information about pausing executions, see [Pausing and resuming durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-pause-resume.html).
- HTTP: `POST /2025-12-01/durable-executions/{DurableExecutionArn}/pause` (success 202)
- CLI: `aws lambda pause-durable-execution`
- boto3: `pause_durable_execution` (client `lambda`)
- IAM actions: `lambda:PauseDurableExecution`
- Idempotent

Request (`PauseDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide so that the request completes no more than one time. If you repeat a request with the same client token and parameters within 15 minutes, Lambda doesn't pause the execution again and returns a successful response instead of an error. |
| `Reason` | string | body | no | length 0..1024; sensitive | A description of why you're pausing the execution. Lambda records the reason in the execution history. |
| `ExecutionTimeoutPaused` | boolean | body | no | model default `true` | Specifies whether to pause the execution timeout while the execution is paused. If `true`, Lambda extends the execution timeout by the time the execution spends paused. An execution with a paused timeout still times out 366 days after it started. The default value is `true`. |

Response (`PauseDurableExecutionResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PublishLayerVersion`

- Creates an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) from a ZIP archive. Each time you call `PublishLayerVersion` with the same layer name, a new version is created.<br>Add layers to your function with CreateFunction or UpdateFunctionConfiguration.
- HTTP: `POST /2018-10-31/layers/{LayerName}/versions` (success 201)
- CLI: `aws lambda publish-layer-version`
- boto3: `publish_layer_version` (client `lambda`)
- IAM actions: `lambda:PublishLayerVersion`

Request (`PublishLayerVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `Description` | string | body | no | length 0..256 | The description of the version. |
| `Content` | [LayerVersionContentInput](shapes-2.md#layerversioncontentinput) | body | yes |  | The function layer archive. |
| `CompatibleArchitectures` | list<[Architecture](shapes-1.md#architecture)> | body | no | length 0..2 | A list of compatible [instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntimes` | list<[Runtime](shapes-2.md#runtime)> | body | no | length 0..15 | A list of compatible [function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Used for filtering with ListLayers and ListLayerVersions.<br>The following list includes deprecated runtimes. For more information, see [Runtime deprecation policy](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-support-policy). |
| `LicenseInfo` | string | body | no | length 0..512; pattern `^.*$` | The layer's software license. It can be any of the following:<br>- An [SPDX license identifier](https://spdx.org/licenses/). For example, `MIT`.<br>- The URL of a license hosted on the internet. For example, `https://opensource.org/licenses/MIT`.<br>- The full text of the license. |

Response (`PublishLayerVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | [LayerVersionContentOutput](shapes-2.md#layerversioncontentoutput) | body |  | Details about the layer version. |
| `LayerArn` | string | body | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+$` | The ARN of the layer. |
| `LayerVersionArn` | string | body | length 1..2048; pattern `^((arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+)\|(arn:[a-zA-Z0-9-]+:lambda:::awslayer:[a-zA-Z0-9-_]+))$` | The ARN of the layer version. |
| `Description` | string | body | length 0..256 | The description of the version. |
| `CreatedDate` | string | body | length 0..100; pattern `^.*$` | The date that the layer version was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Version` | long | body | model default `0` | The version number. |
| `CompatibleArchitectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 0..2 | A list of compatible [instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html). |
| `CompatibleRuntimes` | list<[Runtime](shapes-2.md#runtime)> | body | length 0..15 | The layer's compatible runtimes.<br>The following list includes deprecated runtimes. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `LicenseInfo` | string | body | length 0..512; pattern `^.*$` | The layer's software license. |

Errors: [`CodeStorageExceededException`](shapes-1.md#codestorageexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PublishLayerVersion`, lines 22703-22736 of the model file, verbatim): To create a Lambda layer version

```json
          {
            "documentation": "The following example creates a new Python library layer version. The command retrieves the layer content a file named layer.zip in the specified S3 bucket.",
            "input": {
              "CompatibleRuntimes": [
                "python3.6",
                "python3.7"
              ],
              "Content": {
                "S3Bucket": "lambda-layers-us-west-2-123456789012",
                "S3Key": "layer.zip"
              },
              "Description": "My Python layer",
              "LayerName": "my-layer",
              "LicenseInfo": "MIT"
            },
            "output": {
              "CompatibleRuntimes": [
                "python3.6",
                "python3.7"
              ],
              "Content": {
                "CodeSha256": "tv9jJO+rPbXUUXuRKi7CwHzKtLDkDRJLB3cC3Z/ouXo=",
                "CodeSize": 169,
                "Location": "https://awslambda-us-west-2-layers.s3.us-west-2.amazonaws.com/snapshots/123456789012/my-layer-4aaa2fbb-ff77-4b0a-ad92-5b78a716a96a?versionId=27iWyA73cCAYqyH..."
              },
              "CreatedDate": "2018-11-14T23:03:52.894+0000",
              "Description": "My Python layer",
              "LayerArn": "arn:aws:lambda:us-west-2:123456789012:layer:my-layer",
              "LayerVersionArn": "arn:aws:lambda:us-west-2:123456789012:layer:my-layer:1",
              "LicenseInfo": "MIT",
              "Version": 1
            },
            "title": "To create a Lambda layer version"
          }
```

### `PublishVersion`

- Creates a [version](https://docs.aws.amazon.com/lambda/latest/dg/versioning-aliases.html) from the current code and configuration of a Lambda Event Function. Use versions to create a snapshot of your function code and configuration that doesn't change.<br>Lambda doesn't publish a version if the function's configuration and code haven't changed since the last version. Use UpdateFunctionCode or UpdateFunctionConfiguration to update the function before publishing a version.<br>Clients can invoke versions directly or with an alias. To create an alias, use CreateAlias.
- HTTP: `POST /2015-03-31/functions/{FunctionName}/versions` (success 201)
- CLI: `aws lambda publish-version`
- boto3: `publish_version` (client `lambda`)
- IAM actions: `lambda:PublishVersion`

Request (`PublishVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `CodeSha256` | string | body | no |  | Only publish a version if the hash value matches the value that's specified. Use this option to avoid publishing a version if the function code has changed since you last updated it. You can get the hash for the version that you uploaded from the output of UpdateFunctionCode. |
| `Description` | string | body | no | length 0..256 | A description for the version to override the description in the function configuration. |
| `RevisionId` | string | body | no |  | Only update the function if the revision ID matches the ID that's specified. Use this option to avoid publishing a version if the function configuration has changed since you last updated it. |
| `PublishTo` | [FunctionVersionLatestPublished](shapes-1.md#functionversionlatestpublished) | body | no |  | Specifies where to publish the function version or configuration. |

Response (`FunctionConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | body | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name of the function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The function's Amazon Resource Name (ARN). |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The function's execution role. |
| `Handler` | string | body | length 0..128; pattern `^[^\s]+$` | The function that Lambda calls to begin running your function. |
| `CodeSize` | long | body | model default `0` | The size of the function's deployment package, in bytes. |
| `Description` | string | body | length 0..256 | The function's description. |
| `Timeout` | integer | body | range 1..5400 | The amount of time in seconds that Lambda allows a function to run before stopping it. |
| `MemorySize` | integer | body | range 128..32768 | The amount of memory available to the function at runtime. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the function was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `CodeSha256` | string | body |  | The SHA256 hash of the function's deployment package. |
| `Version` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the Lambda function. |
| `VpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | body |  | The function's networking configuration. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body |  | The function's dead letter queue. |
| `Environment` | [EnvironmentResponse](shapes-1.md#environmentresponse) | body |  | The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). Omitted from CloudTrail logs. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfigResponse](shapes-2.md#tracingconfigresponse) | body |  | The function's X-Ray tracing configuration. |
| `MasterArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | For Lambda@Edge functions, the ARN of the main function. |
| `RevisionId` | string | body |  | The latest updated revision of the function or alias. |
| `Layers` | list<[Layer](shapes-2.md#layer)> | body |  | The function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). |
| `State` | [State](shapes-2.md#state) | body |  | The current state of the function. When the state is `Inactive`, you can reactivate the function by invoking it. |
| `StateReason` | string | body |  | The reason for the function's current state. |
| `StateReasonCode` | [StateReasonCode](shapes-2.md#statereasoncode) | body |  | The reason code for the function's current state. When the code is `Creating`, you can't invoke or modify the function. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update that was performed on the function. This is first set to `Successful` after function creation completes. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update that was performed on the function. |
| `LastUpdateStatusReasonCode` | [LastUpdateStatusReasonCode](shapes-2.md#lastupdatestatusreasoncode) | body |  | The reason code for the last update that was performed on the function. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | length 0..1 | Connection settings for an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html). |
| `SigningProfileVersionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing profile version. |
| `SigningJobArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing job. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `ImageConfigResponse` | [ImageConfigResponse](shapes-1.md#imageconfigresponse) | body |  | The function's image configuration values. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 1..1 | The instruction set architecture that the function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStartResponse](shapes-2.md#snapstartresponse) | body |  | Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. For more information, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). |
| `RuntimeVersionConfig` | [RuntimeVersionConfig](shapes-2.md#runtimeversionconfig) | body |  | The ARN of the runtime and any errors that occured. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | body |  | The function's tenant isolation configuration settings. Determines whether the Lambda function runs on a shared or dedicated infrastructure per unique tenant. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `ConfigSha256` | string | body |  | The SHA256 hash of the function configuration. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body |  | The function's durable execution configuration settings, if the function is configured for durability. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

Errors: [`CodeStorageExceededException`](shapes-1.md#codestorageexceededexception), [`FunctionVersionsPerCapacityProviderLimitExceededException`](shapes-1.md#functionversionspercapacityproviderlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PublishVersion`, lines 22955-22990 of the model file, verbatim): To publish a version of a Lambda function

```json
          {
            "documentation": "This operation publishes a version of a Lambda function",
            "input": {
              "CodeSha256": "",
              "Description": "",
              "FunctionName": "myFunction"
            },
            "output": {
              "CodeSha256": "YFgDgEKG3ugvF1+pX64gV6tu9qNuIYNUdgJm8nCxsm4=",
              "CodeSize": 5797206,
              "Description": "Process image objects from Amazon S3.",
              "Environment": {
                "Variables": {
                  "BUCKET": "my-bucket-1xpuxmplzrlbh",
                  "PREFIX": "inbound"
                }
              },
              "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
              "FunctionName": "my-function",
              "Handler": "index.handler",
              "KMSKeyArn": "arn:aws:kms:us-west-2:123456789012:key/b0844d6c-xmpl-4463-97a4-d49f50839966",
              "LastModified": "2020-04-10T19:06:32.563+0000",
              "LastUpdateStatus": "Successful",
              "MemorySize": 256,
              "RevisionId": "b75dcd81-xmpl-48a8-a75a-93ba8b5b9727",
              "Role": "arn:aws:iam::123456789012:role/lambda-role",
              "Runtime": "nodejs12.x",
              "State": "Active",
              "Timeout": 5,
              "TracingConfig": {
                "Mode": "Active"
              },
              "Version": "1"
            },
            "title": "To publish a version of a Lambda function"
          }
```

### `PutFunctionCodeSigningConfig`

- Update the code signing configuration for the function. Changes to the code signing configuration take effect the next time a user tries to deploy a code package to the function.
- HTTP: `PUT /2020-06-30/functions/{FunctionName}/code-signing-config` (success 200)
- CLI: `aws lambda put-function-code-signing-config`
- boto3: `put_function_code_signing_config` (client `lambda`)
- IAM actions: `lambda:PutFunctionCodeSigningConfig`

Request (`PutFunctionCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeSigningConfigArn` | string | body | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response (`PutFunctionCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfigArn` | string | body | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |
| `FunctionName` | string | body | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutFunctionConcurrency`

- Sets the maximum number of simultaneous executions for a Lambda Event Function, and reserves capacity for that concurrency level.<br>Concurrency settings apply to the function as a whole, including all published versions and the unpublished version. Reserving concurrency both ensures that your function has capacity to process the specified number of events simultaneously, and prevents it from scaling beyond that level. Use GetFunction to see the current setting for a function.<br>Use GetAccountSettings to see your Regional concurrency limit. You can reserve concurrency for as many functions as you like, as long as you leave at least 100 simultaneous executions unreserved for functions that aren't configured with a per-function limit. For more information, see [Lambda function scaling](https://docs.aws.amazon.com/lambda/latest/dg/invocation-scaling.html).
- HTTP: `PUT /2017-10-31/functions/{FunctionName}/concurrency` (success 200)
- CLI: `aws lambda put-function-concurrency`
- boto3: `put_function_concurrency` (client `lambda`)
- IAM actions: `lambda:PutFunctionConcurrency`

Request (`PutFunctionConcurrencyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `ReservedConcurrentExecutions` | integer | body | yes | range 0.. | The number of simultaneous executions to reserve for the function. |

Response (`Concurrency`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReservedConcurrentExecutions` | integer | body | range 0.. | The number of concurrent executions that are reserved for this function. For more information, see [Managing Lambda reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutFunctionConcurrency`, lines 23226-23236 of the model file, verbatim): To configure a reserved concurrency limit for a function

```json
          {
            "documentation": "The following example configures 100 reserved concurrent executions for the my-function function.",
            "input": {
              "FunctionName": "my-function",
              "ReservedConcurrentExecutions": 100
            },
            "output": {
              "ReservedConcurrentExecutions": 100
            },
            "title": "To configure a reserved concurrency limit for a function"
          }
```

### `PutFunctionEventInvokeConfig`

- Configures options for [asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html) on a function, version, or alias. If a configuration already exists for a function, version, or alias, this operation overwrites it. If you exclude any settings, they are removed. To set one option without affecting existing settings for other options, use UpdateFunctionEventInvokeConfig.<br>By default, Lambda retries an asynchronous invocation twice if the function returns an error. It retains events in a queue for up to six hours. When an event fails all processing attempts or stays in the asynchronous invocation queue for too long, Lambda discards it. To retain discarded events, configure a dead-letter queue with UpdateFunctionConfiguration.<br>To send an invocation record to a queue, topic, S3 bucket, function, or event bus, specify a [destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html#invocation-async-destinations). You can configure separate destinations for successful invocations (on-success) and events that fail all processing attempts (on-failure). You can configure destinations in addition to or instead of a dead-letter queue.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type.
- HTTP: `PUT /2019-09-25/functions/{FunctionName}/event-invoke-config` (success 200)
- CLI: `aws lambda put-function-event-invoke-config`
- boto3: `put_function_event_invoke_config` (client `lambda`)
- IAM actions: `lambda:PutFunctionEventInvokeConfig`

Request (`PutFunctionEventInvokeConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name - `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN - `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | A version number or alias name. |
| `MaximumRetryAttempts` | integer | body | no | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | body | no | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body | no |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

Response (`FunctionEventInvokeConfig`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | body |  | The date and time that the configuration was last updated. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function. |
| `MaximumRetryAttempts` | integer | body | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | body | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutFunctionEventInvokeConfig`, lines 23317-23335 of the model file, verbatim): To configure error handling for asynchronous invocation

```json
          {
            "documentation": "The following example sets a maximum event age of one hour and disables retries for the specified function.",
            "input": {
              "FunctionName": "my-function",
              "MaximumEventAgeInSeconds": 3600,
              "MaximumRetryAttempts": 0
            },
            "output": {
              "DestinationConfig": {
                "OnFailure": {},
                "OnSuccess": {}
              },
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:$LATEST",
              "LastModified": "2016-11-21T19:49:20.006Z",
              "MaximumEventAgeInSeconds": 3600,
              "MaximumRetryAttempts": 0
            },
            "title": "To configure error handling for asynchronous invocation"
          }
```

### `PutFunctionRecursionConfig`

- Sets the [recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) configuration for a Lambda Event Function.<br>When you configure a Lambda function to output to the same service or resource that invokes the function, it's possible to create an infinite recursive loop. For example, a Lambda function might write a message to an Amazon Simple Queue Service (Amazon SQS) queue, which then invokes the same function. This invocation causes the function to write another message to the queue, which in turn invokes the function again.<br>Lambda can detect certain types of recursive loops shortly after they occur. When Lambda detects a recursive loop and your function's recursive loop detection configuration is set to `Terminate`, it stops your function being invoked and notifies you.
- HTTP: `PUT /2024-08-31/functions/{FunctionName}/recursion-config` (success 200)
- CLI: `aws lambda put-function-recursion-config`
- boto3: `put_function_recursion_config` (client `lambda`)
- IAM actions: `lambda:PutFunctionRecursionConfig`

Request (`PutFunctionRecursionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `RecursiveLoop` | [RecursiveLoop](shapes-2.md#recursiveloop) | body | yes |  | If you set your function's recursive loop detection configuration to `Allow`, Lambda doesn't take any action when it detects your function being invoked as part of a recursive loop. We recommend that you only use this setting if your design intentionally uses a Lambda function to write data back to the same Amazon Web Services resource that invokes it.<br>If you set your function's recursive loop detection configuration to `Terminate`, Lambda stops your function being invoked and notifies you when it detects your function being invoked as part of a recursive loop.<br>By default, Lambda sets your function's configuration to `Terminate`.<br>Important:<br>If your design intentionally uses a Lambda function to write data back to the same Amazon Web Services resource that invokes the function, then use caution and implement suitable guard rails to prevent unexpected charges being billed to your Amazon Web Services account. To learn more about best practices for using recursive invocation patterns, see [Recursive patterns that cause run-away Lambda functions](https://serverlessland.com/content/service/lambda/guides/aws-lambda-operator-guide/recursive-runaway) in Serverless Land. |

Response (`PutFunctionRecursionConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecursiveLoop` | [RecursiveLoop](shapes-2.md#recursiveloop) | body |  | The status of your function's recursive loop detection configuration.<br>When this value is set to `Allow`and Lambda detects your function being invoked as part of a recursive loop, it doesn't take any action.<br>When this value is set to `Terminate` and Lambda detects your function being invoked as part of a recursive loop, it stops your function being invoked and notifies you. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutFunctionScalingConfig`

- Sets the scaling configuration for a Lambda Managed Instances function. The scaling configuration defines the minimum and maximum number of execution environments that can be provisioned for the function, allowing you to control scaling behavior and resource allocation.
- HTTP: `PUT /2025-11-30/functions/{FunctionName}/function-scaling-config` (success 202)
- CLI: `aws lambda put-function-scaling-config`
- boto3: `put_function_scaling_config` (client `lambda`)
- IAM actions: `lambda:PutFunctionScalingConfig`

Request (`PutFunctionScalingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)$` | The name or ARN of the Lambda function. |
| `Qualifier` | string | query `Qualifier` | yes | length 1..128; pattern `^(\$LATEST\.PUBLISHED\|[0-9]+)$` | Specify a version or alias to set the scaling configuration for a published version of the function. |
| `FunctionScalingConfig` | [FunctionScalingConfig](shapes-1.md#functionscalingconfig) | body | no |  | The scaling configuration to apply to the function, including minimum and maximum execution environment limits. |

Response (`PutFunctionScalingConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionState` | [State](shapes-2.md#state) | body |  | The current state of the function after applying the scaling configuration. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutProvisionedConcurrencyConfig`

- Adds a provisioned concurrency configuration to a function's alias or version.
- HTTP: `PUT /2019-09-30/functions/{FunctionName}/provisioned-concurrency` (success 202)
- CLI: `aws lambda put-provisioned-concurrency-config`
- boto3: `put_provisioned_concurrency_config` (client `lambda`)
- IAM actions: `lambda:PutProvisionedConcurrencyConfig`
- Idempotent

Request (`PutProvisionedConcurrencyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | yes | length 1..128; pattern `^(\|[a-zA-Z0-9$_-]+)$` | The version number or alias name. |
| `ProvisionedConcurrentExecutions` | integer | body | yes | range 1.. | The amount of provisioned concurrency to allocate for the version or alias. |

Response (`PutProvisionedConcurrencyConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestedProvisionedConcurrentExecutions` | integer | body | range 1.. | The amount of provisioned concurrency requested. |
| `AllocatedProvisionedConcurrentExecutions` | integer | body | range 0.. | The amount of provisioned concurrency allocated. When a weighted alias is used during linear and canary deployments, this value fluctuates depending on the amount of concurrency that is provisioned for the function versions. |
| `AvailableProvisionedConcurrentExecutions` | integer | body | range 0.. | The amount of provisioned concurrency available. |
| `Status` | [ProvisionedConcurrencyStatusEnum](shapes-2.md#provisionedconcurrencystatusenum) | body |  | The status of the allocation process. |
| `StatusReason` | string | body |  | For failed allocations, the reason that provisioned concurrency could not be allocated. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that a user last updated the configuration, in [ISO 8601 format](https://www.iso.org/iso-8601-date-and-time-format.html). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutProvisionedConcurrencyConfig`, lines 23650-23664 of the model file, verbatim): To allocate provisioned concurrency

```json
          {
            "documentation": "The following example allocates 100 provisioned concurrency for the BLUE alias of the specified function.",
            "input": {
              "FunctionName": "my-function",
              "ProvisionedConcurrentExecutions": 100,
              "Qualifier": "BLUE"
            },
            "output": {
              "AllocatedProvisionedConcurrentExecutions": 0,
              "LastModified": "2019-11-21T19:32:12+0000",
              "RequestedProvisionedConcurrentExecutions": 100,
              "Status": "IN_PROGRESS"
            },
            "title": "To allocate provisioned concurrency"
          }
```

### `PutResourcePolicy`

- Adds a [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) to a Lambda resource. Resource-based policies grant access to other [Amazon Web Services accounts](https://docs.aws.amazon.com/lambda/latest/dg/permissions-function-cross-account.html), [organizations](https://docs.aws.amazon.com/lambda/latest/dg/permissions-function-organization.html), or [services](https://docs.aws.amazon.com/lambda/latest/dg/permissions-function-services.html). Resource-based policies apply to a single Lambda resource (for example, a function, function version, or function alias).<br>Important:<br>This operation replaces any existing policy on the Lambda resource. If you previously added permissions using the AddPermission operation, the new policy overwrites those permissions.
- HTTP: `PUT /2026-07-09/resource-policy/{ResourceArn}` (success 200)
- CLI: `aws lambda put-resource-policy`
- boto3: `put_resource_policy` (client `lambda`)
- IAM actions: `lambda:AddPermission`, `lambda:PutResourcePolicy`, `lambda:RemovePermission`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..512; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_])+)?\|runtime/[a-zA-Z0-9-_./]+)$` | The Amazon Resource Name (ARN) of the Lambda resource you want to add the policy to. You can use a qualified or an unqualified ARN. The value must be a complete ARN, and the operation does not accept wildcard characters. |
| `Policy` | string | body | yes | length 1..20480; pattern `^[\s\S]+$` | The policy document you want to add to your Lambda resource. This is formatted as a JSON string.<br>For more information, see [Working with resource-based policies in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) in the Lambda Developer Guide. |
| `RevisionId` | string | body | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The revision ID that the existing policy must match for the replacement to proceed. If the revision ID doesn't match, the operation fails with a `PreconditionFailedException` error. To retrieve the current revision ID, use the GetResourcePolicy operation. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body | length 1..20480; pattern `^[\s\S]+$` | The resource-based policy that Lambda adds to the resource. |
| `RevisionId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The revision ID of the policy that Lambda adds to your Lambda resource. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PolicyLengthExceededException`](shapes-2.md#policylengthexceededexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`PublicPolicyException`](shapes-2.md#publicpolicyexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutRuntimeManagementConfig`

- Sets the runtime management configuration for a function's version. For more information, see [Runtime updates](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html).
- HTTP: `PUT /2021-07-20/functions/{FunctionName}/runtime-management-config` (success 200)
- CLI: `aws lambda put-runtime-management-config`
- boto3: `put_runtime_management_config` (client `lambda`)
- IAM actions: `lambda:AssociateRuntimeVersion`, `lambda:PutRuntimeManagementConfig`

Request (`PutRuntimeManagementConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version of the function. This can be `$LATEST` or a published version number. If no value is specified, the configuration for the `$LATEST` version is returned. |
| `UpdateRuntimeOn` | [UpdateRuntimeOn](shapes-2.md#updateruntimeon) | body | yes |  | Specify the runtime update mode.<br>- Auto (default) - Automatically update to the most recent and secure runtime version using a [Two-phase runtime version rollout](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-two-phase). This is the best choice for most customers to ensure they always benefit from runtime updates.<br>- Function update - Lambda updates the runtime of your function to the most recent and secure runtime version when you update your function. This approach synchronizes runtime updates with function deployments, giving you control over when runtime updates are applied and allowing you to detect and mitigate rare runtime update incompatibilities early. When using this setting, you need to regularly update your functions to keep their runtime up-to-date.<br>- Manual - You specify a runtime version in your function configuration. The function will use this runtime version indefinitely. In the rare case where a new runtime version is incompatible with an existing function, this allows you to roll back your function to an earlier runtime version. For more information, see [Roll back a runtime version](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-rollback). |
| `RuntimeVersionArn` | string | body | no | length 26..2048; pattern `^((arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}::runtime:.+)\|(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[A-Za-z0-9_.-]{1,128}/version/[A-Za-z0-9_.-]{1,128}))$` | The ARN of the runtime version you want the function to use.<br>Note:<br>This is only required if you're using the Manual runtime update mode. |

Response (`PutRuntimeManagementConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpdateRuntimeOn` | [UpdateRuntimeOn](shapes-2.md#updateruntimeon) | body |  | The runtime update mode. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the function |
| `RuntimeVersionArn` | string | body | length 26..2048; pattern `^((arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}::runtime:.+)\|(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[A-Za-z0-9_.-]{1,128}/version/[A-Za-z0-9_.-]{1,128}))$` | The ARN of the runtime the function is configured to use. If the runtime update mode is manual, the ARN is returned, otherwise `null` is returned. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `RemoveLayerVersionPermission`

- Removes a statement from the permissions policy for a version of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). For more information, see AddLayerVersionPermission.
- HTTP: `DELETE /2018-10-31/layers/{LayerName}/versions/{VersionNumber}/policy/{StatementId}` (success 204)
- CLI: `aws lambda remove-layer-version-permission`
- boto3: `remove_layer_version_permission` (client `lambda`)
- IAM actions: `lambda:RemoveLayerVersionPermission`

Request (`RemoveLayerVersionPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `VersionNumber` | long | uri | yes |  | The version number. |
| `StatementId` | string | uri | yes | length 1..100; pattern `^([a-zA-Z0-9-_]+)$` | The identifier that was specified when the statement was added. |
| `RevisionId` | string | query `RevisionId` | no |  | Only update the policy if the revision ID matches the ID specified. Use this option to avoid modifying a policy that has changed since you last read it. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `RemoveLayerVersionPermission`, lines 24204-24212 of the model file, verbatim): To delete layer-version permissions

```json
          {
            "documentation": "The following example deletes permission for an account to configure a layer version.",
            "input": {
              "LayerName": "my-layer",
              "StatementId": "xaccount",
              "VersionNumber": 1
            },
            "title": "To delete layer-version permissions"
          }
```

### `RemovePermission`

- Revokes function-use permission from an Amazon Web Services service or another Amazon Web Services account. You can get the ID of the statement from the output of GetPolicy.
- HTTP: `DELETE /2015-03-31/functions/{FunctionName}/policy/{StatementId}` (success 204)
- CLI: `aws lambda remove-permission`
- boto3: `remove_permission` (client `lambda`)
- IAM actions: `lambda:RemovePermission`

Request (`RemovePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name – `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `StatementId` | string | uri | yes | length 1..100; pattern `^([a-zA-Z0-9-_.]+)$` | Statement ID of the permission to remove. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | Specify a version or alias to remove permissions from a published version of the function. |
| `RevisionId` | string | query `RevisionId` | no |  | Update the policy only if the revision ID matches the ID that's specified. Use this option to avoid modifying a policy that has changed since you last read it. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`PublicPolicyException`](shapes-2.md#publicpolicyexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `RemovePermission`, lines 24327-24335 of the model file, verbatim): To remove a Lambda function's permissions

```json
          {
            "documentation": "The following example removes a permissions statement named xaccount from the PROD alias of a function named my-function.",
            "input": {
              "FunctionName": "my-function",
              "Qualifier": "PROD",
              "StatementId": "xaccount"
            },
            "title": "To remove a Lambda function's permissions"
          }
```

### `ResumeDurableExecution`

- Resumes a paused [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html). If the pause interrupted an invocation, or an operation completed while the execution was paused, Lambda invokes your function. Otherwise, the execution continues to wait for its pending operations.<br>If the execution status is `PAUSING`, this operation cancels the pause, and the in-progress invocation continues. This operation returns a successful response while the execution status is still `PAUSED` or `PAUSING`, and the status changes to `RUNNING` when Lambda processes the request. For more information about resuming executions, see [Pausing and resuming durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-pause-resume.html).
- HTTP: `POST /2025-12-01/durable-executions/{DurableExecutionArn}/resume` (success 202)
- CLI: `aws lambda resume-durable-execution`
- boto3: `resume_durable_execution` (client `lambda`)
- IAM actions: `lambda:ResumeDurableExecution`
- Idempotent

Request (`ResumeDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide so that the request completes no more than one time. If you repeat a request with the same client token and parameters within 15 minutes, Lambda doesn't resume the execution again and returns a successful response instead of an error. |
| `Reason` | string | body | no | length 0..1024; sensitive | A description of why you're resuming the execution. Lambda records the reason in the execution history. |

Response (`ResumeDurableExecutionResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendDurableExecutionCallbackFailure`

- Sends a failure response for a callback operation in a durable execution. Use this API when an external system cannot complete a callback operation successfully.
- HTTP: `POST /2025-12-01/durable-execution-callbacks/{CallbackId}/fail`
- CLI: `aws lambda send-durable-execution-callback-failure`
- boto3: `send_durable_execution_callback_failure` (client `lambda`)
- IAM actions: `lambda:SendDurableExecutionCallbackFailure`

Request (`SendDurableExecutionCallbackFailureRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallbackId` | string | uri | yes | length 1..1024; pattern `^[A-Za-z0-9+/]+={0,2}$` | The unique identifier for the callback operation. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | payload | no |  | Error details describing why the callback operation failed. The combined size of all error fields is limited to 1 MB. |

Response (`SendDurableExecutionCallbackFailureResponse`):

(no members)

Errors: [`CallbackTimeoutException`](shapes-1.md#callbacktimeoutexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendDurableExecutionCallbackHeartbeat`

- Sends a heartbeat signal for a long-running callback operation to prevent timeout. Use this API to extend the callback timeout period while the external operation is still in progress.
- HTTP: `POST /2025-12-01/durable-execution-callbacks/{CallbackId}/heartbeat`
- CLI: `aws lambda send-durable-execution-callback-heartbeat`
- boto3: `send_durable_execution_callback_heartbeat` (client `lambda`)
- IAM actions: `lambda:SendDurableExecutionCallbackHeartbeat`

Request (`SendDurableExecutionCallbackHeartbeatRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallbackId` | string | uri | yes | length 1..1024; pattern `^[A-Za-z0-9+/]+={0,2}$` | The unique identifier for the callback operation. |

Response (`SendDurableExecutionCallbackHeartbeatResponse`):

(no members)

Errors: [`CallbackTimeoutException`](shapes-1.md#callbacktimeoutexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendDurableExecutionCallbackSuccess`

- Sends a successful completion response for a callback operation in a durable execution. Use this API when an external system has successfully completed a callback operation.
- HTTP: `POST /2025-12-01/durable-execution-callbacks/{CallbackId}/succeed`
- CLI: `aws lambda send-durable-execution-callback-success`
- boto3: `send_durable_execution_callback_success` (client `lambda`)
- IAM actions: `lambda:SendDurableExecutionCallbackSuccess`

Request (`SendDurableExecutionCallbackSuccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallbackId` | string | uri | yes | length 1..1024; pattern `^[A-Za-z0-9+/]+={0,2}$` | The unique identifier for the callback operation. |
| `Result` | blob | payload | no | length 0..1048576; sensitive | The result data from the successful callback operation. Maximum size is 1 MB. |

Response (`SendDurableExecutionCallbackSuccessResponse`):

(no members)

Errors: [`CallbackTimeoutException`](shapes-1.md#callbacktimeoutexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `StopDurableExecution`

- Stops a running or paused [durable execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html). The execution transitions to STOPPED status and cannot be resumed. Any in-progress operations are terminated.
- HTTP: `POST /2025-12-01/durable-executions/{DurableExecutionArn}/stop` (success 200)
- CLI: `aws lambda stop-durable-execution`
- boto3: `stop_durable_execution` (client `lambda`)
- IAM actions: `lambda:StopDurableExecution`

Request (`StopDurableExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurableExecutionArn` | string | uri | yes | length 1..1024; pattern `^arn:([a-zA-Z0-9-]+):lambda:([a-zA-Z0-9-]+):(\d{12}):function:([a-zA-Z0-9_-]+):(\$LATEST(?:\.PUBLISHED)?\|[0-9]+)/durable-execution/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the durable execution. |
| `Error` | [ErrorObject](shapes-1.md#errorobject) | payload | no |  | Optional error details explaining why the execution is being stopped. The combined size of all error fields is limited to 1 MB. |

Response (`StopDurableExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StopTimestamp` | timestamp | body |  | The timestamp when the execution was stopped (ISO 8601 format). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`KMSAccessDeniedException`](shapes-2.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-2.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-2.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-2.md#kmsnotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `TagResource`

- Adds [tags](https://docs.aws.amazon.com/lambda/latest/dg/tagging.html) to a function, event source mapping, code signing configuration, capacity provider, network connector, customer-managed runtime, or layer.
- HTTP: `POST /2017-03-31/tags/{Resource}` (success 204)
- CLI: `aws lambda tag-resource`
- boto3: `tag_resource` (client `lambda`)
- IAM actions: `lambda:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector):[a-zA-Z0-9-_]{1,64})$` | The resource's Amazon Resource Name (ARN). Note: Lambda does not support adding tags to versions or aliases, for example function versions or function aliases. |
| `Tags` | map<string, string> | body | yes |  | A list of tags to apply to the resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 27917-27926 of the model file, verbatim): To add tags to an existing Lambda function

```json
          {
            "documentation": "The following example adds a tag with the key name DEPARTMENT and a value of 'Department A' to the specified Lambda function.",
            "input": {
              "Resource": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
              "Tags": {
                "DEPARTMENT": "Department A"
              }
            },
            "title": "To add tags to an existing Lambda function"
          }
```

### `UntagResource`

- Removes [tags](https://docs.aws.amazon.com/lambda/latest/dg/tagging.html) from a function, event source mapping, code signing configuration, capacity provider, network connector, customer-managed runtime, or layer.
- HTTP: `DELETE /2017-03-31/tags/{Resource}` (success 204)
- CLI: `aws lambda untag-resource`
- boto3: `untag_resource` (client `lambda`)
- IAM actions: `lambda:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector):[a-zA-Z0-9-_]{1,64})$` | The resource's Amazon Resource Name (ARN). Note: Lambda does not support removing tags from versions or aliases, for example function versions or function aliases. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | A list of tag keys to remove from the resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 28571-28580 of the model file, verbatim): To remove tags from an existing Lambda function

```json
          {
            "documentation": "The following example removes the tag with the key name DEPARTMENT tag from the my-function Lambda function.",
            "input": {
              "Resource": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
              "TagKeys": [
                "DEPARTMENT"
              ]
            },
            "title": "To remove tags from an existing Lambda function"
          }
```

### `UpdateAlias`

- Updates the configuration of a Lambda Event Function [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html).
- HTTP: `PUT /2015-03-31/functions/{FunctionName}/aliases/{Name}` (success 200)
- CLI: `aws lambda update-alias`
- boto3: `update_alias` (client `lambda`)
- IAM actions: `lambda:UpdateAlias`

Request (`UpdateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name - `MyFunction`.<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Partial ARN - `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Name` | string | uri | yes | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | body | no | length 1..1024; pattern `^(\$LATEST(\.PUBLISHED)?\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | body | no | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | body | no |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html#configuring-alias-routing) of the alias. |
| `RevisionId` | string | body | no |  | Only update the alias if the revision ID matches the ID that's specified. Use this option to avoid modifying an alias that has changed since you last read it. |

Response (`AliasConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AliasArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the alias. |
| `Name` | string | body | length 1..128; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_]+)$` | The name of the alias. |
| `FunctionVersion` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The function version that the alias invokes. |
| `Description` | string | body | length 0..256 | A description of the alias. |
| `RoutingConfig` | [AliasRoutingConfiguration](shapes-1.md#aliasroutingconfiguration) | body |  | The [routing configuration](https://docs.aws.amazon.com/lambda/latest/dg/lambda-traffic-shifting-using-aliases.html) of the alias. |
| `RevisionId` | string | body |  | A unique identifier that changes when you update the alias. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateAlias`, lines 28665-28690 of the model file, verbatim): To update a function alias

```json
          {
            "documentation": "The following example updates the alias named BLUE to send 30% of traffic to version 2 and 70% to version 1.",
            "input": {
              "FunctionName": "my-function",
              "FunctionVersion": "2",
              "Name": "BLUE",
              "RoutingConfig": {
                "AdditionalVersionWeights": {
                  "1": 0.7
                }
              }
            },
            "output": {
              "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:BLUE",
              "Description": "Production environment BLUE.",
              "FunctionVersion": "2",
              "Name": "BLUE",
              "RevisionId": "594f41fb-xmpl-4c20-95c7-6ca5f2a92c93",
              "RoutingConfig": {
                "AdditionalVersionWeights": {
                  "1": 0.7
                }
              }
            },
            "title": "To update a function alias"
          }
```

### `UpdateCapacityProvider`

- Updates the configuration of an existing capacity provider.
- HTTP: `PUT /2025-11-30/capacity-providers/{CapacityProviderName}` (success 202)
- CLI: `aws lambda update-capacity-provider`
- boto3: `update_capacity_provider` (client `lambda`)
- IAM actions: `lambda:UpdateCapacityProvider`

Request (`UpdateCapacityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityProviderName` | string | uri | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:capacity-provider:[a-zA-Z0-9-_]+)\|[a-zA-Z0-9-_]+$` | The name of the capacity provider to update. |
| `CapacityProviderScalingConfig` | [CapacityProviderScalingConfig](shapes-1.md#capacityproviderscalingconfig) | body | no |  | The updated scaling configuration for the capacity provider. |
| `PropagateTags` | [PropagateTags](shapes-2.md#propagatetags) | body | no |  |  |
| `TelemetryConfig` | [CapacityProviderTelemetryConfig](shapes-1.md#capacityprovidertelemetryconfig) | body | no |  | The updated telemetry configuration for the capacity provider. |

Response (`UpdateCapacityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityProvider` | [CapacityProvider](shapes-1.md#capacityprovider) | body |  | Information about the updated capacity provider. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateCodeSigningConfig`

- Update the code signing configuration. Changes to the code signing configuration take effect the next time a user tries to deploy a code package to the function.
- HTTP: `PUT /2020-04-22/code-signing-configs/{CodeSigningConfigArn}` (success 200)
- CLI: `aws lambda update-code-signing-config`
- boto3: `update_code_signing_config` (client `lambda`)
- IAM actions: `lambda:UpdateCodeSigningConfig`

Request (`UpdateCodeSigningConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeSigningConfigArn` | string | uri | yes | length 0..200; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:code-signing-config:csc-[a-z0-9]{17}$` | The The Amazon Resource Name (ARN) of the code signing configuration. |
| `Description` | string | body | no | length 0..256 | Descriptive name for this code signing configuration. |
| `AllowedPublishers` | [AllowedPublishers](shapes-1.md#allowedpublishers) | body | no |  | Signing profiles for this code signing configuration. |
| `CodeSigningPolicies` | [CodeSigningPolicies](shapes-1.md#codesigningpolicies) | body | no |  | The code signing policy. |

Response (`UpdateCodeSigningConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeSigningConfig` | [CodeSigningConfig](shapes-1.md#codesigningconfig) | body |  | The code signing configuration |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception)

### `UpdateEventSourceMapping`

- Updates an event source mapping. You can change the function that Lambda invokes, or pause invocation and resume later from the same location.<br>For details about how to configure different event sources, see the following topics.<br>- [Amazon DynamoDB Streams](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html#services-dynamodb-eventsourcemapping)<br>- [Amazon Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html#services-kinesis-eventsourcemapping)<br>- [Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-eventsource)<br>- [Amazon MQ and RabbitMQ](https://docs.aws.amazon.com/lambda/latest/dg/with-mq.html#services-mq-eventsourcemapping)<br>- [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html)<br>- [Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/kafka-smaa.html)<br>- [Amazon DocumentDB](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb.html)<br>The following error handling options are available for stream sources (DynamoDB, Kinesis, Amazon MSK, and self-managed Apache Kafka):<br>- `BisectBatchOnFunctionError` – If the function returns an error, split the batch in two and retry.<br>- `MaximumRecordAgeInSeconds` – Discard records older than the specified age. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires<br>- `MaximumRetryAttempts` – Discard records after the specified number of retries. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires.<br>- `OnFailure` – Send discarded records to an Amazon SQS queue, Amazon SNS topic, Kafka topic, or Amazon S3 bucket. For more information, see [Adding a destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).<br>The following option is available only for DynamoDB and Kinesis event sources:<br>- `ParallelizationFactor` – Process multiple batches from each shard concurrently.<br>For information about which configuration parameters apply to each event source, see the following topics.<br>- [Amazon DynamoDB Streams](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html#services-ddb-params)<br>- [Amazon Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html#services-kinesis-params)<br>- [Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#services-sqs-params)<br>- [Amazon MQ and RabbitMQ](https://docs.aws.amazon.com/lambda/latest/dg/with-mq.html#services-mq-params)<br>- [Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#services-msk-parms)<br>- [Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html#services-kafka-parms)<br>- [Amazon DocumentDB](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb.html#docdb-configuration)
- HTTP: `PUT /2015-03-31/event-source-mappings/{UUID}` (success 202)
- CLI: `aws lambda update-event-source-mapping`
- boto3: `update_event_source_mapping` (client `lambda`)
- IAM actions: `lambda:UpdateEventSourceMapping`

Request (`UpdateEventSourceMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UUID` | string | uri | yes | length 36..36 | The identifier of the event source mapping. |
| `FunctionName` | string | body | no | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `MyFunction`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction`.<br>- Version or Alias ARN – `arn:aws:lambda:us-west-2:123456789012:function:MyFunction:PROD`.<br>- Partial ARN – `123456789012:function:MyFunction`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it's limited to 64 characters in length. |
| `Enabled` | boolean | body | no |  | When true, the event source mapping is active. When false, Lambda pauses polling and invocation.<br>Default: True |
| `BatchSize` | integer | body | no | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>- Amazon Kinesis – Default 100. Max 10,000.<br>- Amazon DynamoDB Streams – Default 100. Max 10,000.<br>- Amazon Simple Queue Service – Default 10. For standard queues the max is 10,000. For FIFO queues, the max is 10,000 if the event source mapping uses provisioned mode. Otherwise, the max is 10.<br>- Amazon Managed Streaming for Apache Kafka – Default 100. Max 10,000.<br>- Self-managed Apache Kafka – Default 100. Max 10,000.<br>- Amazon MQ (ActiveMQ and RabbitMQ) – Default 100. Max 10,000.<br>- DocumentDB – Default 100. Max 10,000. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body | no |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html). |
| `KMSKeyArn` | string | body | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). By default, Lambda does not encrypt your filter criteria object. Specify this property to encrypt data using your own customer managed key. |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body | no |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body | no |  |  |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body | no |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `MaximumBatchingWindowInSeconds` | integer | body | no | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For Kinesis, DynamoDB, and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For Kinesis, DynamoDB, and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode.<br>Not supported for Kafka event source mappings when `ConsumptionMode` is `Queue`. |
| `ParallelizationFactor` | integer | body | no | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process from each shard concurrently. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `MaximumRecordAgeInSeconds` | integer | body | no | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is infinite (-1). |
| `BisectBatchOnFunctionError` | boolean | body | no |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. |
| `MaximumRetryAttempts` | integer | body | no | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is infinite (-1). When set to infinite (-1), failed records are retried until the record expires.<br>For Kafka event source mappings with `ConsumptionMode` set to `Queue`, the value -1 (infinite retries) is not supported and the default is 0 (no retries). Lambda releases failed records back to the broker, which redelivers them up to the share group's `group.share.delivery.count.limit`. |
| `TumblingWindowInSeconds` | integer | body | no | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | no | length 0..23 | An array of authentication protocols or VPC components required to secure your event source. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | no | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body | no |  |  |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body | no |  |  |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body | no |  | Specific configuration settings for a DocumentDB event source. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body | no |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Response (`EventSourceMappingConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UUID` | string | body | length 36..36 | The identifier of the event source mapping. |
| `StartingPosition` | [EventSourcePosition](shapes-1.md#eventsourceposition) | body |  | The position in a stream from which to start reading. Required for Amazon Kinesis and Amazon DynamoDB Stream event sources. `AT_TIMESTAMP` is supported only for Amazon Kinesis streams, Amazon DocumentDB, Amazon MSK, and self-managed Apache Kafka. |
| `StartingPositionTimestamp` | timestamp | body |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading. `StartingPositionTimestamp` cannot be in the future. |
| `BatchSize` | integer | body | range 1..10000 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>Default value: Varies by service. For Amazon SQS, the default is 10. For all other services, the default is 100.<br>Related setting: When you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1. |
| `MaximumBatchingWindowInSeconds` | integer | body | range 0..300 | The maximum amount of time, in seconds, that Lambda spends gathering records before invoking the function. You can configure `MaximumBatchingWindowInSeconds` to any value from 0 seconds to 300 seconds in increments of seconds.<br>For streams and Amazon SQS event sources, the default batching window is 0 seconds. For Amazon MSK, Self-managed Apache Kafka, Amazon MQ, and DocumentDB event sources, the default batching window is 500 ms. Note that because you can only change `MaximumBatchingWindowInSeconds` in increments of seconds, you cannot revert back to the 500 ms default batching window after you have changed it. To restore the default batching window, you must create a new event source mapping.<br>Related setting: For streams and Amazon SQS event sources, when you set `BatchSize` to a value greater than 10, you must set `MaximumBatchingWindowInSeconds` to at least 1.<br>For Amazon SQS FIFO queues, you can set a batching window greater than 0 seconds only if the event source mapping uses provisioned mode. |
| `ParallelizationFactor` | integer | body | range 1..10 | (Kinesis and DynamoDB Streams only) The number of batches to process concurrently from each shard. The default value is 1. |
| `EventSourceArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon Resource Name (ARN) of the event source. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body |  | An object that defines the filter criteria that determine whether Lambda should process an event. For more information, see [Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).<br>If filter criteria is encrypted, this field shows up as `null` in the response of ListEventSourceMapping API calls. You can view this field in plaintext in the response of GetEventSourceMapping and DeleteEventSourceMapping calls if you have `kms:Decrypt` permissions for the correct KMS key. |
| `FilterCriteriaError` | [FilterCriteriaError](shapes-1.md#filtercriteriaerror) | body |  | An object that contains details about an error related to filter criteria encryption. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that Lambda uses to encrypt your function's [filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-basics). |
| `MetricsConfig` | [EventSourceMappingMetricsConfig](shapes-1.md#eventsourcemappingmetricsconfig) | body |  | The metrics configuration for your event source. For more information, see [Event source mapping metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html#event-source-mapping-metrics). |
| `LoggingConfig` | [EventSourceMappingLoggingConfig](shapes-1.md#eventsourcemappingloggingconfig) | body |  | (Amazon MSK, and self-managed Apache Kafka only) The logging configuration for your event source. For more information, see [Event source mapping logging](https://docs.aws.amazon.com/lambda/latest/dg/esm-logging.html). |
| `ScalingConfig` | [ScalingConfig](shapes-2.md#scalingconfig) | body |  | (Amazon SQS only) The scaling configuration for the event source. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#events-sqs-max-concurrency). |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function. |
| `LastModified` | timestamp | body |  | The date that the event source mapping was last updated or that its state changed. |
| `LastProcessingResult` | string | body |  | The result of the event source mapping's last processing attempt. |
| `State` | string | body |  | The state of the event source mapping. It can be one of the following: `Creating`, `Enabling`, `Enabled`, `Disabling`, `Disabled`, `Updating`, or `Deleting`. |
| `StateTransitionReason` | string | body |  | Indicates whether a user or Lambda made the last change to the event source mapping. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) A configuration object that specifies the destination of an event after Lambda processes it. |
| `Topics` | list<string> | body | length 1..1 | The name of the Kafka topic. |
| `Queues` | list<string> | body | length 1..1 | (Amazon MQ) The name of the Amazon MQ broker destination queue to consume. |
| `SourceAccessConfigurations` | list<[SourceAccessConfiguration](shapes-2.md#sourceaccessconfiguration)> | body | length 0..23 | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source. |
| `SelfManagedEventSource` | [SelfManagedEventSource](shapes-2.md#selfmanagedeventsource) | body |  | The self-managed Apache Kafka cluster for your event source. |
| `MaximumRecordAgeInSeconds` | integer | body | range -1..604800 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, Lambda never discards old records.<br>Note:<br>The minimum valid value for maximum record age is 60s. Although values less than 60 and greater than -1 fall within the parameter's absolute range, they are not allowed |
| `BisectBatchOnFunctionError` | boolean | body |  | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) If the function returns an error, split the batch in two and retry. The default value is false. |
| `MaximumRetryAttempts` | integer | body | range -1..10000 | (Kinesis, DynamoDB Streams, Amazon MSK, and self-managed Apache Kafka) Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, Lambda retries failed records until the record expires in the event source. |
| `TumblingWindowInSeconds` | integer | body | range 0..900 | (Kinesis and DynamoDB Streams only) The duration in seconds of a processing window for DynamoDB and Kinesis Streams event sources. A value of 0 seconds indicates no tumbling window. |
| `FunctionResponseTypes` | list<[FunctionResponseType](shapes-1.md#functionresponsetype)> | body | length 0..1 | (Kinesis, DynamoDB Streams, Amazon MSK, self-managed Apache Kafka, and Amazon SQS) A list of current response type enums applied to the event source mapping. |
| `AmazonManagedKafkaEventSourceConfig` | [AmazonManagedKafkaEventSourceConfig](shapes-1.md#amazonmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for an Amazon Managed Streaming for Apache Kafka (Amazon MSK) event source. |
| `SelfManagedKafkaEventSourceConfig` | [SelfManagedKafkaEventSourceConfig](shapes-2.md#selfmanagedkafkaeventsourceconfig) | body |  | Specific configuration settings for a self-managed Apache Kafka event source. |
| `DocumentDBEventSourceConfig` | [DocumentDBEventSourceConfig](shapes-1.md#documentdbeventsourceconfig) | body |  | Specific configuration settings for a DocumentDB event source. |
| `EventSourceMappingArn` | string | body | length 85..120; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the event source mapping. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](shapes-2.md#provisionedpollerconfig) | body |  | (Amazon SQS, Amazon MSK, and self-managed Apache Kafka only) The provisioned mode configuration for the event source. For more information, see [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-provisioned-mode). |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateEventSourceMapping`, lines 29040-29059 of the model file, verbatim): To update a Lambda function event source mapping

```json
          {
            "documentation": "This operation updates a Lambda function event source mapping",
            "input": {
              "BatchSize": 123,
              "Enabled": true,
              "FunctionName": "myFunction",
              "UUID": "a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"
            },
            "output": {
              "BatchSize": 123,
              "EventSourceArn": "arn:aws:s3:::examplebucket/*",
              "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:myFunction",
              "LastModified": "2016-11-21T19:49:20.006Z",
              "LastProcessingResult": "",
              "State": "",
              "StateTransitionReason": "",
              "UUID": "a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"
            },
            "title": "To update a Lambda function event source mapping"
          }
```

### `UpdateFunctionCode`

- Updates a Lambda Event Function's code. If code signing is enabled for the function, the code package must be signed by a trusted publisher. For more information, see [Configuring code signing for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html).<br>If the function's package type is `Image`, then you must specify the code package in `ImageUri` as the URI of a [container image](https://docs.aws.amazon.com/lambda/latest/dg/lambda-images.html) in the Amazon ECR registry.<br>If the function's package type is `Zip`, then you must specify the deployment package as a [.zip file archive](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-package.html#gettingstarted-package-zip). Enter the Amazon S3 bucket and key of the code .zip file location. You can also provide the function code inline using the `ZipFile` field.<br>The code in the deployment package must be compatible with the target instruction set architecture of the function (`x86-64` or `arm64`).<br>The function's code is locked when you publish a version. You can't modify the code of a published version, only the unpublished version.<br>Note:<br>For a function defined as a container image, Lambda resolves the image tag to an image digest. In Amazon ECR, if you update the image tag to a new image, Lambda does not automatically update the function.
- HTTP: `PUT /2015-03-31/functions/{FunctionName}/code` (success 200)
- CLI: `aws lambda update-function-code`
- boto3: `update_function_code` (client `lambda`)
- IAM actions: `lambda:UpdateFunctionCode`

Request (`UpdateFunctionCodeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `ZipFile` | blob | body | no | sensitive | The base64-encoded contents of the deployment package. Amazon Web Services SDK and CLI clients handle the encoding for you. Use only with a function defined with a .zip file archive deployment package. |
| `S3Bucket` | string | body | no | length 3..63; pattern `^[0-9A-Za-z\.\-_]*(?<!\.)$` | An Amazon S3 bucket in the same Amazon Web Services Region as your function. The bucket can be in a different Amazon Web Services account. Use only with a function defined with a .zip file archive deployment package. |
| `S3Key` | string | body | no | length 1..1024; pattern `^.*$` | The Amazon S3 key of the deployment package. Use only with a function defined with a .zip file archive deployment package. |
| `S3ObjectVersion` | string | body | no | length 1..1024; pattern `^.*$` | For versioned objects, the version of the deployment package object to use. |
| `S3ObjectStorageMode` | [S3ObjectStorageMode](shapes-2.md#s3objectstoragemode) | body | no |  | Specifies how the deployment package is stored. Valid values:<br>- `COPY` (default) – Uploads a copy of your deployment package to Lambda.<br>- `REFERENCE` – Lambda references the deployment package from the specified Amazon S3 bucket. |
| `ImageUri` | string | body | no |  | URI of a container image in the Amazon ECR registry. Do not use for a function defined with a .zip file archive. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | no | length 1..1 | The instruction set architecture that the function supports. Enter a string array with one of the valid values (arm64 or x86_64). The default value is `x86_64`. |
| `Publish` | boolean | body | no | model default `false` | Set to true to publish a new version of the function after updating the code. This has the same effect as calling PublishVersion separately. |
| `PublishTo` | [FunctionVersionLatestPublished](shapes-1.md#functionversionlatestpublished) | body | no |  | Specifies where to publish the function version or configuration. |
| `DryRun` | boolean | body | no | model default `false` | Set to true to validate the request parameters and access permissions without modifying the function code. |
| `RevisionId` | string | body | no |  | Update the function only if the revision ID matches the ID that's specified. Use this option to avoid modifying a function that has changed since you last read it. |
| `SourceKMSKeyArn` | string | body | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt your function's .zip deployment package. If you don't provide a customer managed key, Lambda uses an Amazon Web Services managed key. |

Response (`FunctionConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | body | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name of the function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The function's Amazon Resource Name (ARN). |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The function's execution role. |
| `Handler` | string | body | length 0..128; pattern `^[^\s]+$` | The function that Lambda calls to begin running your function. |
| `CodeSize` | long | body | model default `0` | The size of the function's deployment package, in bytes. |
| `Description` | string | body | length 0..256 | The function's description. |
| `Timeout` | integer | body | range 1..5400 | The amount of time in seconds that Lambda allows a function to run before stopping it. |
| `MemorySize` | integer | body | range 128..32768 | The amount of memory available to the function at runtime. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the function was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `CodeSha256` | string | body |  | The SHA256 hash of the function's deployment package. |
| `Version` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the Lambda function. |
| `VpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | body |  | The function's networking configuration. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body |  | The function's dead letter queue. |
| `Environment` | [EnvironmentResponse](shapes-1.md#environmentresponse) | body |  | The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). Omitted from CloudTrail logs. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfigResponse](shapes-2.md#tracingconfigresponse) | body |  | The function's X-Ray tracing configuration. |
| `MasterArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | For Lambda@Edge functions, the ARN of the main function. |
| `RevisionId` | string | body |  | The latest updated revision of the function or alias. |
| `Layers` | list<[Layer](shapes-2.md#layer)> | body |  | The function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). |
| `State` | [State](shapes-2.md#state) | body |  | The current state of the function. When the state is `Inactive`, you can reactivate the function by invoking it. |
| `StateReason` | string | body |  | The reason for the function's current state. |
| `StateReasonCode` | [StateReasonCode](shapes-2.md#statereasoncode) | body |  | The reason code for the function's current state. When the code is `Creating`, you can't invoke or modify the function. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update that was performed on the function. This is first set to `Successful` after function creation completes. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update that was performed on the function. |
| `LastUpdateStatusReasonCode` | [LastUpdateStatusReasonCode](shapes-2.md#lastupdatestatusreasoncode) | body |  | The reason code for the last update that was performed on the function. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | length 0..1 | Connection settings for an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html). |
| `SigningProfileVersionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing profile version. |
| `SigningJobArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing job. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `ImageConfigResponse` | [ImageConfigResponse](shapes-1.md#imageconfigresponse) | body |  | The function's image configuration values. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 1..1 | The instruction set architecture that the function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStartResponse](shapes-2.md#snapstartresponse) | body |  | Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. For more information, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). |
| `RuntimeVersionConfig` | [RuntimeVersionConfig](shapes-2.md#runtimeversionconfig) | body |  | The ARN of the runtime and any errors that occured. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | body |  | The function's tenant isolation configuration settings. Determines whether the Lambda function runs on a shared or dedicated infrastructure per unique tenant. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `ConfigSha256` | string | body |  | The SHA256 hash of the function configuration. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body |  | The function's durable execution configuration settings, if the function is configured for durability. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`CodeStorageExceededException`](shapes-1.md#codestorageexceededexception), [`CodeVerificationFailedException`](shapes-1.md#codeverificationfailedexception), [`InvalidCodeSignatureException`](shapes-1.md#invalidcodesignatureexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateFunctionCode`, lines 29331-29357 of the model file, verbatim): To update a Lambda function's code

```json
          {
            "documentation": "The following example replaces the code of the unpublished ($LATEST) version of a function named my-function with the contents of the specified zip file in Amazon S3.",
            "input": {
              "FunctionName": "my-function",
              "S3Bucket": "my-bucket-1xpuxmplzrlbh",
              "S3Key": "function.zip"
            },
            "output": {
              "CodeSha256": "PFn4S+er27qk+UuZSTKEQfNKG/XNn7QJs90mJgq6oH8=",
              "CodeSize": 308,
              "Description": "",
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function",
              "FunctionName": "my-function",
              "Handler": "index.handler",
              "LastModified": "2019-08-14T22:26:11.234+0000",
              "MemorySize": 128,
              "RevisionId": "873282ed-xmpl-4dc8-a069-d0c647e470c6",
              "Role": "arn:aws:iam::123456789012:role/lambda-role",
              "Runtime": "nodejs12.x",
              "Timeout": 3,
              "TracingConfig": {
                "Mode": "PassThrough"
              },
              "Version": "$LATEST"
            },
            "title": "To update a Lambda function's code"
          }
```

### `UpdateFunctionConfiguration`

- Modifies the version-specific settings of a Lambda Event Function.<br>When you update a function, Lambda provisions an instance of the function and its supporting resources. If your function connects to a VPC, this process can take a minute. During this time, you can't modify the function, but you can still invoke it. The `LastUpdateStatus`, `LastUpdateStatusReason`, and `LastUpdateStatusReasonCode` fields in the response from GetFunctionConfiguration indicate when the update is complete and the function is processing events with the new configuration. For more information, see [Lambda function states](https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html).<br>These settings can vary between versions of a function and are locked when you publish a version. You can't modify the configuration of a published version, only the unpublished version.<br>To configure function concurrency, use PutFunctionConcurrency. To grant invoke permissions to an Amazon Web Services account or Amazon Web Services service, use AddPermission.
- HTTP: `PUT /2015-03-31/functions/{FunctionName}/configuration` (success 200)
- CLI: `aws lambda update-function-configuration`
- boto3: `update_function_configuration` (client `lambda`)
- IAM actions: `lambda:AssociateRuntimeAlias`, `lambda:AssociateRuntimeVersion`, `lambda:GetLayerVersion`, `lambda:PassCapacityProvider`, `lambda:UpdateFunctionConfiguration`, `iam:PassRole`

Request (`UpdateFunctionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Role` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the function's execution role. |
| `Handler` | string | body | no | length 0..128; pattern `^[^\s]+$` | The name of the method within your code that Lambda calls to run your function. Handler is required if the deployment package is a .zip file archive. The format includes the file name. It can also include namespaces and other qualifiers, depending on the runtime. For more information, see [Lambda programming model](https://docs.aws.amazon.com/lambda/latest/dg/foundation-progmodel.html). |
| `Description` | string | body | no | length 0..256 | A description of the function. |
| `Timeout` | integer | body | no | range 1..5400 | The amount of time (in seconds) that Lambda allows a function to run before stopping it. The default is 3 seconds, and the maximum allowed value is 1,800 seconds. For functions using Lambda Managed Instances, asynchronous invocations and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) support a maximum allowed value of 5,400 seconds (90 minutes). For more information, see [Lambda execution environment](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-context.html). |
| `MemorySize` | integer | body | no | range 128..32768 | The amount of [memory available to the function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-memory-console) at runtime. Increasing the function memory also increases its CPU allocation. The default value is 128 MB. The value can be any multiple of 1 MB. |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | body | no |  | For network connectivity to Amazon Web Services resources in a VPC, specify a list of security groups and subnets in the VPC. When you connect a function to a VPC, it can access resources and the internet only through that VPC. For more information, see [Configuring a Lambda function to access resources in a VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html). |
| `Environment` | [Environment](shapes-1.md#environment) | body | no |  | Environment variables that are accessible from function code during execution. |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body | no |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body | no |  | A dead-letter queue configuration that specifies the queue or topic where Lambda sends asynchronous events when they fail processing. For more information, see [Dead-letter queues](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html#invocation-dlq). |
| `KMSKeyArn` | string | body | no | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfig](shapes-2.md#tracingconfig) | body | no |  | Set `Mode` to `Active` to sample and trace a subset of incoming requests with [X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html). |
| `RevisionId` | string | body | no |  | Update the function only if the revision ID matches the ID that's specified. Use this option to avoid modifying a function that has changed since you last read it. |
| `Layers` | list<string> | body | no |  | A list of [function layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) to add to the function's execution environment. Specify each layer by its ARN, including the version. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | no | length 0..1 | Connection settings for an Amazon EFS file system or an Amazon S3 Files file system. |
| `ImageConfig` | [ImageConfig](shapes-1.md#imageconfig) | body | no |  | [Container image configuration values](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-parms) that override the values in the container image Docker file. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body | no |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStart](shapes-2.md#snapstart) | body | no |  | The function's [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) setting. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body | no |  | The function's Amazon CloudWatch Logs configuration settings. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body | no |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body | no |  | Configuration settings for [durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), including execution timeout, retention period for execution history, and an optional ARN of the Key Management Service (KMS) customer managed key that is used to encrypt your durable execution's payload data, including input, output, and error payloads. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body | no |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body | no |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

Response (`FunctionConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | body | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name of the function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The function's Amazon Resource Name (ARN). |
| `Runtime` | [Runtime](shapes-2.md#runtime) | body |  | The identifier of the function's [runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html). Runtime is required if the deployment package is a .zip file archive. Specifying a runtime results in an error if you're deploying a function using a container image.<br>The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see [Runtime use after deprecation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels).<br>For a list of all currently supported runtimes, see [Supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported). |
| `Role` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The function's execution role. |
| `Handler` | string | body | length 0..128; pattern `^[^\s]+$` | The function that Lambda calls to begin running your function. |
| `CodeSize` | long | body | model default `0` | The size of the function's deployment package, in bytes. |
| `Description` | string | body | length 0..256 | The function's description. |
| `Timeout` | integer | body | range 1..5400 | The amount of time in seconds that Lambda allows a function to run before stopping it. |
| `MemorySize` | integer | body | range 128..32768 | The amount of memory available to the function at runtime. |
| `LastModified` | string | body | length 0..100; pattern `^.*$` | The date and time that the function was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `CodeSha256` | string | body |  | The SHA256 hash of the function's deployment package. |
| `Version` | string | body | length 1..1024; pattern `^(\$LATEST\|[0-9]+)$` | The version of the Lambda function. |
| `VpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | body |  | The function's networking configuration. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | body |  | The function's dead letter queue. |
| `Environment` | [EnvironmentResponse](shapes-1.md#environmentresponse) | body |  | The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html). Omitted from CloudTrail logs. |
| `KMSKeyArn` | string | body | length 0..10000; pattern `^(arn:(aws[a-zA-Z-]*)?:[a-z0-9-.]+:.*)\|()$` | The ARN of the Key Management Service (KMS) customer managed key that's used to encrypt the following resources:<br>- The function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-encryption).<br>- The function's [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html) snapshots.<br>- When used with `SourceKMSKeyArn`, the unzipped version of the .zip deployment package that's used for function invocations. For more information, see [Specifying a customer managed key for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/encrypt-zip-package.html#enable-zip-custom-encryption).<br>- The optimized version of the container image that's used for function invocations. Note that this is not the same key that's used to protect your container image in the Amazon Elastic Container Registry (Amazon ECR). For more information, see [Function lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#images-lifecycle).<br>If you don't provide a customer managed key, Lambda uses an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-cmk) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `TracingConfig` | [TracingConfigResponse](shapes-2.md#tracingconfigresponse) | body |  | The function's X-Ray tracing configuration. |
| `MasterArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | For Lambda@Edge functions, the ARN of the main function. |
| `RevisionId` | string | body |  | The latest updated revision of the function or alias. |
| `Layers` | list<[Layer](shapes-2.md#layer)> | body |  | The function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). |
| `State` | [State](shapes-2.md#state) | body |  | The current state of the function. When the state is `Inactive`, you can reactivate the function by invoking it. |
| `StateReason` | string | body |  | The reason for the function's current state. |
| `StateReasonCode` | [StateReasonCode](shapes-2.md#statereasoncode) | body |  | The reason code for the function's current state. When the code is `Creating`, you can't invoke or modify the function. |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-2.md#lastupdatestatus) | body |  | The status of the last update that was performed on the function. This is first set to `Successful` after function creation completes. |
| `LastUpdateStatusReason` | string | body |  | The reason for the last update that was performed on the function. |
| `LastUpdateStatusReasonCode` | [LastUpdateStatusReasonCode](shapes-2.md#lastupdatestatusreasoncode) | body |  | The reason code for the last update that was performed on the function. |
| `FileSystemConfigs` | list<[FileSystemConfig](shapes-1.md#filesystemconfig)> | body | length 0..1 | Connection settings for an [Amazon EFS file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) or an [Amazon S3 file system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html). |
| `SigningProfileVersionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing profile version. |
| `SigningJobArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The ARN of the signing job. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `ImageConfigResponse` | [ImageConfigResponse](shapes-1.md#imageconfigresponse) | body |  | The function's image configuration values. |
| `Architectures` | list<[Architecture](shapes-1.md#architecture)> | body | length 1..1 | The instruction set architecture that the function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `EphemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | body |  | The size of the function's `/tmp` directory in MB. The default value is 512, but can be any whole number between 512 and 10,240 MB. For functions that use `AcceleratorConfig`, the maximum is 32,768 MB. For more information, see [Configuring ephemeral storage (console)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html#configuration-ephemeral-storage). |
| `SnapStart` | [SnapStartResponse](shapes-2.md#snapstartresponse) | body |  | Set `ApplyOn` to `PublishedVersions` to create a snapshot of the initialized execution environment when you publish a function version. For more information, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). |
| `RuntimeVersionConfig` | [RuntimeVersionConfig](shapes-2.md#runtimeversionconfig) | body |  | The ARN of the runtime and any errors that occured. |
| `LoggingConfig` | [LoggingConfig](shapes-2.md#loggingconfig) | body |  | The function's Amazon CloudWatch Logs configuration settings. |
| `TenancyConfig` | [TenancyConfig](shapes-2.md#tenancyconfig) | body |  | The function's tenant isolation configuration settings. Determines whether the Lambda function runs on a shared or dedicated infrastructure per unique tenant. |
| `CapacityProviderConfig` | [CapacityProviderConfig](shapes-1.md#capacityproviderconfig) | body |  | Configuration for the capacity provider that manages compute resources for Lambda functions. |
| `ConfigSha256` | string | body |  | The SHA256 hash of the function configuration. |
| `DurableConfig` | [DurableConfig](shapes-1.md#durableconfig) | body |  | The function's durable execution configuration settings, if the function is configured for durability. |
| `RuntimeConfig` | [FunctionRuntimeConfig](shapes-1.md#functionruntimeconfig) | body |  | The customer-managed runtime configuration for your function. Specifies the customer-managed runtime and the runtime alias that your function uses. |
| `AcceleratorConfig` | [AcceleratorConfig](shapes-1.md#acceleratorconfig) | body |  | The accelerator resource settings for a Lambda execution environment, including the amount of accelerator memory to allocate. To use an accelerator, the function must also have a capacity provider configuration (`CapacityProviderConfig`) for Lambda Managed Instances. |

Errors: [`CodeSigningConfigNotFoundException`](shapes-1.md#codesigningconfignotfoundexception), [`CodeVerificationFailedException`](shapes-1.md#codeverificationfailedexception), [`InvalidCodeSignatureException`](shapes-1.md#invalidcodesignatureexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`PreconditionFailedException`](shapes-2.md#preconditionfailedexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateFunctionConfiguration`, lines 29562-29595 of the model file, verbatim): To update a Lambda function's configuration

```json
          {
            "documentation": "The following example modifies the memory size to be 256 MB for the unpublished ($LATEST) version of a function named my-function.",
            "input": {
              "DurableConfig": {
                "ExecutionTimeout": 3600,
                "RetentionPeriodInDays": 45
              },
              "FunctionName": "my-function",
              "MemorySize": 256
            },
            "output": {
              "CodeSha256": "PFn4S+er27qk+UuZSTKEQfNKG/XNn7QJs90mJgq6oH8=",
              "CodeSize": 308,
              "Description": "",
              "DurableConfig": {
                "ExecutionTimeout": 3600,
                "RetentionPeriodInDays": 45
              },
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function",
              "FunctionName": "my-function",
              "Handler": "index.handler",
              "LastModified": "2019-08-14T22:26:11.234+0000",
              "MemorySize": 256,
              "RevisionId": "873282ed-xmpl-4dc8-a069-d0c647e470c6",
              "Role": "arn:aws:iam::123456789012:role/lambda-role",
              "Runtime": "nodejs12.x",
              "Timeout": 3,
              "TracingConfig": {
                "Mode": "PassThrough"
              },
              "Version": "$LATEST"
            },
            "title": "To update a Lambda function's configuration"
          }
```

### `UpdateFunctionEventInvokeConfig`

- Updates the configuration for asynchronous invocation for a function, version, or alias.<br>To configure options for asynchronous invocation, use PutFunctionEventInvokeConfig.
- HTTP: `POST /2019-09-25/functions/{FunctionName}/event-invoke-config` (success 200)
- CLI: `aws lambda update-function-event-invoke-config`
- boto3: `update_function_event_invoke_config` (client `lambda`)
- IAM actions: `lambda:UpdateFunctionEventInvokeConfig`

Request (`UpdateFunctionEventInvokeConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda function, version, or alias.<br>Name formats<br>- Function name - `my-function` (name-only), `my-function:v1` (with alias).<br>- Function ARN - `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN - `123456789012:function:my-function`.<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | A version number or alias name. |
| `MaximumRetryAttempts` | integer | body | no | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | body | no | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body | no |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

Response (`FunctionEventInvokeConfig`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | body |  | The date and time that the configuration was last updated. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the function. |
| `MaximumRetryAttempts` | integer | body | range 0..2 | The maximum number of times to retry when the function returns an error. |
| `MaximumEventAgeInSeconds` | integer | body | range 60..21600 | The maximum age of a request that Lambda sends to a function for processing. |
| `DestinationConfig` | [DestinationConfig](shapes-1.md#destinationconfig) | body |  | A destination for events after they have been sent to a function for processing.<br>Destinations<br>- Function - The Amazon Resource Name (ARN) of a Lambda function.<br>- Queue - The ARN of a standard SQS queue.<br>- Bucket - The ARN of an Amazon S3 bucket.<br>- Topic - The ARN of a standard SNS topic.<br>- Event Bus - The ARN of an Amazon EventBridge event bus.<br>Note:<br>S3 buckets are supported only for on-failure destinations. To retain records of successful invocations, use another destination type. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateFunctionEventInvokeConfig`, lines 29864-29887 of the model file, verbatim): To update an asynchronous invocation configuration

```json
          {
            "documentation": "The following example adds an on-failure destination to the existing asynchronous invocation configuration for a function named my-function.",
            "input": {
              "DestinationConfig": {
                "OnFailure": {
                  "Destination": "arn:aws:sqs:us-east-2:123456789012:destination"
                }
              },
              "FunctionName": "my-function"
            },
            "output": {
              "DestinationConfig": {
                "OnFailure": {
                  "Destination": "arn:aws:sqs:us-east-2:123456789012:destination"
                },
                "OnSuccess": {}
              },
              "FunctionArn": "arn:aws:lambda:us-east-2:123456789012:function:my-function:$LATEST",
              "LastModified": 1573687896.493,
              "MaximumEventAgeInSeconds": 3600,
              "MaximumRetryAttempts": 0
            },
            "title": "To update an asynchronous invocation configuration"
          }
```

### `UpdateFunctionUrlConfig`

- Updates the configuration for a function URL of a Lambda Event Function.
- HTTP: `PUT /2021-10-31/functions/{FunctionName}/url` (success 200)
- CLI: `aws lambda update-function-url-config`
- boto3: `update_function_url_config` (client `lambda`)
- IAM actions: `lambda:UpdateFunctionUrlConfig`

Request (`UpdateFunctionUrlConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..140; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]{1,64})(:((?!\d+$)[0-9a-zA-Z-_]+))?$` | The name or ARN of the Lambda function.<br>Name formats<br>- Function name – `my-function`.<br>- Function ARN – `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN – `123456789012:function:my-function`.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^((?!^\d+$)^[0-9a-zA-Z-_]+$)$` | The alias name. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body | no |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `Cors` | [Cors](shapes-1.md#cors) | body | no |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | body | no |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

Response (`UpdateFunctionUrlConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionUrl` | string | body | length 40..100 | The HTTP URL endpoint for your function. |
| `FunctionArn` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of your function. |
| `AuthType` | [FunctionUrlAuthType](shapes-1.md#functionurlauthtype) | body |  | The type of authentication that your function URL uses. Set to `AWS_IAM` if you want to restrict access to authenticated users only. Set to `NONE` if you want to bypass IAM authentication to create a public endpoint. For more information, see [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html). |
| `Cors` | [Cors](shapes-1.md#cors) | body |  | The [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) settings for your function URL. |
| `CreationTime` | string | body | length 0..100; pattern `^.*$` | When the function URL was created, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `LastModifiedTime` | string | body | length 0..100; pattern `^.*$` | When the function URL configuration was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `InvokeMode` | [InvokeMode](shapes-2.md#invokemode) | body |  | Use one of the following options:<br>- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.<br>- `RESPONSE_STREAM` – Your function streams payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `PublishLayerVersion`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime deprecation policy." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `PublishLayerVersion`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `PublishVersion`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `UpdateFunctionCode`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UpdateFunctionConfiguration`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `UpdateFunctionConfiguration`: the model description of `Runtime` says "The following list includes deprecated runtimes. Lambda blocks creating new functions and updating existing functions shortly after each runtime is deprecated. For more information, see Runtime use after deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/lambda/2015-03-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `EventSourceMappingConfiguration.FilterCriteria` says "response of ListEventSourceMapping API calls"; the operation is `ListEventSourceMappings`; the model has no operation `ListEventSourceMapping`. The AWS Lambda API Reference (ListEventSourceMappings) (https://docs.aws.amazon.com/lambda/latest/dg/API_ListEventSourceMappings.html, retrieved 2026-12-02) states "Lists event source mappings.". The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
