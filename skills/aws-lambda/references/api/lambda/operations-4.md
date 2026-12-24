---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json
---

# AWS Lambda operations (lambda) (part 4/4)

## Signature / Usage

Operations of `lambda` (sdkId `Lambda`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StopDurableExecutionsByFunction`, built from the `smithy.api#http` trait; no values or body.

```http
POST /2025-12-01/functions/{FunctionName}/durable-executions/stop HTTP/1.1
```

## Options / Props

### `StopDurableExecutionsByFunction`

- Starts a [durable execution job](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html) that stops the durable executions of a Lambda durable function that match the filters. Stopped executions change to `STOPPED` and can't be resumed. You get a job ID back right away. To track the job, call `GetDurableExecutionJob`, and to stop it, call `CancelDurableExecutionJob`.<br>To use this operation, you must also have permission for `lambda:StopDurableExecution` on the function's durable executions, because the job stops each execution by calling `StopDurableExecution` as you. If a stop request is denied or fails with an error that can't be retried, the job fails, and `FailureReason` says why. Executions that the job already stopped stay stopped. For more information, see [Permissions for durable execution jobs](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-bulk-job-permissions).<br>The job can miss an execution that changes status while the job runs, or one that started shortly before the job and isn't listed yet. If matching executions remain after the job finishes, start another job.<br>A function version can have one active job (status `IN_PROGRESS` or `CANCELLING`), and a job that covers all versions blocks every other job for the function. A conflicting request returns a `ResourceConflictException`. An account can have up to 5 active jobs in each Amazon Web Services Region. Beyond that, this operation returns a `TooManyRequestsException` with the reason `ConcurrentJobLimitExceeded`. Wait for a job to finish, or cancel one, before you start another. For more information, see [Stop job limits](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-limits).<br>For more information, see [Stopping executions in bulk](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html).
- HTTP: `POST /2025-12-01/functions/{FunctionName}/durable-executions/stop` (success 200)
- CLI: `aws lambda stop-durable-executions-by-function`
- boto3: `stop_durable_executions_by_function` (client `lambda`)
- IAM actions: `lambda:StopDurableExecutionsByFunction`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `lambda:StopDurableExecution`

Request (`StopDurableExecutionsByFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FunctionName` | string | uri | yes | length 1..256; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?$` | The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:<br>- Function name, such as `my-function` or `my-function:1` with a version.<br>- Function ARN, such as `arn:aws:lambda:us-west-2:123456789012:function:my-function`.<br>- Partial ARN, such as `123456789012:function:my-function`.<br>You can append a version number or `$LATEST` to any of the formats. For a function that uses Lambda Managed Instances, you can also append `$LATEST.PUBLISHED`. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `ExecutionStatuses` | list<[StopDurableExecutionsByFunctionStatusFilter](shapes-2.md#stopdurableexecutionsbyfunctionstatusfilter)> | body | yes | length 1..2 | The statuses of the executions to stop. Specify `RUNNING`, `PAUSED`, or both. Each status can appear only once. The job doesn't stop executions in other statuses, including `PAUSING`. |
| `Qualifier` | string | query `Qualifier` | no | length 1..128; pattern `^\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+$` | The function version whose executions to stop. Specify a version number or `$LATEST`. For a function that uses Lambda Managed Instances, you can also specify `$LATEST.PUBLISHED`. You can't specify an alias. If you also specify a version in `FunctionName`, the two values must match. If you don't specify a version, the job stops the executions of all versions. |
| `StartedBefore` | timestamp | body | no |  | Stop only executions that started before this time. The default is the time when Lambda receives the request, so the job doesn't stop executions that start after you call this operation. Specify the time in Unix timestamp format. To allow for clock differences, the value can be up to 15 minutes later than the current time. |
| `StopReason` | string | body | no | length 0..1024 | A description of why you're stopping the executions. `GetDurableExecutionJob` returns this value. Lambda doesn't add it to the stopped executions. Don't include sensitive information. |
| `DryRun` | boolean | body | no | model default `false` | Specifies whether to count the executions that match the filters without stopping them. `GetDurableExecutionJob` returns the count in `ApproximateExecutionsToStopCount`. A dry-run job counts toward the same job limits as a job that stops executions. The default value is `false`. For more information, see [Preview a stop job with a dry run](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-dry-run). |

Response (`StopDurableExecutionsByFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The ID of the job. Use this ID to get or cancel the job. |
| `JobStatus` | [DurableExecutionJobStatus](shapes-2.md#durableexecutionjobstatus) | body |  | The status of the job. A new job has the status `IN_PROGRESS`. |
| `JobType` | [DurableExecutionJobType](shapes-2.md#durableexecutionjobtype) | body |  | The type of job. |
| `StartTimestamp` | timestamp | body |  | The date and time when the job started, in Unix timestamp format. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateLayer`

- Updates the description of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) resource. The layer must be in the `Active` state. To change the layer's tags, use TagResource.<br>The layer's `LastUpdateStatus` is `InProgress` until the update finishes. Use GetLayer to check when the `LastUpdateStatus` is `Successful`.
- HTTP: `PUT /2018-10-31/layers/{LayerName}` (success 202)
- CLI: `aws lambda update-layer`
- boto3: `update_layer` (client `lambda`)
- IAM actions: `lambda:UpdateLayer`
- Idempotent

Request (`UpdateLayerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LayerName` | string | uri | yes | length 1..2048; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})$` | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length. |
| `Description` | string | body | no | length 0..256 | A description of the layer. If you don't specify a description, Lambda keeps the current one. To remove the description, specify an empty string. |

Response (`UpdateLayerResponse`):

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

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-2.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceException`](shapes-2.md#serviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lambda/service/2015-03-31/lambda-2015-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/lambda/2015-03-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
