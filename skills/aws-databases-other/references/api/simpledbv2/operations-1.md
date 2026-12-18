---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/simpledbv2/service/2025-09-26/simpledbv2-2025-09-26.json
---

# Amazon SimpleDB v2 operations (simpledbv2)

## Signature / Usage

Operations of `simpledbv2` (sdkId `SimpleDBv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetExport`

- Returns information for an existing domain export.
- HTTP: `POST /v2/GetExport`
- CLI: `aws simpledbv2 get-export`
- boto3: `get_export` (client `simpledbv2`)
- IAM actions: `sdb:GetExport`
- Read-only

Request (`GetExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `exportArn` | string | body | yes | length 20..2048 | Unique ARN identifier of the export. |

Response (`GetExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportArn` | string | body | length 20..2048 | Unique ARN identifier of the export. |
| `clientToken` | string | body | length 1.. | The client token provided for this export. |
| `exportStatus` | [ExportStatus](shapes-1.md#exportstatus) | body |  | The current state of the export. Current possible values include : PENDING - export request received, IN_PROGRESS - export is being processed, SUCCEEDED - export completed successfully, and FAILED - export encountered an error. |
| `domainName` | string | body | length 1.. | The name of the domain that was exported. |
| `requestedAt` | timestamp | body |  | Timestamp when the export request was received by the service. |
| `s3Bucket` | string | body | length 3..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the S3 bucket for this export. |
| `s3KeyPrefix` | string | body | length 1..850 | The S3 key prefix provided in the corresponding StartDomainExport request. |
| `s3SseAlgorithm` | [S3SseAlgorithm](shapes-1.md#s3ssealgorithm) | body |  | The S3 SSE encryption algorithm for this export. |
| `s3SseKmsKeyId` | string | body | length 1..2048 | The KMS key ID for this export. |
| `s3BucketOwner` | string | body | pattern `^[0-9]{12}$` | The S3 bucket owner account ID for this export. |
| `failureCode` | string | body | length 1..; pattern `^[a-zA-Z0-9]+$` | Failure code for the result of the failed export. |
| `failureMessage` | string | body | length 1.. | Export failure reason description. |
| `exportManifest` | string | body | length 1.. | The name of the manifest summary file for the export. |
| `itemsCount` | long | body | range 0.. | Total number of exported items. |
| `exportDataCutoffTime` | timestamp | body |  | The timestamp indicating the cutoff point for data inclusion in the export. All data inserted or modified before this time will be present in the exported data. Data insertions or modifications after this timestamp may or may not be present in the export. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchExportException`](shapes-1.md#nosuchexportexception)

### `ListExports`

- Lists all exports that were created. The results are paginated and can be filtered by domain name.
- HTTP: `POST /v2/ListExports`
- CLI: `aws simpledbv2 list-exports`
- boto3: `list_exports` (client `simpledbv2`)
- IAM actions: `sdb:ListExports`
- Paginated: inputToken `nextToken`, items `exportSummaries`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListExportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | body | no | length 1.. | The name of the domain to filter exports. If not provided, exports for all the domains will be listed. |
| `maxResults` | integer | body | no | range 1.. | The maximum number of exports to return in a single response. |
| `nextToken` | string | body | no | length 1..2048 | A pagination token used to retrieve the next page of results. This token is obtained from the nextToken field in the previous ListExportsResponse. Leave empty for the first request. |

Response (`ListExportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exportSummaries` | list<[ExportSummary](shapes-1.md#exportsummary)> | body | length 0.. | List of export summaries containing export ARN, status, request timestamp, and associated domain name. |
| `nextToken` | string | body | length 1..2048 | A pagination token indicating that more results are available. To retrieve the next page of results, provide this token in a subsequent ListExports request. If null or empty, there are no more results to retrieve. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchDomainException`](shapes-1.md#nosuchdomainexception)

Example from the model (`smithy.api#examples` of `ListExports`, lines 444-457 of the model file, verbatim): List all exports

```json
          {
            "title": "List all exports",
            "input": {},
            "output": {
              "exportSummaries": [
                {
                  "exportArn": "arn:aws:sdb:us-east-1:123456789012:export/abc123",
                  "domainName": "my-domain",
                  "exportStatus": "SUCCEEDED",
                  "requestedAt": 1234567890
                }
              ]
            }
          }
```

### `StartDomainExport`

- Initiates the export of a SimpleDB domain to an S3 bucket.
- HTTP: `POST /v2/StartDomainExport`
- CLI: `aws simpledbv2 start-domain-export`
- boto3: `start_domain_export` (client `simpledbv2`)
- IAM actions: `sdb:StartDomainExport`
- Idempotent

Request (`StartDomainExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1.. | Providing a ClientToken makes the call to StartDomainExport API idempotent, meaning that multiple identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request that uses it is completed. After 8 hours, any request with the same client token is treated as a new request. Do not resubmit the same request with the same client token for more than 8 hours, or the result might not be idempotent. If you submit a request with the same client token but a change in other parameters within the 8-hour idempotency window, a ConflictException will be returned. |
| `domainName` | string | body | yes | length 1.. | The name of the domain to export. |
| `s3Bucket` | string | body | yes | length 3..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the S3 bucket where the domain data will be exported. |
| `s3KeyPrefix` | string | body | no | length 1..850 | The prefix string to be used to generate the S3 object keys for export artifacts. |
| `s3SseAlgorithm` | [S3SseAlgorithm](shapes-1.md#s3ssealgorithm) | body | no |  | The server-side encryption algorithm to use for the exported data in S3. Valid values are: AES256 (SSE-S3) and KMS (SSE-KMS). If not specified, bucket's default encryption will apply. |
| `s3SseKmsKeyId` | string | body | no | length 1..2048 | The KMS key ID to use for server-side encryption with AWS KMS-managed keys (SSE-KMS). This parameter is only expected with KMS as the S3 SSE algorithm. |
| `s3BucketOwner` | string | body | no | pattern `^[0-9]{12}$` | The ID of the AWS account that owns the bucket the export will be stored in. |

Response (`StartDomainExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1.. | The client token that was provided in the request. |
| `exportArn` | string | body | length 20..2048 | Unique ARN identifier of the export. |
| `requestedAt` | timestamp | body |  | Timestamp when the export request was received by the service. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchDomainException`](shapes-1.md#nosuchdomainexception), [`NumberExportsLimitExceeded`](shapes-1.md#numberexportslimitexceeded)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/simpledbv2/service/2025-09-26/simpledbv2-2025-09-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_simpledb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/simpledbv2/2025-09-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/simpledbv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
