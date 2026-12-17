---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json
---

# AWS Billing and Cost Management Data Exports operations (bcm-data-exports)

## Signature / Usage

Operations of `bcm-data-exports` (sdkId `BCM Data Exports`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateExport`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSBillingAndCostManagementDataExports.CreateExport
```

## Options / Props

### `CreateExport`

- Creates a data export and specifies the data query, the delivery preference, and any optional resource tags.<br>A `DataQuery` consists of both a `QueryStatement` and `TableConfigurations`.<br>The `QueryStatement` is an SQL statement. Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is supported, see [Data query](https://docs.aws.amazon.com/cur/latest/userguide/de-data-query.html). To view the available tables and columns, see the [Data Exports table dictionary](https://docs.aws.amazon.com/cur/latest/userguide/de-table-dictionary.html).<br>The `TableConfigurations` is a collection of specified `TableProperties` for the table being queried in the `QueryStatement`. TableProperties are additional configurations you can provide to change the data and schema of a table. Each table can have different TableProperties. However, tables are not required to have any TableProperties. Each table property has a default value that it assumes if not specified. For more information on table configurations, see [Data query](https://docs.aws.amazon.com/cur/latest/userguide/de-data-query.html). To view the table properties available for each table, see the [Data Exports table dictionary](https://docs.aws.amazon.com/cur/latest/userguide/de-table-dictionary.html) or use the `ListTables` API to get a response of all tables and their available properties.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.CreateExport`
- CLI: `aws bcm-data-exports create-export`
- boto3: `create_export` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:CreateExport`, `bcm-data-exports:TagResource`, `cost-optimization-hub:GetRecommendation`, `cost-optimization-hub:ListRecommendations`, `cur:PutReportDefinition`, `sustainability:GetCarbonFootprintSummary`

Request (`CreateExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Export` | [Export](shapes-1.md#export) | yes |  | The details of the export, including data query, name, description, and destination configuration. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified export. Each tag consists of a key and a value, and each key must be unique for the resource. |

Response (`CreateExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteExport`

- Deletes an existing data export.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.DeleteExport`
- CLI: `aws bcm-data-exports delete-export`
- boto3: `delete_export` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:DeleteExport`
- Idempotent

Request (`DeleteExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |

Response (`DeleteExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExecution`

- Exports data based on the source data update.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.GetExecution`
- CLI: `aws bcm-data-exports get-execution`
- boto3: `get_execution` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:GetExecution`
- Read-only

Request (`GetExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of the Export object that generated this specific execution. |
| `ExecutionId` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The ID for this specific execution. |

Response (`GetExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExecutionId` | string | length 0..1024; pattern `^[\S\s]*$` | The ID for this specific execution. |
| `Export` | [Export](shapes-1.md#export) |  | The export data for this specific execution. This export data is a snapshot from when the execution was generated. The data could be different from the current export data if the export was updated since the execution was generated. |
| `ExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) |  | The status of this specific execution. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExport`

- Views the definition of an existing data export.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.GetExport`
- CLI: `aws bcm-data-exports get-export`
- boto3: `get_export` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:GetExport`
- Read-only

Request (`GetExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |

Response (`GetExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Export` | [Export](shapes-1.md#export) |  | The data for this specific export. |
| `ExportStatus` | [ExportStatus](shapes-1.md#exportstatus) |  | The status of this specific export. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTable`

- Returns the metadata for the specified table and table properties. This includes the list of columns in the table schema, their data types, and column descriptions.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.GetTable`
- CLI: `aws bcm-data-exports get-table`
- boto3: `get_table` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:GetTable`
- Read-only

Request (`GetTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The name of the table. |
| `TableProperties` | map<string, string> | no |  | TableProperties are additional configurations you can provide to change the data and schema of a table. Each table can have different TableProperties. Tables are not required to have any TableProperties. Each table property has a default value that it assumes if not specified. |

Response (`GetTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 0..1024; pattern `^[\S\s]*$` | The name of the table. |
| `Description` | string | length 0..1024; pattern `^[\S\s]*$` | The table description. |
| `TableProperties` | map<string, string> |  | TableProperties are additional configurations you can provide to change the data and schema of a table. Each table can have different TableProperties. Tables are not required to have any TableProperties. Each table property has a default value that it assumes if not specified. |
| `Schema` | list<[Column](shapes-1.md#column)> |  | The schema of the table. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExecutions`

- Lists the historical executions for the export.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.ListExecutions`
- CLI: `aws bcm-data-exports list-executions`
- boto3: `list_executions` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:ListExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Executions`
- Read-only

Request (`ListExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |
| `MaxResults` | integer | no | range 1..300 | The maximum number of objects that are returned for the request. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Response (`ListExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Executions` | list<[ExecutionReference](shapes-1.md#executionreference)> |  | The list of executions. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExports`

- Lists all data export definitions.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.ListExports`
- CLI: `aws bcm-data-exports list-exports`
- boto3: `list_exports` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:ListExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Exports`
- Read-only

Request (`ListExportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..300 | The maximum number of objects that are returned for the request. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Response (`ListExportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Exports` | list<[ExportReference](shapes-1.md#exportreference)> |  | The details of the exports, including name and export status. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTables`

- Lists all available tables in data exports.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.ListTables`
- CLI: `aws bcm-data-exports list-tables`
- boto3: `list_tables` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:ListTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Tables`
- Read-only

Request (`ListTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..300 | The maximum number of objects that are returned for the request. |

Response (`ListTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tables` | list<[Table](shapes-1.md#table)> |  | The list of tables. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List tags associated with an existing data export.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.ListTagsForResource`
- CLI: `aws bcm-data-exports list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for the resource. |
| `MaxResults` | integer | no | range 1..300 | The maximum number of objects that are returned for the request. |
| `NextToken` | string | no | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | An optional list of tags to associate with the specified export. Each tag consists of a key and a value, and each key must be unique for the resource. |
| `NextToken` | string | length 0..8192; pattern `^[\S\s]*$` | The token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags for an existing data export definition.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.TagResource`
- CLI: `aws bcm-data-exports tag-resource`
- boto3: `tag_resource` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for the resource. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | The tags to associate with the resource. Each tag consists of a key and a value, and each key must be unique for the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Deletes tags associated with an existing data export definition.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.UntagResource`
- CLI: `aws bcm-data-exports untag-resource`
- boto3: `untag_resource` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for the resource. |
| `ResourceTagKeys` | list<string> | yes | length 0..200 | The tag keys that are associated with the resource ARN. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateExport`

- Updates an existing data export by overwriting all export parameters. All export parameters must be provided in the UpdateExport request.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementDataExports.UpdateExport`
- CLI: `aws bcm-data-exports update-export`
- boto3: `update_export` (client `bcm-data-exports`)
- IAM actions: `bcm-data-exports:UpdateExport`

Request (`UpdateExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |
| `Export` | [Export](shapes-1.md#export) | yes |  | The name and query details for the export. |

Response (`UpdateExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-exports.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bcm-data-exports/2023-11-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bcm-data-exports/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
