---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json
---

# AWS DataSync operations (datasync) (part 2/2)

## Signature / Usage

Operations of `datasync` (sdkId `DataSync`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateTaskExecution`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: FmrsService.UpdateTaskExecution
```

## Options / Props

### `UpdateTaskExecution`

- Updates the configuration of a running DataSync task execution.<br>Note:<br>Currently, the only `Option` that you can modify with `UpdateTaskExecution` is `[BytesPerSecond](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-BytesPerSecond)`, which throttles bandwidth for a running or queued task execution.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateTaskExecution`
- CLI: `aws datasync update-task-execution`
- boto3: `update_task_execution` (client `datasync`)
- IAM actions: `datasync:UpdateTaskExecution`

Request (`UpdateTaskExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskExecutionArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the task execution that you're updating. |
| `Options` | [Options](shapes-1.md#options) | yes |  |  |

Response (`UpdateTaskExecutionResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/datasync/2018-11-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datasync/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
