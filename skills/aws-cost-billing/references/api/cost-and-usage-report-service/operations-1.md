---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-and-usage-report-service/service/2017-01-06/cost-and-usage-report-service-2017-01-06.json
---

# AWS Cost and Usage Report Service operations (cost-and-usage-report-service)

## Signature / Usage

Operations of `cost-and-usage-report-service` (sdkId `Cost and Usage Report Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteReportDefinition`

- Deletes the specified report. Any tags associated with the report are also deleted.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.DeleteReportDefinition`
- CLI: `aws cur delete-report-definition`
- boto3: `delete_report_definition` (client `cur`)
- IAM actions: `cur:DeleteReportDefinition`

Request (`DeleteReportDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` | The name of the report that you want to delete. The name must be unique, is case sensitive, and can't include spaces. |

Response (`DeleteReportDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponseMessage` | string |  |  |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteReportDefinition`, lines 1126-1132 of the model file, verbatim): To delete the AWS Cost and Usage report named ExampleReport.

```json
          {
            "title": "To delete the AWS Cost and Usage report named ExampleReport.",
            "documentation": "The following example deletes the AWS Cost and Usage report named ExampleReport.",
            "input": {
              "ReportName": "ExampleReport"
            }
          }
```

### `DescribeReportDefinitions`

- Lists the Amazon Web Services Cost and Usage Report available to this account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.DescribeReportDefinitions`
- CLI: `aws cur describe-report-definitions`
- boto3: `describe_report_definitions` (client `cur`)
- IAM actions: `cur:DescribeReportDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeReportDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 5..5 |  |
| `NextToken` | string | no | length 0..256; pattern `^[A-Za-z0-9_\.\-=]*$` |  |

Response (`DescribeReportDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportDefinitions` | list<[ReportDefinition](shapes-1.md#reportdefinition)> |  | An Amazon Web Services Cost and Usage Report list owned by the account. |
| `NextToken` | string | length 0..256; pattern `^[A-Za-z0-9_\.\-=]*$` |  |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception)

Example from the model (`smithy.api#examples` of `DescribeReportDefinitions`, lines 1186-1226 of the model file, verbatim): To list the AWS Cost and Usage reports for the account.

```json
          {
            "title": "To list the AWS Cost and Usage reports for the account.",
            "documentation": "The following example lists the AWS Cost and Usage reports for the account.",
            "input": {
              "MaxResults": 5
            },
            "output": {
              "ReportDefinitions": [
                {
                  "AdditionalArtifacts": [
                    "QUICKSIGHT"
                  ],
                  "AdditionalSchemaElements": [
                    "RESOURCES"
                  ],
                  "Compression": "GZIP",
                  "Format": "textORcsv",
                  "ReportName": "ExampleReport",
                  "S3Bucket": "example-s3-bucket",
                  "S3Prefix": "exampleprefix",
                  "S3Region": "us-east-1",
                  "TimeUnit": "HOURLY"
                },
                {
                  "AdditionalArtifacts": [
                    "QUICKSIGHT"
                  ],
                  "AdditionalSchemaElements": [
                    "RESOURCES"
                  ],
                  "Compression": "GZIP",
                  "Format": "textORcsv",
                  "ReportName": "ExampleReport2",
                  "S3Bucket": "example-s3-bucket",
                  "S3Prefix": "exampleprefix",
                  "S3Region": "us-east-1",
                  "TimeUnit": "HOURLY"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists the tags associated with the specified report definition.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.ListTagsForResource`
- CLI: `aws cur list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cur`)
- IAM actions: `cur:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` | The report name of the report definition that tags are to be returned for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags assigned to the report definition resource. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ModifyReportDefinition`

- Allows you to programmatically update your report preferences.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.ModifyReportDefinition`
- CLI: `aws cur modify-report-definition`
- boto3: `modify_report_definition` (client `cur`)
- IAM actions: `cur:ModifyReportDefinition`

Request (`ModifyReportDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` |  |
| `ReportDefinition` | [ReportDefinition](shapes-1.md#reportdefinition) | yes |  |  |

Response (`ModifyReportDefinitionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutReportDefinition`

- Creates a new report using the description that you provide.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.PutReportDefinition`
- CLI: `aws cur put-report-definition`
- boto3: `put_report_definition` (client `cur`)
- IAM actions: `cur:PutReportDefinition`, `cur:TagResource`

Request (`PutReportDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportDefinition` | [ReportDefinition](shapes-1.md#reportdefinition) | yes |  | Represents the output of the PutReportDefinition operation. The content consists of the detailed metadata and data file information. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to be assigned to the report definition resource. |

Response (`PutReportDefinitionResponse`):

(no members)

Errors: [`DuplicateReportNameException`](shapes-1.md#duplicatereportnameexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ReportLimitReachedException`](shapes-1.md#reportlimitreachedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutReportDefinition`, lines 1492-1513 of the model file, verbatim): To create a report named ExampleReport.

```json
          {
            "title": "To create a report named ExampleReport.",
            "documentation": "The following example creates a AWS Cost and Usage report named ExampleReport.",
            "input": {
              "ReportDefinition": {
                "ReportName": "ExampleReport",
                "TimeUnit": "DAILY",
                "Format": "textORcsv",
                "Compression": "ZIP",
                "AdditionalSchemaElements": [
                  "RESOURCES"
                ],
                "S3Bucket": "example-s3-bucket",
                "S3Prefix": "exampleprefix",
                "S3Region": "us-east-1",
                "AdditionalArtifacts": [
                  "REDSHIFT",
                  "QUICKSIGHT"
                ]
              }
            }
          }
```

### `TagResource`

- Associates a set of tags with a report definition.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.TagResource`
- CLI: `aws cur tag-resource`
- boto3: `tag_resource` (client `cur`)
- IAM actions: `cur:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` | The report name of the report definition that tags are to be associated with. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to be assigned to the report definition resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Disassociates a set of tags from a report definition.
- HTTP: `POST /` with `X-Amz-Target: AWSOrigamiServiceGatewayService.UntagResource`
- CLI: `aws cur untag-resource`
- boto3: `untag_resource` (client `cur`)
- IAM actions: `cur:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` | The report name of the report definition that tags are to be disassociated from. |
| `TagKeys` | list<string> | yes | length 0..200 | The tags to be disassociated from the report definition resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-and-usage-report-service/service/2017-01-06/cost-and-usage-report-service-2017-01-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cur.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cur/2017-01-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cur/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
