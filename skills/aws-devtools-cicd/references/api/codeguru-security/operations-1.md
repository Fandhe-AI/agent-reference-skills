---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json
---

# Amazon CodeGuru Security operations (codeguru-security)

## Signature / Usage

Operations of `codeguru-security` (sdkId `CodeGuru Security`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetFindings`, built from the `smithy.api#http` trait; no values or body.

```http
POST /batchGetFindings HTTP/1.1
```

## Options / Props

### `BatchGetFindings`

- Returns a list of requested findings from standard scans.
- HTTP: `POST /batchGetFindings` (success 200)
- CLI: `aws codeguru-security batch-get-findings`
- boto3: `batch_get_findings` (client `codeguru-security`)
- IAM actions: `codeguru-security:BatchGetFindings`
- Read-only

Request (`BatchGetFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingIdentifiers` | list<[FindingIdentifier](shapes-1.md#findingidentifier)> | body | yes | length 1..25 | A list of finding identifiers. Each identifier consists of a `scanName` and a `findingId`. You retrieve the `findingId` when you call `GetFindings`. |

Response (`BatchGetFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[Finding](shapes-1.md#finding)> | body |  | A list of all findings which were successfully fetched. |
| `failedFindings` | list<[BatchGetFindingsError](shapes-1.md#batchgetfindingserror)> | body |  | A list of errors for individual findings which were not fetched. Each BatchGetFindingsError contains the `scanName`, `findingId`, `errorCode` and error `message`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScan`

- Use to create a scan using code uploaded to an Amazon S3 bucket.
- HTTP: `POST /scans` (success 200)
- CLI: `aws codeguru-security create-scan`
- boto3: `create_scan` (client `codeguru-security`)
- IAM actions: `codeguru-security:CreateScan`, `codeguru-security:TagResource`

Request (`CreateScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\S]+$` | The idempotency token for the request. Amazon CodeGuru Security uses this value to prevent the accidental creation of duplicate scans if there are failures and retries. |
| `resourceId` | [ResourceId](shapes-1.md#resourceid) | body | yes |  | The identifier for the resource object to be scanned. |
| `scanName` | string | body | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The unique name that CodeGuru Security uses to track revisions across multiple scans of the same resource. Only allowed for a `STANDARD` scan type. |
| `scanType` | [ScanType](shapes-1.md#scantype) | body | no |  | The type of scan, either `Standard` or `Express`. Defaults to `Standard` type if missing.<br>`Express` scans run on limited resources and use a limited set of detectors to analyze your code in near-real time. `Standard` scans have standard resource limits and use the full set of detectors to analyze your code. |
| `analysisType` | [AnalysisType](shapes-1.md#analysistype) | body | no |  | The type of analysis you want CodeGuru Security to perform in the scan, either `Security` or `All`. The `Security` type only generates findings related to security. The `All` type generates both security findings and quality findings. Defaults to `Security` type if missing. |
| `tags` | map<string, string> | body | no | length 0..200 | An array of key-value pairs used to tag a scan. A tag is a custom attribute label with two parts:<br>- A tag key. For example, `CostCenter`, `Environment`, or `Secret`. Tag keys are case sensitive.<br>- An optional tag value field. For example, `111122223333`, `Production`, or a team name. Omitting the tag value is the same as using an empty string. Tag values are case sensitive. |

Response (`CreateScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanName` | string | body | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan. |
| `runId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | UUID that identifies the individual scan run. |
| `resourceId` | [ResourceId](shapes-1.md#resourceid) | body |  | The identifier for the resource object that contains resources that were scanned. |
| `scanState` | [ScanState](shapes-1.md#scanstate) | body |  | The current state of the scan. Returns either `InProgress`, `Successful`, or `Failed`. |
| `scanNameArn` | string | body | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN for the scan name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateUploadUrl`

- Generates a pre-signed URL, request headers used to upload a code resource, and code artifact identifier for the uploaded resource.<br>You can upload your code resource to the URL with the request headers using any HTTP client.
- HTTP: `POST /uploadUrl` (success 200)
- CLI: `aws codeguru-security create-upload-url`
- boto3: `create_upload_url` (client `codeguru-security`)
- IAM actions: `codeguru-security:CreateUploadUrl`

Request (`CreateUploadUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanName` | string | body | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan that will use the uploaded resource. CodeGuru Security uses the unique scan name to track revisions across multiple scans of the same resource. Use this `scanName` when you call `CreateScan` on the code resource you upload to this URL. |

Response (`CreateUploadUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `s3Url` | string | body | length 1..; sensitive | A pre-signed S3 URL. You can upload the code file you want to scan with the required `requestHeaders` using any HTTP client. |
| `requestHeaders` | map<string, string> | body | sensitive | A set of key-value pairs that contain the required headers when uploading your resource. |
| `codeArtifactId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the uploaded code resource. Pass this to `CreateScan` to use the uploaded resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountConfiguration`

- Use to get the encryption configuration for an account.
- HTTP: `GET /accountConfiguration/get` (success 200)
- CLI: `aws codeguru-security get-account-configuration`
- boto3: `get_account_configuration` (client `codeguru-security`)
- IAM actions: `codeguru-security:GetAccountConfiguration`
- Read-only

Request (`GetAccountConfigurationRequest`):

(no members)

Response (`GetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `encryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | body |  | An `EncryptionConfig` object that contains the KMS key ARN that is used for encryption. By default, CodeGuru Security uses an AWS-managed key for encryption. To specify your own key, call `UpdateAccountConfiguration`. If you do not specify a customer-managed key, returns empty. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFindings`

- Returns a list of all findings generated by a particular scan.
- HTTP: `GET /findings/{scanName}` (success 200)
- CLI: `aws codeguru-security get-findings`
- boto3: `get_findings` (client `codeguru-security`)
- IAM actions: `codeguru-security:GetFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`GetFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanName` | string | uri | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan you want to retrieve findings from. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[\S]+$` | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. Use this parameter when paginating results. If additional results exist beyond the number you specify, the `nextToken` element is returned in the response. Use `nextToken` in a subsequent request to retrieve additional results. If not specified, returns 1000 results. |
| `status` | [Status](shapes-1.md#status) | query `status` | no |  | The status of the findings you want to get. Pass either `Open`, `Closed`, or `All`. |

Response (`GetFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[Finding](shapes-1.md#finding)> | body |  | A list of findings generated by the specified scan. |
| `nextToken` | string | body | length 1..2048; pattern `^[\S]+$` | A pagination token. You can use this in future calls to `GetFindings` to continue listing results after the current page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMetricsSummary`

- Returns a summary of metrics for an account from a specified date, including number of open findings, the categories with most findings, the scans with most open findings, and scans with most open critical findings.
- HTTP: `GET /metrics/summary` (success 200)
- CLI: `aws codeguru-security get-metrics-summary`
- boto3: `get_metrics_summary` (client `codeguru-security`)
- IAM actions: `codeguru-security:GetMetricsSummary`
- Read-only

Request (`GetMetricsSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `date` | timestamp | query `date` | yes |  | The date you want to retrieve summary metrics from, rounded to the nearest day. The date must be within the past two years. |

Response (`GetMetricsSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `metricsSummary` | [MetricsSummary](shapes-1.md#metricssummary) | body |  | The summary metrics from the specified date. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetScan`

- Returns details about a scan, including whether or not a scan has completed.
- HTTP: `GET /scans/{scanName}` (success 200)
- CLI: `aws codeguru-security get-scan`
- boto3: `get_scan` (client `codeguru-security`)
- IAM actions: `codeguru-security:GetScan`
- Read-only

Request (`GetScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanName` | string | uri | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan you want to view details about. |
| `runId` | string | query `runId` | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | UUID that identifies the individual scan run you want to view details about. You retrieve this when you call the `CreateScan` operation. Defaults to the latest scan run if missing. |

Response (`GetScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanName` | string | body | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan. |
| `runId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | UUID that identifies the individual scan run. |
| `scanState` | [ScanState](shapes-1.md#scanstate) | body |  | The current state of the scan. Returns either `InProgress`, `Successful`, or `Failed`. |
| `createdAt` | timestamp | body |  | The time the scan was created. |
| `analysisType` | [AnalysisType](shapes-1.md#analysistype) | body |  | The type of analysis CodeGuru Security performed in the scan, either `Security` or `All`. The `Security` type only generates findings related to security. The `All` type generates both security findings and quality findings. |
| `updatedAt` | timestamp | body |  | The time when the scan was last updated. Only available for `STANDARD` scan types. |
| `numberOfRevisions` | long | body |  | The number of times a scan has been re-run on a revised resource. |
| `scanNameArn` | string | body | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN for the scan name. |
| `errorMessage` | string | body | length 1.. | Details about the error that causes a scan to fail to be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFindingsMetrics`

- Returns metrics about all findings in an account within a specified time range.
- HTTP: `GET /metrics/findings` (success 200)
- CLI: `aws codeguru-security list-findings-metrics`
- boto3: `list_findings_metrics` (client `codeguru-security`)
- IAM actions: `codeguru-security:ListFindingsMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findingsMetrics`
- Read-only

Request (`ListFindingsMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[\S]+$` | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. Use this parameter when paginating results. If additional results exist beyond the number you specify, the `nextToken` element is returned in the response. Use `nextToken` in a subsequent request to retrieve additional results. If not specified, returns 1000 results. |
| `startDate` | timestamp | query `startDate` | yes |  | The start date of the interval which you want to retrieve metrics from. Rounds to the nearest day. |
| `endDate` | timestamp | query `endDate` | yes |  | The end date of the interval which you want to retrieve metrics from. Round to the nearest day. |

Response (`ListFindingsMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsMetrics` | list<[AccountFindingsMetric](shapes-1.md#accountfindingsmetric)> | body |  | A list of `AccountFindingsMetric` objects retrieved from the specified time interval. |
| `nextToken` | string | body | length 1..2048; pattern `^[\S]+$` | A pagination token. You can use this in future calls to `ListFindingMetrics` to continue listing results after the current page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScans`

- Returns a list of all scans in an account. Does not return `EXPRESS` scans.
- HTTP: `GET /scans` (success 200)
- CLI: `aws codeguru-security list-scans`
- boto3: `list_scans` (client `codeguru-security`)
- IAM actions: `codeguru-security:ListScans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `summaries`
- Read-only

Request (`ListScansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[\S]+$` | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. Use this parameter when paginating results. If additional results exist beyond the number you specify, the `nextToken` element is returned in the response. Use `nextToken` in a subsequent request to retrieve additional results. If not specified, returns 100 results. |

Response (`ListScansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `summaries` | list<[ScanSummary](shapes-1.md#scansummary)> | body |  | A list of `ScanSummary` objects with information about all scans in an account. |
| `nextToken` | string | body | length 1..2048; pattern `^[\S]+$` | A pagination token. You can use this in future calls to `ListScans` to continue listing results after the current page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of all tags associated with a scan.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws codeguru-security list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codeguru-security`)
- IAM actions: `codeguru-security:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN of the `ScanName` object. You can retrieve this ARN by calling `CreateScan`, `ListScans`, or `GetScan`. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | An array of key-value pairs used to tag an existing scan. A tag is a custom attribute label with two parts:<br>- A tag key. For example, `CostCenter`, `Environment`, or `Secret`. Tag keys are case sensitive.<br>- An optional tag value field. For example, `111122223333`, `Production`, or a team name. Omitting the tag value is the same as using an empty string. Tag values are case sensitive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Use to add one or more tags to an existing scan.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws codeguru-security tag-resource`
- boto3: `tag_resource` (client `codeguru-security`)
- IAM actions: `codeguru-security:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN of the `ScanName` object. You can retrieve this ARN by calling `CreateScan`, `ListScans`, or `GetScan`. |
| `tags` | map<string, string> | body | yes | length 0..200 | An array of key-value pairs used to tag an existing scan. A tag is a custom attribute label with two parts:<br>- A tag key. For example, `CostCenter`, `Environment`, or `Secret`. Tag keys are case sensitive.<br>- An optional tag value field. For example, `111122223333`, `Production`, or a team name. Omitting the tag value is the same as using an empty string. Tag values are case sensitive. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Use to remove one or more tags from an existing scan.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws codeguru-security untag-resource`
- boto3: `untag_resource` (client `codeguru-security`)
- IAM actions: `codeguru-security:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN of the `ScanName` object. You can retrieve this ARN by calling `CreateScan`, `ListScans`, or `GetScan`. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | A list of keys for each tag you want to remove from a scan. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountConfiguration`

- Use to update the encryption configuration for an account.
- HTTP: `PUT /updateAccountConfiguration` (success 200)
- CLI: `aws codeguru-security update-account-configuration`
- boto3: `update_account_configuration` (client `codeguru-security`)
- IAM actions: `codeguru-security:UpdateAccountConfiguration`

Request (`UpdateAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `encryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | body | yes |  | The customer-managed KMS key ARN you want to use for encryption. If not specified, CodeGuru Security will use an AWS-managed key for encryption. If you previously specified a customer-managed KMS key and want CodeGuru Security to use an AWS-managed key for encryption instead, pass nothing. |

Response (`UpdateAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `encryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | body |  | An `EncryptionConfig` object that contains the KMS key ARN that is used for encryption. If you did not specify a customer-managed KMS key in the request, returns empty. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru-security.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codeguru-security/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codeguru-security/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
