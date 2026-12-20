---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json
---

# Amazon Augmented AI Runtime operations (sagemaker-a2i-runtime)

## Signature / Usage

Operations of `sagemaker-a2i-runtime` (sdkId `SageMaker A2I Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteHumanLoop`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /human-loops/{HumanLoopName} HTTP/1.1
```

## Options / Props

### `DeleteHumanLoop`

- Deletes the specified human loop for a flow definition.<br>If the human loop was deleted, this operation will return a `ResourceNotFoundException`.
- HTTP: `DELETE /human-loops/{HumanLoopName}` (success 200)
- CLI: `aws sagemaker-a2i-runtime delete-human-loop`
- boto3: `delete_human_loop` (client `sagemaker-a2i-runtime`)
- IAM actions: `sagemaker:DeleteHumanLoop`

Request (`DeleteHumanLoopRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HumanLoopName` | string | uri | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop that you want to delete. |

Response (`DeleteHumanLoopResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeHumanLoop`

- Returns information about the specified human loop. If the human loop was deleted, this operation will return a `ResourceNotFoundException` error.
- HTTP: `GET /human-loops/{HumanLoopName}` (success 200)
- CLI: `aws sagemaker-a2i-runtime describe-human-loop`
- boto3: `describe_human_loop` (client `sagemaker-a2i-runtime`)
- IAM actions: `sagemaker:DescribeHumanLoop`

Request (`DescribeHumanLoopRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HumanLoopName` | string | uri | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop that you want information about. |

Response (`DescribeHumanLoopResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The creation time when Amazon Augmented AI created the human loop. |
| `FailureReason` | string | body |  | The reason why a human loop failed. The failure reason is returned when the status of the human loop is `Failed`. |
| `FailureCode` | string | body |  | A failure code that identifies the type of failure.<br>Possible values: `ValidationError`, `Expired`, `InternalError` |
| `HumanLoopStatus` | [HumanLoopStatus](shapes-1.md#humanloopstatus) | body |  | The status of the human loop. |
| `HumanLoopName` | string | body | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop. The name must be lowercase, unique within the Region in your account, and can have up to 63 characters. Valid characters: a-z, 0-9, and - (hyphen). |
| `HumanLoopArn` | string | body | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:human-loop/` | The Amazon Resource Name (ARN) of the human loop. |
| `FlowDefinitionArn` | string | body | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow definition. |
| `HumanLoopOutput` | [HumanLoopOutput](shapes-1.md#humanloopoutput) | body |  | An object that contains information about the output of the human loop. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListHumanLoops`

- Returns information about human loops, given the specified parameters. If a human loop was deleted, it will not be included.
- HTTP: `GET /human-loops` (success 200)
- CLI: `aws sagemaker-a2i-runtime list-human-loops`
- boto3: `list_human_loops` (client `sagemaker-a2i-runtime`)
- IAM actions: `sagemaker:ListHumanLoops`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HumanLoopSummaries`, pageSize `MaxResults`

Request (`ListHumanLoopsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | query `CreationTimeAfter` | no |  | (Optional) The timestamp of the date when you want the human loops to begin in ISO 8601 format. For example, `2020-02-24`. |
| `CreationTimeBefore` | timestamp | query `CreationTimeBefore` | no |  | (Optional) The timestamp of the date before which you want the human loops to begin in ISO 8601 format. For example, `2020-02-24`. |
| `FlowDefinitionArn` | string | query `FlowDefinitionArn` | yes | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of a flow definition. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | query `SortOrder` | no |  | Optional. The order for displaying results. Valid values: `Ascending` and `Descending`. |
| `NextToken` | string | query `NextToken` | no | length 0..8192; pattern `.*` | A token to display the next page of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The total number of items to return. If the total number of available items is more than the value specified in `MaxResults`, then a `NextToken` is returned in the output. You can use this token to display the next page of results. |

Response (`ListHumanLoopsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopSummaries` | list<[HumanLoopSummary](shapes-1.md#humanloopsummary)> | body |  | An array of objects that contain information about the human loops. |
| `NextToken` | string | body | length 0..8192; pattern `.*` | A token to display the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartHumanLoop`

- Starts a human loop, provided that at least one activation condition is met.
- HTTP: `POST /human-loops` (success 200)
- CLI: `aws sagemaker-a2i-runtime start-human-loop`
- boto3: `start_human_loop` (client `sagemaker-a2i-runtime`)
- IAM actions: `sagemaker:StartHumanLoop`

Request (`StartHumanLoopRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HumanLoopName` | string | body | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop. |
| `FlowDefinitionArn` | string | body | yes | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow definition associated with this human loop. |
| `HumanLoopInput` | [HumanLoopInput](shapes-1.md#humanloopinput) | body | yes |  | An object that contains information about the human loop. |
| `DataAttributes` | [HumanLoopDataAttributes](shapes-1.md#humanloopdataattributes) | body | no |  | Attributes of the specified data. Use `DataAttributes` to specify if your data is free of personally identifiable information and/or free of adult content. |

Response (`StartHumanLoopResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopArn` | string | body | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:human-loop/` | The Amazon Resource Name (ARN) of the human loop. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopHumanLoop`

- Stops the specified human loop.
- HTTP: `POST /human-loops/stop` (success 200)
- CLI: `aws sagemaker-a2i-runtime stop-human-loop`
- boto3: `stop_human_loop` (client `sagemaker-a2i-runtime`)
- IAM actions: `sagemaker:StopHumanLoop`

Request (`StopHumanLoopRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HumanLoopName` | string | body | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop that you want to stop. |

Response (`StopHumanLoopResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-a2i-runtime/2019-11-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-a2i-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
