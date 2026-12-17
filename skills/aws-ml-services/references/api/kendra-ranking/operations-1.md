---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra-ranking/service/2022-10-19/kendra-ranking-2022-10-19.json
---

# Amazon Kendra Intelligent Ranking operations (kendra-ranking)

## Signature / Usage

Operations of `kendra-ranking` (sdkId `Kendra Ranking`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateRescoreExecutionPlan`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSKendraRerankingFrontendService.CreateRescoreExecutionPlan
```

## Options / Props

### `CreateRescoreExecutionPlan`

- Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. You set the number of capacity units that you require for Amazon Kendra Intelligent Ranking to rescore or re-rank a search service's results.<br>For an example of using the `CreateRescoreExecutionPlan` API, including using the Python and Java SDKs, see [Semantically ranking a search service's results](https://docs.aws.amazon.com/kendra/latest/dg/search-service-rerank.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.CreateRescoreExecutionPlan`
- CLI: `aws kendra-ranking create-rescore-execution-plan`
- boto3: `create_rescore_execution_plan` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:CreateRescoreExecutionPlan`, `kendra-ranking:TagResource`

Request (`CreateRescoreExecutionPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the rescore execution plan. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the rescore execution plan. |
| `CapacityUnits` | [CapacityUnitsConfiguration](shapes-1.md#capacityunitsconfiguration) | no |  | You can set additional capacity units to meet the needs of your rescore execution plan. You are given a single capacity unit by default. If you want to use the default capacity, you don't set additional capacity units. For more information on the default capacity and additional capacity units, see [Adjusting capacity](https://docs.aws.amazon.com/kendra/latest/dg/adjusting-capacity.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize your rescore execution plan. You can also use tags to help control access to the rescore execution plan. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `ClientToken` | string | no | length 1..64; pattern `^$\|[\x00-\x7F]+$` | A token that you provide to identify the request to create a rescore execution plan. Multiple calls to the `CreateRescoreExecutionPlanRequest` API with the same client token will create only one rescore execution plan. |

Response (`CreateRescoreExecutionPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan. |
| `Arn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the rescore execution plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRescoreExecutionPlan`

- Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.DeleteRescoreExecutionPlan`
- CLI: `aws kendra-ranking delete-rescore-execution-plan`
- boto3: `delete_rescore_execution_plan` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:DeleteRescoreExecutionPlan`

Request (`DeleteRescoreExecutionPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRescoreExecutionPlan`

- Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.DescribeRescoreExecutionPlan`
- CLI: `aws kendra-ranking describe-rescore-execution-plan`
- boto3: `describe_rescore_execution_plan` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:DescribeRescoreExecutionPlan`

Request (`DescribeRescoreExecutionPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan that you want to get information on. |

Response (`DescribeRescoreExecutionPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan. |
| `Arn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the rescore execution plan. |
| `Name` | string | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name for the rescore execution plan. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the rescore execution plan. |
| `CapacityUnits` | [CapacityUnitsConfiguration](shapes-1.md#capacityunitsconfiguration) |  | The capacity units set for the rescore execution plan. A capacity of zero indicates that the rescore execution plan is using the default capacity. For more information on the default capacity and additional capacity units, see [Adjusting capacity](https://docs.aws.amazon.com/kendra/latest/dg/adjusting-capacity.html). |
| `CreatedAt` | timestamp |  | The Unix timestamp of when the rescore execution plan was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp of when the rescore execution plan was last updated. |
| `Status` | [RescoreExecutionPlanStatus](shapes-1.md#rescoreexecutionplanstatus) |  | The current status of the rescore execution plan. When the value is `ACTIVE`, the rescore execution plan is ready for use. If the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRescoreExecutionPlans`

- Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.ListRescoreExecutionPlans`
- CLI: `aws kendra-ranking list-rescore-execution-plans`
- boto3: `list_rescore_execution_plans` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:ListRescoreExecutionPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRescoreExecutionPlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..800; pattern `^\P{C}*$` | If the response is truncated, Amazon Kendra Intelligent Ranking returns a pagination token in the response. You can use this pagination token to retrieve the next set of rescore execution plans. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of rescore execution plans to return. |

Response (`ListRescoreExecutionPlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryItems` | list<[RescoreExecutionPlanSummary](shapes-1.md#rescoreexecutionplansummary)> |  | An array of summary information for one or more rescore execution plans. |
| `NextToken` | string | length 1..800; pattern `^\P{C}*$` | If the response is truncated, Amazon Kendra Intelligent Ranking returns a pagination token in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Gets a list of tags associated with a specified resource. A rescore execution plan is an example of a resource that can have tags associated with it.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.ListTagsForResource`
- CLI: `aws kendra-ranking list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the rescore execution plan to get a list of tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tags associated with the rescore execution plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `Rescore`

- Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.Rescore`
- CLI: `aws kendra-ranking rescore`
- boto3: `rescore` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:Rescore`

Request (`RescoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RescoreExecutionPlanId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. |
| `SearchQuery` | string | yes | length 1..1000 | The input query from the search service. |
| `Documents` | list<[Document](shapes-1.md#document)> | yes | length 1.. | The list of documents for Amazon Kendra Intelligent Ranking to rescore or rank on. |

Response (`RescoreResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RescoreId` | string | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]$` | The identifier associated with the scores that Amazon Kendra Intelligent Ranking gives to the results. Amazon Kendra Intelligent Ranking rescores or re-ranks the results for the search service. |
| `ResultItems` | list<[RescoreResultItem](shapes-1.md#rescoreresultitem)> | length 1.. | A list of result items for documents with new relevancy scores. The results are in descending order. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a specified tag to a specified rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. If the tag already exists, the existing value is replaced with the new value.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.TagResource`
- CLI: `aws kendra-ranking tag-resource`
- boto3: `tag_resource` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the rescore execution plan to tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | A list of tag keys to add to a rescore execution plan. If a tag already exists, the existing value is replaced with the new value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` operation.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.UntagResource`
- CLI: `aws kendra-ranking untag-resource`
- boto3: `untag_resource` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the rescore execution plan to remove the tag. |
| `TagKeys` | list<string> | yes | length 0..200 | A list of tag keys to remove from the rescore execution plan. If a tag key does not exist on the resource, it is ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRescoreExecutionPlan`

- Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. You can update the number of capacity units you require for Amazon Kendra Intelligent Ranking to rescore or re-rank a search service's results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraRerankingFrontendService.UpdateRescoreExecutionPlan`
- CLI: `aws kendra-ranking update-rescore-execution-plan`
- boto3: `update_rescore_execution_plan` (client `kendra-ranking`)
- IAM actions: `kendra-ranking:UpdateRescoreExecutionPlan`

Request (`UpdateRescoreExecutionPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan that you want to update. |
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A new name for the rescore execution plan. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the rescore execution plan. |
| `CapacityUnits` | [CapacityUnitsConfiguration](shapes-1.md#capacityunitsconfiguration) | no |  | You can set additional capacity units to meet the needs of your rescore execution plan. You are given a single capacity unit by default. If you want to use the default capacity, you don't set additional capacity units. For more information on the default capacity and additional capacity units, see [Adjusting capacity](https://docs.aws.amazon.com/kendra/latest/dg/adjusting-capacity.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra-ranking/service/2022-10-19/kendra-ranking-2022-10-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra-ranking.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kendra-ranking/2022-10-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kendra-ranking/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
