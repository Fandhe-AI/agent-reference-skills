---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/applicationcostprofiler/service/2020-09-10/applicationcostprofiler-2020-09-10.json
---

# AWS Application Cost Profiler operations (applicationcostprofiler)

## Signature / Usage

Operations of `applicationcostprofiler` (sdkId `ApplicationCostProfiler`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteReportDefinition`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /reportDefinition/{reportId} HTTP/1.1
```

## Options / Props

### `DeleteReportDefinition`

- Deletes the specified report definition in AWS Application Cost Profiler. This stops the report from being generated.
- HTTP: `DELETE /reportDefinition/{reportId}` (success 200)
- CLI: `aws applicationcostprofiler delete-report-definition`
- boto3: `delete_report_definition` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteReportDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | Required. ID of the report to delete. |

Response (`DeleteReportDefinitionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | ID of the report that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReportDefinition`

- Retrieves the definition of a report already configured in AWS Application Cost Profiler.
- HTTP: `GET /reportDefinition/{reportId}` (success 200)
- CLI: `aws applicationcostprofiler get-report-definition`
- boto3: `get_report_definition` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetReportDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | ID of the report to retrieve. |

Response (`GetReportDefinitionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | ID of the report retrieved. |
| `reportDescription` | string | body | length 1..1024; pattern `\S` | Description of the report. |
| `reportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | body |  | Cadence used to generate the report. |
| `format` | [Format](shapes-1.md#format) | body |  | Format of the generated report. |
| `destinationS3Location` | [S3Location](shapes-1.md#s3location) | body |  | Amazon Simple Storage Service (Amazon S3) location where the report is uploaded. |
| `createdAt` | timestamp | body |  | Timestamp (milliseconds) when this report definition was created. |
| `lastUpdated` | timestamp | body |  | Timestamp (milliseconds) when this report definition was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportApplicationUsage`

- Ingests application usage data from Amazon Simple Storage Service (Amazon S3).<br>The data must already exist in the S3 location. As part of the action, AWS Application Cost Profiler copies the object from your S3 bucket to an S3 bucket owned by Amazon for processing asynchronously.
- HTTP: `POST /importApplicationUsage` (success 200)
- CLI: `aws applicationcostprofiler import-application-usage`
- boto3: `import_application_usage` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ImportApplicationUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceS3Location` | [SourceS3Location](shapes-1.md#sources3location) | body | yes |  | Amazon S3 location to import application usage data from. |

Response (`ImportApplicationUsageResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | body | length 1..255; pattern `^[0-9A-Za-z\.\-_]*$` | ID of the import request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReportDefinitions`

- Retrieves a list of all reports and their configurations for your AWS account.<br>The maximum number of reports is one.
- HTTP: `GET /reportDefinition` (success 200)
- CLI: `aws applicationcostprofiler list-report-definitions`
- boto3: `list_report_definitions` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reportDefinitions`, pageSize `maxResults`

Request (`ListReportDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..102400; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The token value from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |

Response (`ListReportDefinitionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportDefinitions` | list<[ReportDefinition](shapes-1.md#reportdefinition)> | body |  | The retrieved reports. |
| `nextToken` | string | body | length 1..102400; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The value of the next token, if it exists. Null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutReportDefinition`

- Creates the report definition for a report in Application Cost Profiler.
- HTTP: `POST /reportDefinition` (success 200)
- CLI: `aws applicationcostprofiler put-report-definition`
- boto3: `put_report_definition` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutReportDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | body | yes | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | Required. ID of the report. You can choose any valid string matching the pattern for the ID. |
| `reportDescription` | string | body | yes | length 1..1024; pattern `\S` | Required. Description of the report. |
| `reportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | body | yes |  | Required. The cadence to generate the report. |
| `format` | [Format](shapes-1.md#format) | body | yes |  | Required. The format to use for the generated report. |
| `destinationS3Location` | [S3Location](shapes-1.md#s3location) | body | yes |  | Required. Amazon Simple Storage Service (Amazon S3) location where Application Cost Profiler uploads the report. |

Response (`PutReportDefinitionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | ID of the report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateReportDefinition`

- Updates existing report in AWS Application Cost Profiler.
- HTTP: `PUT /reportDefinition/{reportId}` (success 200)
- CLI: `aws applicationcostprofiler update-report-definition`
- boto3: `update_report_definition` (client `applicationcostprofiler`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateReportDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | Required. ID of the report to update. |
| `reportDescription` | string | body | yes | length 1..1024; pattern `\S` | Required. Description of the report. |
| `reportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | body | yes |  | Required. The cadence to generate the report. |
| `format` | [Format](shapes-1.md#format) | body | yes |  | Required. The format to use for the generated report. |
| `destinationS3Location` | [S3Location](shapes-1.md#s3location) | body | yes |  | Required. Amazon Simple Storage Service (Amazon S3) location where Application Cost Profiler uploads the report. |

Response (`UpdateReportDefinitionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | ID of the report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/applicationcostprofiler/service/2020-09-10/applicationcostprofiler-2020-09-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/applicationcostprofiler/2020-09-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/applicationcostprofiler/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
