---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation-runtime/service/2024-06-13/bedrock-data-automation-runtime-2024-06-13.json
---

# Runtime for Amazon Bedrock Data Automation operations (bedrock-data-automation-runtime)

## Signature / Usage

Operations of `bedrock-data-automation-runtime` (sdkId `Bedrock Data Automation Runtime`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetDataAutomationStatus`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonBedrockKeystoneRuntimeService.GetDataAutomationStatus
```

## Options / Props

### `GetDataAutomationStatus`

- API used to get data automation status.
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.GetDataAutomationStatus`
- CLI: `aws bedrock-data-automation-runtime get-data-automation-status`
- boto3: `get_data_automation_status` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:GetDataAutomationStatus`
- Read-only

Request (`GetDataAutomationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-invocation/[a-zA-Z0-9-_]+$` | Invocation arn. |

Response (`GetDataAutomationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [AutomationJobStatus](shapes-1.md#automationjobstatus) |  | Job Status. |
| `errorType` | string |  | Error Type. |
| `errorMessage` | string |  | Error Message. |
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) |  | Output configuration. |
| `jobSubmissionTime` | timestamp |  | Job Submission time. |
| `jobCompletionTime` | timestamp |  | Job completion time. |
| `jobDurationInSeconds` | integer |  | Job duration in seconds. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeDataAutomation`

- Sync API: Invoke data automation.
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.InvokeDataAutomation`
- CLI: `aws bedrock-data-automation-runtime invoke-data-automation`
- boto3: `invoke_data_automation` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:InvokeDataAutomation`

Request (`InvokeDataAutomationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputConfiguration` | [SyncInputConfiguration](shapes-1.md#syncinputconfiguration) | yes |  | Input configuration. |
| `dataAutomationConfiguration` | [DataAutomationConfiguration](shapes-1.md#dataautomationconfiguration) | no |  | Data automation configuration. |
| `blueprints` | list<[Blueprint](shapes-1.md#blueprint)> | no | length 1..40 | Blueprint list. |
| `dataAutomationProfileArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-profile/[a-zA-Z0-9-_.]+$` | Data automation profile ARN |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Encryption configuration. |
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) | no |  | Output configuration. |

Response (`InvokeDataAutomationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) |  | Output configuration |
| `semanticModality` | [SemanticModality](shapes-1.md#semanticmodality) |  | Detected semantic modality |
| `outputSegments` | list<[OutputSegment](shapes-1.md#outputsegment)> | model default `[]` | List of outputs for each logical sub-doc |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeDataAutomationAsync`

- Async API: Invoke data automation.
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.InvokeDataAutomationAsync`
- CLI: `aws bedrock-data-automation-runtime invoke-data-automation-async`
- boto3: `invoke_data_automation_async` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:InvokeDataAutomationAsync`, `bedrock:TagResource`
- Idempotent

Request (`InvokeDataAutomationAsyncRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){1,256}$` | Idempotency token. |
| `inputConfiguration` | [InputConfiguration](shapes-1.md#inputconfiguration) | yes |  | Input configuration. |
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) | yes |  | Output configuration. |
| `dataAutomationConfiguration` | [DataAutomationConfiguration](shapes-1.md#dataautomationconfiguration) | no |  | Data automation configuration. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Encryption configuration. |
| `notificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | no |  | Notification configuration. |
| `blueprints` | list<[Blueprint](shapes-1.md#blueprint)> | no | length 1..40 | Blueprint list. |
| `dataAutomationProfileArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-profile/[a-zA-Z0-9-_.]+$` | Data automation profile ARN |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | List of tags. |

Response (`InvokeDataAutomationAsyncResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `invocationArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-invocation/[a-zA-Z0-9-_]+$` | ARN of the automation job |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List tags for an Amazon Bedrock Data Automation resource
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.ListTagsForResource`
- CLI: `aws bedrock-data-automation-runtime list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-invocation/[a-zA-Z0-9-_]+$` |  |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tag an Amazon Bedrock Data Automation resource
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.TagResource`
- CLI: `aws bedrock-data-automation-runtime tag-resource`
- boto3: `tag_resource` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-invocation/[a-zA-Z0-9-_]+$` |  |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Untag an Amazon Bedrock Data Automation resource
- HTTP: `POST /` with `X-Amz-Target: AmazonBedrockKeystoneRuntimeService.UntagResource`
- CLI: `aws bedrock-data-automation-runtime untag-resource`
- boto3: `untag_resource` (client `bedrock-data-automation-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-invocation/[a-zA-Z0-9-_]+$` |  |
| `tagKeys` | list<string> | yes | length 0..200 |  |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation-runtime/service/2024-06-13/bedrock-data-automation-runtime-2024-06-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bedrock-data-automation-runtime/2024-06-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-data-automation-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
