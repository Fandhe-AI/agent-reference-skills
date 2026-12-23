---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json
---

# AWS Clean Rooms Service data types (cleanrooms) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cleanrooms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json#L1318-L1328 (shape `AggregationThresholdType`, lines 1318-1328 of the model file, verbatim):

```json
    "com.amazonaws.cleanrooms#AggregationThresholdType": {
      "type": "enum",
      "members": {
        "COUNT_DISTINCT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "COUNT_DISTINCT"
          }
        }
      }
    },
```

## Options / Props

### AccessBudget

- Kind: structure
- Controls and tracks usage limits for associated configured tables within a collaboration across queries and job. Supports both period-based budgets that can renew (daily, weekly, or monthly) and fixed lifetime budgets. Contains the resource ARN, remaining budget information, and up to two budget configurations (period-based and lifetime). By default, table usage is unlimited unless a budget is configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/(configuredtableassociation\|intermediatetable)/[\d\w-]+$` | The Amazon Resource Name (ARN) of the access budget resource. |
| `details` | list<[AccessBudgetDetails](shapes-1.md#accessbudgetdetails)> | yes | length 1..2 | Detailed budget information including time bounds, remaining budget, and refresh settings. |
| `aggregateRemainingBudget` | integer | yes | range 0.. | The total remaining budget across all budget parameters, showing the lower value between the per-period budget and lifetime budget for this access budget. For individual parameter budgets, see `remainingBudget`. |

### AccessBudgetDetails

- Kind: structure
- Detailed information about an access budget including time bounds, budget allocation, and configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The start time for the access budget period. |
| `endTime` | timestamp | no |  | The end time for the access budget period. |
| `remainingBudget` | integer | yes | range 0.. | The remaining budget amount available for use within this access budget. |
| `budget` | integer | yes | range 0..1000000 | The total budget allocation amount for this access budget. |
| `budgetType` | [AccessBudgetType](shapes-1.md#accessbudgettype) | yes |  | Specifies the time period for limiting table usage in queries and jobs. For calendar-based periods, the budget can renew if auto refresh is enabled. For lifetime budgets, the limit applies to the total usage throughout the collaboration. Valid values are:<br>`CALENDAR_DAY` - Limit table usage per day.<br>`CALENDAR_WEEK` - Limit table usage per week.<br>`CALENDAR_MONTH` - Limit table usage per month.<br>`LIFETIME` - Limit total table usage for the collaboration duration. |
| `autoRefresh` | [AutoRefreshMode](shapes-1.md#autorefreshmode) | no |  | Indicates whether the budget automatically refreshes for each time period specified in `budgetType`. Valid values are:<br>`ENABLED` - The budget refreshes automatically at the start of each period.<br>`DISABLED` - The budget must be refreshed manually.<br>`NULL` - The value is null when `budgetType` is set to `LIFETIME`. |

### AccessBudgetType

- Kind: enum

| Value | Description |
|---|---|
| `CALENDAR_DAY` |  |
| `CALENDAR_MONTH` |  |
| `CALENDAR_WEEK` |  |
| `LIFETIME` |  |

### AccessBudgetsPrivacyTemplateParametersInput

- Kind: structure
- Input parameters for privacy budget templates that support access budgets functionality, enabling enhanced budget management capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `budgetParameters` | list<[BudgetParameter](shapes-1.md#budgetparameter)> | yes | length 1..2 | An array of budget parameters that define the access budget configuration for the privacy template. |
| `resourceArn` | string | yes | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/(configuredtableassociation\|intermediatetable)/[\d\w-]+$` | The Amazon Resource Name (ARN) of the resource associated with this privacy budget template. |

### AccessBudgetsPrivacyTemplateParametersOutput

- Kind: structure
- Output parameters for privacy budget templates with access budgets support, containing the configured budget information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `budgetParameters` | list<[BudgetParameter](shapes-1.md#budgetparameter)> | yes | length 1..2 | An array of budget parameters returned from the access budget configuration. |
| `resourceArn` | string | yes | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/(configuredtableassociation\|intermediatetable)/[\d\w-]+$` | The Amazon Resource Name (ARN) of the resource associated with this privacy budget template. |

### AccessBudgetsPrivacyTemplateUpdateParameters

- Kind: structure
- Update parameters for privacy budget templates with access budgets functionality, allowing modification of existing budget configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `budgetParameters` | list<[BudgetParameter](shapes-1.md#budgetparameter)> | yes | length 1..2 | Updated array of budget parameters for the access budget configuration. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Caller does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `reason` | string | no |  | A reason code for the exception. |

### AdditionalAnalyses

- Kind: enum

| Value | Description |
|---|---|
| `ALLOWED` |  |
| `REQUIRED` |  |
| `NOT_ALLOWED` |  |

### AggregateColumn

- Kind: structure
- Column in configured table that can be used in aggregate function in query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnNames` | list<string> | yes | length 1.. | Column names in configured table of aggregate columns. |
| `function` | string | yes |  | Aggregation function that can be applied to aggregate column in query. |

### AggregationConstraint

- Kind: structure
- Constraint on query output removing output rows that do not meet a minimum number of distinct values of a specified column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes | length 1..127; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | Column in aggregation constraint for which there must be a minimum number of distinct values in an output row for it to be in the query output. |
| `minimum` | integer | yes | range 2..100000 | The minimum number of distinct values that an output row must be an aggregation of. Minimum threshold of distinct values for a specified column that must exist in an output row for it to be in the query output. |
| `type` | string | yes |  | The type of aggregation the constraint allows. The only valid value is currently `COUNT_DISTINCT`. |

### AggregationThresholdType

- Kind: enum

| Value | Description |
|---|---|
| `COUNT_DISTINCT` |  |

### AllowedAggregateExpressionType

- Kind: enum

| Value | Description |
|---|---|
| `COLUMNS_ONLY` |  |
| `ANY_EXPRESSION` |  |

### AnalysisFormat

- Kind: enum

| Value | Description |
|---|---|
| `SQL` |  |
| `PYSPARK_1_0` |  |
| `PYSPARK_2_0` |  |

### AnalysisLogExportError

- Kind: structure
- The analysis log export error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The error code for the analysis log export. |
| `message` | string | yes |  | The message for the analysis log export error. |

### AnalysisLogExportOutputConfiguration

- Kind: structure
- Contains configuration details for analysis log export output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [AnalysisLogExportS3OutputConfiguration](shapes-1.md#analysislogexports3outputconfiguration) | yes |  | Required configuration for an analysis log export with an `s3` output type. |

### AnalysisLogExportResultConfiguration

- Kind: structure
- Contains configurations for analysis log export results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [AnalysisLogExportOutputConfiguration](shapes-1.md#analysislogexportoutputconfiguration) | yes |  | The configuration for analysis log export results. |

### AnalysisLogExportS3OutputConfiguration

- Kind: structure
- Contains output information for an analysis log export with an S3 output type.<br>The exported logs are written under the bucket and key prefix that you specify. The path includes the collaboration ID, the protected query ID, and the analysis log export ID. Because the path includes the export ID, exporting the same query more than once doesn't overwrite the logs from an earlier export.<br>Note:<br>The exported logs are encrypted using the default encryption configuration of the destination bucket. Clean Rooms doesn't accept a KMS key for log export. To encrypt the exported logs with a customer managed key, configure the bucket's default encryption to use that key before you export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The S3 bucket that the exported analysis logs are written to. The bucket must be in the same Amazon Web Services Region as the collaboration. |
| `keyPrefix` | string | no | length 0..512; pattern `^[\w!.=*/-]*$` | The S3 key prefix under which the exported analysis logs are written.<br>Only one export can be in progress at a time for a given query and destination. To export the same query twice at once, use a different key prefix for the second export. |

### AnalysisLogExportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### AnalysisMethod

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_QUERY` |  |
| `DIRECT_JOB` |  |
| `MULTIPLE` |  |

### AnalysisRuleAggregation

- Kind: structure
- A type of analysis rule that enables query structure and specified queries that produce aggregate statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregateColumns` | list<[AggregateColumn](shapes-1.md#aggregatecolumn)> | yes | length 1.. | The columns that query runners are allowed to use in aggregation queries. |
| `joinColumns` | list<string> | yes |  | Columns in configured table that can be used in join statements and/or as aggregate columns. They can never be outputted directly. |
| `joinRequired` | string | no |  | Control that requires member who runs query to do a join with their configured table and/or other configured table in query. |
| `allowedJoinOperators` | list<string> | no | length ..2 | Which logical operators (if any) are to be used in an INNER JOIN match condition. Default is `AND`. |
| `dimensionColumns` | list<string> | yes |  | The columns that query runners are allowed to select, group by, or filter by. |
| `scalarFunctions` | list<string> | yes |  | Set of scalar functions that are allowed to be used on dimension columns and the output of aggregation of metrics. |
| `outputConstraints` | list<[AggregationConstraint](shapes-1.md#aggregationconstraint)> | yes | length 1.. | Columns that must meet a specific threshold value (after an aggregation function is applied to it) for each output row to be returned. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the direct query.<br>The `additionalAnalyses` parameter is currently supported for the list analysis rule (`AnalysisRuleList`) and the custom analysis rule (`AnalysisRuleCustom`). |

### AnalysisRuleList

- Kind: structure
- A type of analysis rule that enables row-level analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `joinColumns` | list<string> | yes | length 1.. | Columns that can be used to join a configured table with the table of the member who can query and other members' configured tables. |
| `allowedJoinOperators` | list<string> | no | length ..2 | The logical operators (if any) that are to be used in an INNER JOIN match condition. Default is `AND`. |
| `listColumns` | list<string> | yes |  | Columns that can be listed in the output. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the direct query. |

### AnalysisRuleType

- Kind: enum

| Value | Description |
|---|---|
| `AGGREGATION` |  |
| `LIST` |  |
| `CUSTOM` |  |
| `ID_MAPPING_TABLE` |  |

### AnalysisSchema

- Kind: structure
- A relation within an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `referencedTables` | list<string> | no |  | The tables referenced in the analysis schema. |

### AnalysisSourceMetadata

- Kind: union
- The analysis source metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifacts` | [AnalysisTemplateArtifactMetadata](shapes-1.md#analysistemplateartifactmetadata) | no |  | The artifacts of the analysis source metadata. |

### AnalysisTemplateArtifactMetadata

- Kind: structure
- The analysis template artifact metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryPointHash` | [Hash](shapes-1.md#hash) | yes |  | The hash of the entry point for the analysis template artifact metadata. |
| `additionalArtifactHashes` | list<[Hash](shapes-1.md#hash)> | no |  | Additional artifact hashes for the analysis template. |

### AnalysisTemplateSummary

- Kind: structure
- The metadata of the analysis template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template. |
| `createTime` | timestamp | yes |  | The time that the analysis template summary was created. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the analysis template. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis template. |
| `updateTime` | timestamp | yes |  | The time that the analysis template summary was last updated. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the member who created the analysis template. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the analysis template summary’s associated collaboration. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis template summary belongs to. Currently accepts collaboration ID. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the analysis template. |
| `isSyntheticData` | boolean | no |  | Indicates if this analysis template summary generated synthetic data. |

### AnalysisTemplateValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `INVALID` |  |
| `UNABLE_TO_VALIDATE` |  |

### AnalysisTemplateValidationStatusDetail

- Kind: structure
- The status details of the analysis template validation. Clean Rooms Differential Privacy uses a general-purpose query structure to support complex SQL queries and validates whether an analysis template fits that general-purpose query structure. Validation is performed when analysis templates are created and fetched. Because analysis templates are immutable by design, we recommend that you create analysis templates after you associate the configured tables with their analysis rule to your collaboration.<br>For more information, see [https://docs.aws.amazon.com/clean-rooms/latest/userguide/analysis-rules-custom.html#custom-diff-privacy](https://docs.aws.amazon.com/clean-rooms/latest/userguide/analysis-rules-custom.html#custom-diff-privacy).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AnalysisTemplateValidationType](shapes-1.md#analysistemplatevalidationtype) | yes |  | The type of validation that was performed. |
| `status` | [AnalysisTemplateValidationStatus](shapes-1.md#analysistemplatevalidationstatus) | yes |  | The status of the validation. |
| `reasons` | list<[AnalysisTemplateValidationStatusReason](shapes-1.md#analysistemplatevalidationstatusreason)> | no |  | The reasons for the validation results. |

### AnalysisTemplateValidationStatusReason

- Kind: structure
- The reasons for the validation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The validation message. |

### AnalysisTemplateValidationType

- Kind: enum

| Value | Description |
|---|---|
| `DIFFERENTIAL_PRIVACY` |  |

### AnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_ANALYSIS` |  |
| `ADDITIONAL_ANALYSIS` |  |

### AnalyticsEngine

- Kind: enum

| Value | Description |
|---|---|
| `SPARK` |  |
| `CLEAN_ROOMS_SQL` |  |

### ApprovalStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `DENIED` |  |
| `PENDING` |  |

### ApprovalStatusDetails

- Kind: structure
- Contains detailed information about the approval state of a given member in the collaboration for a given collaboration change request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ApprovalStatus](shapes-1.md#approvalstatus) | yes |  | The approval status of a member's vote on the change request. Valid values are PENDING (if they haven't voted), APPROVED, or DENIED. |

### AthenaTableReference

- Kind: structure
- A reference to a table within Athena.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | [CommercialRegion](shapes-1.md#commercialregion) | no |  | The Amazon Web Services Region where the Athena table is located. This parameter is required to uniquely identify and access tables across different Regions. |
| `workGroup` | string | yes | length 1..128; pattern `^([a-zA-Z0-9._-])*$` | The workgroup of the Athena table reference. |
| `outputLocation` | string | no | length 8..1024; pattern `^s3://[a-z0-9.-]{3,63}(.*)$` | The output location for the Athena table. |
| `databaseName` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_]+-)*([a-zA-Z0-9_]+))?$` | The database name. |
| `tableName` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_]+)*([a-zA-Z0-9_]+))?$` | The table reference. |
| `catalogName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The catalog name. |

### AutoApprovedChangeType

- Kind: enum

| Value | Description |
|---|---|
| `ADD_MEMBER` |  |
| `GRANT_RECEIVE_RESULTS_ABILITY` |  |
| `REVOKE_RECEIVE_RESULTS_ABILITY` |  |
| `GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY` |  |
| `REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY` |  |

### AutoRefreshMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### BaseTableDependencyType

- Kind: enum

| Value | Description |
|---|---|
| `TABLE` |  |
| `INTERMEDIATE_TABLE` |  |
| `ID_MAPPING_TABLE` |  |

### BaseTableParentType

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT` |  |
| `INDIRECT` |  |

### BatchGetCollaborationAnalysisTemplateError

- Kind: structure
- Details of errors thrown by the call to retrieve multiple analysis templates within a collaboration by their identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template. |
| `code` | string | yes |  | An error code for the error. |
| `message` | string | yes |  | A description of why the call failed. |

### BatchGetSchemaAnalysisRuleError

- Kind: structure
- An error that describes why a schema could not be fetched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | An error name for the error. |
| `type` | [AnalysisRuleType](shapes-1.md#analysisruletype) | yes |  | The analysis rule type. |
| `code` | string | yes |  | An error code for the error. |
| `message` | string | yes |  | A description of why the call failed. |

### BatchGetSchemaError

- Kind: structure
- An error describing why a schema could not be fetched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | An error name for the error. |
| `code` | string | yes |  | An error code for the error. |
| `message` | string | yes |  | An error message for the error. |

### BilledJobResourceUtilization

- Kind: structure
- Information related to the utilization of resources that have been billed or charged for in a given context, such as a protected job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `units` | double | yes |  | The number of Clean Rooms Processing Unit (CRPU) hours that have been billed. |

### BilledResourceUtilization

- Kind: structure
- Information related to the utilization of resources that have been billed or charged for in a given context, such as a protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `units` | double | yes |  | The number of Clean Rooms Processing Unit (CRPU) hours that have been billed. |

### BudgetParameter

- Kind: structure
- Individual budget parameter configuration that defines specific budget allocation settings for access budgets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AccessBudgetType](shapes-1.md#accessbudgettype) | yes |  | The type of budget parameter being configured. |
| `budget` | integer | yes | range 0..1000000 | The budget allocation amount for this specific parameter. |
| `autoRefresh` | [AutoRefreshMode](shapes-1.md#autorefreshmode) | no |  | Whether this individual budget parameter automatically refreshes when the budget period resets. |

### ChangeRequestAction

- Kind: enum

| Value | Description |
|---|---|
| `APPROVE` |  |
| `DENY` |  |
| `CANCEL` |  |
| `COMMIT` |  |

### ChangeRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `APPROVED` |  |
| `CANCELLED` |  |
| `DENIED` |  |
| `COMMITTED` |  |

### ChangeSpecificationType

- Kind: enum

| Value | Description |
|---|---|
| `MEMBER` |  |
| `COLLABORATION` |  |

### ChangeType

- Kind: enum

| Value | Description |
|---|---|
| `ADD_MEMBER` |  |
| `GRANT_RECEIVE_RESULTS_ABILITY` |  |
| `REVOKE_RECEIVE_RESULTS_ABILITY` |  |
| `EDIT_AUTO_APPROVED_CHANGE_TYPES` |  |
| `ADD_PAYER_CANDIDATE` |  |
| `REMOVE_PAYER_CANDIDATE` |  |
| `GRANT_CAN_RECEIVE_MODEL_OUTPUT` |  |
| `GRANT_CAN_RECEIVE_INFERENCE_OUTPUT` |  |
| `REVOKE_CAN_RECEIVE_MODEL_OUTPUT` |  |
| `REVOKE_CAN_RECEIVE_INFERENCE_OUTPUT` |  |
| `GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY` |  |
| `REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY` |  |

### ChildResourceType

- Kind: enum

| Value | Description |
|---|---|
| `INTERMEDIATE_TABLE` |  |

### CollaborationAnalysisTemplateSummary

- Kind: structure
- The metadata of the analysis template within a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template. |
| `createTime` | timestamp | yes |  | The time that the summary of the analysis template in a collaboration was created. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the analysis template. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis template. |
| `updateTime` | timestamp | yes |  | The time that the summary of the analysis template in the collaboration was last updated. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the analysis template’s associated collaboration. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the analysis template. |
| `isSyntheticData` | boolean | no |  | Indicates if this collaboration analysis template uses synthetic data generation. |

### CollaborationChangeSpecification

- Kind: structure
- Defines the specific changes being requested for a collaboration, including configuration modifications and approval requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoApprovedChangeTypes` | list<[AutoApprovedChangeType](shapes-1.md#autoapprovedchangetype)> | no |  | Defines requested updates to properties of the collaboration. Currently, this only supports modifying which change types are auto-approved for the collaboration. |

### CollaborationConfiguredAudienceModelAssociation

- Kind: structure
- The configured audience model association within a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the configured audience model association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/configuredaudiencemodelassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the configured audience model association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the configured audience model associations belong to. Accepts collaboration ID. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the configured audience model's associated collaboration. |
| `configuredAudienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configure audience model. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model association. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Only supports Amazon Web Services account ID. |
| `createTime` | timestamp | yes |  | The time at which the configured audience model association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured audience model association was updated. |

### CollaborationConfiguredAudienceModelAssociationSummary

- Kind: structure
- A summary of the configured audience model association in the collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/configuredaudiencemodelassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the configured audience model association. |
| `createTime` | timestamp | yes |  | The time at which the configured audience model association was created. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the configured audience model association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model association. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured audience model association was updated. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the configured audience model's associated collaboration. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the configured audience model associations belong to. Accepts collaboration ID. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Only supports Amazon Web Services account ID. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model association. |

### CollaborationIdNamespaceAssociation

- Kind: structure
- Defines details for the collaboration ID namespace association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration ID namespace association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idnamespaceassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration ID namespace association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the collaboration ID namespace association. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains the collaboration ID namespace association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the collaboration ID namespace association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the collaboration ID namespace association. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique identifier of the Amazon Web Services account that created the collaboration ID namespace association. |
| `createTime` | timestamp | yes |  | The time at which the collaboration ID namespace association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the collaboration ID namespace was updated. |
| `inputReferenceConfig` | [IdNamespaceAssociationInputReferenceConfig](shapes-1.md#idnamespaceassociationinputreferenceconfig) | yes |  | The input reference configuration that's necessary to create the collaboration ID namespace association. |
| `inputReferenceProperties` | [IdNamespaceAssociationInputReferenceProperties](shapes-1.md#idnamespaceassociationinputreferenceproperties) | yes |  | The input reference properties that are needed to create the collaboration ID namespace association. |
| `idMappingConfig` | [IdMappingConfig](shapes-1.md#idmappingconfig) | no |  |  |

### CollaborationIdNamespaceAssociationSummary

- Kind: structure
- Provides summary information about the collaboration ID namespace association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idnamespaceassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration ID namespace association. |
| `createTime` | timestamp | yes |  | The time at which the collaboration ID namespace association was created. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration ID namespace association. |
| `updateTime` | timestamp | yes |  | The most recent time at which the collaboration ID namespace association was updated. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this collaboration ID namespace association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this collaboration ID namespace association. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account that created this collaboration ID namespace association. |
| `inputReferenceConfig` | [IdNamespaceAssociationInputReferenceConfig](shapes-1.md#idnamespaceassociationinputreferenceconfig) | yes |  | The input reference configuration that's used to create the collaboration ID namespace association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the collaboration ID namespace association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the collaboration ID namepsace association. |
| `inputReferenceProperties` | [IdNamespaceAssociationInputReferencePropertiesSummary](shapes-1.md#idnamespaceassociationinputreferencepropertiessummary) | yes |  | The input reference properties that are used to create the collaboration ID namespace association. |

### CollaborationJobLogStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CollaborationQueryLogStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CollaborationSummary

- Kind: structure
- The metadata of the collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the collaboration. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A human-readable identifier provided by the collaboration owner. Display names are not unique. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `creatorDisplayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name of the collaboration creator. |
| `createTime` | timestamp | yes |  | The time when the collaboration was created. |
| `updateTime` | timestamp | yes |  | The time the collaboration metadata was last updated. |
| `memberStatus` | string | yes |  | The status of a member in a collaboration. |
| `membershipId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of a member in a collaboration. |
| `membershipArn` | string | no | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The ARN of a member in a collaboration. |
| `analyticsEngine` | [AnalyticsEngine](shapes-1.md#analyticsengine) | no |  | The analytics engine.<br>Note:<br>After July 16, 2025, the `CLEAN_ROOMS_SQL` parameter will no longer be available. |

### Column

- Kind: structure
- A column within a schema relation, derived from the underlying table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the column. |
| `type` | string | yes | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The type of the column. |

### ColumnLineageEntry

- Kind: structure
- Contains column lineage information that traces a disallowed output column back to its source in a base table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `column` | string | yes | length 1..127; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the column in the intermediate table. |
| `sourceColumn` | string | yes | length 1..127; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the column in the source table. |
| `sourceName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the source table. |
| `sourceId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the source table. |
| `sourceType` | [BaseTableDependencyType](shapes-1.md#basetabledependencytype) | yes |  | The type of the source table. |
| `sourceAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the owner of the source table. |

### CommercialRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-west-1` |  |
| `us-west-2` |  |
| `us-east-1` |  |
| `us-east-2` |  |
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-south-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-southeast-5` |  |
| `ap-southeast-4` |  |
| `ap-southeast-7` |  |
| `ap-south-1` |  |
| `ap-northeast-3` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ca-central-1` |  |
| `ca-west-1` |  |
| `eu-south-1` |  |
| `eu-west-3` |  |
| `eu-south-2` |  |
| `eu-central-2` |  |
| `eu-central-1` |  |
| `eu-north-1` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `me-south-1` |  |
| `me-central-1` |  |
| `il-central-1` |  |
| `sa-east-1` |  |
| `mx-central-1` |  |
| `ap-east-2` |  |

### ComparisonControls

- Kind: structure
- Specifies how a query can compare the columns in a table, including literal comparisons and column-to-column comparisons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedLiteralComparisonColumns` | list<string> | yes |  | The columns that a query can compare to literal values, for example, in a WHERE clause. Clean Rooms rejects a query that compares any other column to a literal value. Specify an empty list to block literal comparison on every column. You can't specify a column that you also use as an identity column in an aggregation threshold. |
| `allowedColumnComparisonColumns` | list<string> | yes |  | The columns that a query can compare to another column, for example, in a join, a WHERE clause, a GROUP BY clause, or a window function. Clean Rooms rejects a query that uses any other column in a column-to-column comparison. Specify an empty list to block column-to-column comparison on every column. |

### ConfigurationDetails

- Kind: union
- The configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directAnalysisConfigurationDetails` | [DirectAnalysisConfigurationDetails](shapes-1.md#directanalysisconfigurationdetails) | no |  | The direct analysis configuration details. |

### ConfiguredAudienceModelAssociation

- Kind: structure
- Details about the configured audience model association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the configured audience model association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/configuredaudiencemodelassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the configured audience model association. |
| `configuredAudienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that was used for this configured audience model association. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that contains this configured audience model association. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership that contains this configured audience model association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the collaboration that contains this configured audience model association. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this configured audience model association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model association. |
| `manageResourcePolicies` | boolean | yes |  | When `TRUE`, indicates that the resource policy for the configured audience model resource being associated is configured for Clean Rooms to manage permissions related to the given collaboration. When `FALSE`, indicates that the configured audience model resource owner will manage permissions related to the given collaboration. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model association. |
| `createTime` | timestamp | yes |  | The time at which the configured audience model association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured audience model association was updated. |

### ConfiguredAudienceModelAssociationSummary

- Kind: structure
- A summary of the configured audience model association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the membership that contains the configured audience model association. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership that contains the configured audience model association. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains the configured audience model association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the collaboration that configured audience model is associated with. |
| `createTime` | timestamp | yes |  | The time at which the configured audience model association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured audience model association was updated. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the configured audience model association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/configuredaudiencemodelassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the configured audience model association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model association. |
| `configuredAudienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that was used for this configured audience model association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model association. |

### ConfiguredTableAnalysisRuleType

- Kind: enum

| Value | Description |
|---|---|
| `AGGREGATION` |  |
| `LIST` |  |
| `CUSTOM` |  |

### ConfiguredTableAssociationAnalysisRule

- Kind: structure
- An analysis rule for a configured table association. This analysis rule specifies how data from the table can be used within its associated collaboration. In the console, the `ConfiguredTableAssociationAnalysisRule` is referred to as the collaboration analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership identifier for the configured table association analysis rule. |
| `configuredTableAssociationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the configured table association. |
| `configuredTableAssociationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtableassociation/[\d\w-]+/[\d\w-]+$` | The Amazon Resource Name (ARN) of the configured table association. |
| `policy` | [ConfiguredTableAssociationAnalysisRulePolicy](shapes-1.md#configuredtableassociationanalysisrulepolicy) | yes |  | The policy of the configured table association analysis rule. |
| `type` | [ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype) | yes |  | The type of the configured table association analysis rule. |
| `createTime` | timestamp | yes |  | The creation time of the configured table association analysis rule. |
| `updateTime` | timestamp | yes |  | The update time of the configured table association analysis rule. |

### ConfiguredTableAssociationAnalysisRuleAggregation

- Kind: structure
- The configured table association analysis rule applied to a configured table with the aggregation analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedResultReceivers` | list<string> | no |  | The list of collaboration members who are allowed to receive results of queries run with this configured table. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The list of resources or wildcards (ARNs) that are allowed to perform additional analysis on query output.<br>The `allowedAdditionalAnalyses` parameter is currently supported for the list analysis rule (`AnalysisRuleList`) and the custom analysis rule (`AnalysisRuleCustom`). |

### ConfiguredTableAssociationAnalysisRuleCustom

- Kind: structure
- The configured table association analysis rule applied to a configured table with the custom analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedResultReceivers` | list<string> | no |  | The list of collaboration members who are allowed to receive results of queries run with this configured table. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The list of resources or wildcards (ARNs) that are allowed to perform additional analysis on query output. |

### ConfiguredTableAssociationAnalysisRuleList

- Kind: structure
- The configured table association analysis rule applied to a configured table with the list analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedResultReceivers` | list<string> | no |  | The list of collaboration members who are allowed to receive results of queries run with this configured table. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The list of resources or wildcards (ARNs) that are allowed to perform additional analysis on query output. |

### ConfiguredTableAssociationAnalysisRulePolicy

- Kind: union
- Controls on the query specifications that can be run on an associated configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [ConfiguredTableAssociationAnalysisRulePolicyV1](shapes-1.md#configuredtableassociationanalysisrulepolicyv1) | no |  | The policy for the configured table association analysis rule. |

### ConfiguredTableAssociationAnalysisRulePolicyV1

- Kind: union
- Controls on the query specifications that can be run on an associated configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `list` | [ConfiguredTableAssociationAnalysisRuleList](shapes-1.md#configuredtableassociationanalysisrulelist) | no |  | Analysis rule type that enables only list queries on a configured table. |
| `aggregation` | [ConfiguredTableAssociationAnalysisRuleAggregation](shapes-1.md#configuredtableassociationanalysisruleaggregation) | no |  | Analysis rule type that enables only aggregation queries on a configured table. |
| `custom` | [ConfiguredTableAssociationAnalysisRuleCustom](shapes-1.md#configuredtableassociationanalysisrulecustom) | no |  | Analysis rule type that enables the table owner to approve custom SQL queries on their configured tables. It supports differential privacy. |

### ConfiguredTableAssociationAnalysisRuleType

- Kind: enum

| Value | Description |
|---|---|
| `AGGREGATION` |  |
| `LIST` |  |
| `CUSTOM` |  |

### ConfiguredTableAssociationSchemaTypeProperties

- Kind: structure
- Contains the schema type properties for a configured table association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuredTableAssociationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the configured table association. |

### ConfiguredTableAssociationSummary

- Kind: structure
- The configured table association summary for the objects listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuredTableId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique configured table ID that this configured table association refers to. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership that the configured table association belongs to. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership that the configured table association belongs to. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the configured table association. The table is identified by this name when running Protected Queries against the underlying data. |
| `createTime` | timestamp | yes |  | The time the configured table association was created. |
| `updateTime` | timestamp | yes |  | The time the configured table association was last updated. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table association. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtableassociation/[\d\w-]+/[\d\w-]+$` | The unique ARN for the configured table association. |
| `analysisRuleTypes` | list<[ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype)> | no |  | The analysis rule types that are associated with the configured table associations in this summary. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceId` | string | no |  | The ID of the conflicting resource. |
| `resourceType` | string | no |  | The type of the conflicting resource. |
| `reason` | string | no |  | A reason code for the exception. |

### ConsolidatedPolicyAggregation

- Kind: structure
- Controls on the analysis specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregateColumns` | list<[AggregateColumn](shapes-1.md#aggregatecolumn)> | yes | length 1.. | Aggregate columns in consolidated policy aggregation. |
| `joinColumns` | list<string> | yes |  | The columns to join on. |
| `joinRequired` | string | no |  | Join required |
| `allowedJoinOperators` | list<string> | no | length ..2 | The allowed join operators. |
| `dimensionColumns` | list<string> | yes |  | The dimension columns of the consolidated policy aggregation. |
| `scalarFunctions` | list<string> | yes |  | The scalar functions. |
| `outputConstraints` | list<[AggregationConstraint](shapes-1.md#aggregationconstraint)> | yes | length 1.. | The output constraints of the consolidated policy aggregation. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | Additional analyses for the consolidated policy aggregation. |
| `allowedResultReceivers` | list<string> | no |  | The allowed result receivers. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The additional analyses allowed by the consolidated policy aggregation. |

### ConsolidatedPolicyList

- Kind: structure
- Controls on the analysis specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `joinColumns` | list<string> | yes | length 1.. | The columns to join on. |
| `allowedJoinOperators` | list<string> | no | length ..2 | The allowed join operators in the consolidated policy list. |
| `listColumns` | list<string> | yes |  | The columns in the consolidated policy list. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | Additional analyses for the consolidated policy list. |
| `allowedResultReceivers` | list<string> | no |  | The allowed result receivers. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The additional analyses allowed by the consolidated policy list. |

### CustomMLMemberAbility

- Kind: enum

| Value | Description |
|---|---|
| `CAN_RECEIVE_MODEL_OUTPUT` |  |
| `CAN_RECEIVE_INFERENCE_OUTPUT` |  |

### DataEncryptionMetadata

- Kind: structure
- The settings for client-side encryption for cryptographic computing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowCleartext` | boolean | yes |  | Indicates whether encrypted tables can contain cleartext data (`TRUE`) or are to cryptographically process every column (`FALSE`). |
| `allowDuplicates` | boolean | yes |  | Indicates whether Fingerprint columns can contain duplicate entries (`TRUE`) or are to contain only non-repeated values (`FALSE`). |
| `allowJoinsOnColumnsWithDifferentNames` | boolean | yes |  | Indicates whether Fingerprint columns can be joined on any other Fingerprint column with a different name (`TRUE`) or can only be joined on Fingerprint columns of the same name (`FALSE`). |
| `preserveNulls` | boolean | yes |  | Indicates whether NULL values are to be copied as NULL to encrypted tables (`TRUE`) or cryptographically processed (`FALSE`). |

### DatabricksConnectionType

- Kind: union
- Type of the connector to be used for connecting to Databricks. Supported connector: Delta Sharing

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deltaSharing` | [DatabricksDeltaSharingConnection](shapes-1.md#databricksdeltasharingconnection) | no |  | Details about Connector for Databricks |

### DatabricksDeltaSharingConnection

- Kind: structure
- Details about Delta Sharing Connector for Databricks

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deltaShareEndpoint` | string | yes | length 10..1024; pattern `^https://(?:[a-zA-Z0-9.-]+\.cloud\.databricks\.com/api/2\.0/delta-sharing\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.opensharing\.[a-z0-9-]+\.cloud\.databricks\.com/api/2\.0/opensharing)/metastores/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/recipients/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The base URL of a Delta Sharing server that hosts shared datasets. |
| `shareName` | string | yes | length 1..255; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}]+$` | Name of the Share used for OpenSharing (Delta Sharing) the Databricks Table. |

### DatabricksTableReference

- Kind: structure
- A reference to a table within Databricks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaName` | string | yes | length 1..255; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}]+$` | Name of the Schema within Databricks. |
| `tableName` | string | yes | length 1..255; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}]+$` | Name of the Table within Databricks. |
| `workspaceUrl` | string | yes | length 10..256; pattern `^https://[a-zA-Z0-9.-]+\.cloud\.databricks\.com/?$` | URL for the Databricks Workspace. |
| `connectionType` | [DatabricksConnectionType](shapes-1.md#databricksconnectiontype) | yes |  | Type of the connector to be used for connecting to Databricks. Supported connector: Delta Sharing |

### DifferentialPrivacyAggregationType

- Kind: enum

| Value | Description |
|---|---|
| `AVG` |  |
| `COUNT` |  |
| `COUNT_DISTINCT` |  |
| `SUM` |  |
| `STDDEV` |  |

### DifferentialPrivacyColumn

- Kind: structure
- Specifies the name of the column that contains the unique identifier of your users, whose privacy you want to protect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the column, such as user_id, that contains the unique identifier of your users, whose privacy you want to protect. If you want to turn on differential privacy for two or more tables in a collaboration, you must configure the same column as the user identifier column in both analysis rules. |

### DifferentialPrivacyConfiguration

- Kind: structure
- Specifies the unique identifier for your users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columns` | list<[DifferentialPrivacyColumn](shapes-1.md#differentialprivacycolumn)> | yes | length 1..1 | The name of the column (such as user_id) that contains the unique identifier of your users whose privacy you want to protect. If you want to turn on diﬀerential privacy for two or more tables in a collaboration, you must conﬁgure the same column as the user identiﬁer column in both analysis rules. |

### DifferentialPrivacyParameters

- Kind: structure
- An array that contains the sensitivity parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sensitivityParameters` | list<[DifferentialPrivacySensitivityParameters](shapes-1.md#differentialprivacysensitivityparameters)> | yes |  | Provides the sensitivity parameters that you can use to better understand the total amount of noise in query results. |

### DifferentialPrivacyPreviewAggregation

- Kind: structure
- Provides an estimate of the number of aggregation functions that the member who can query can run given the epsilon and noise parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DifferentialPrivacyAggregationType](shapes-1.md#differentialprivacyaggregationtype) | yes |  | The type of aggregation function. |
| `maxCount` | integer | yes | range 0.. | The maximum number of aggregations that the member who can query can run given the epsilon and noise parameters. |

### DifferentialPrivacyPreviewParametersInput

- Kind: structure
- The epsilon and noise parameters that you want to preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | integer | yes | range 1..20 | The epsilon value that you want to preview. |
| `usersNoisePerQuery` | integer | yes | range 10..100 | Noise added per query is measured in terms of the number of users whose contributions you want to obscure. This value governs the rate at which the privacy budget is depleted. |

### DifferentialPrivacyPrivacyBudget

- Kind: structure
- Specifies the configured epsilon value and the utility in terms of total aggregations, as well as the remaining aggregations available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregations` | list<[DifferentialPrivacyPrivacyBudgetAggregation](shapes-1.md#differentialprivacyprivacybudgetaggregation)> | yes |  | This information includes the configured epsilon value and the utility in terms of total aggregations, as well as the remaining aggregations. |
| `epsilon` | integer | yes | range 1..20 | The epsilon value that you configured. |

### DifferentialPrivacyPrivacyBudgetAggregation

- Kind: structure
- Information about the total number of aggregations, as well as the remaining aggregations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DifferentialPrivacyAggregationType](shapes-1.md#differentialprivacyaggregationtype) | yes |  | The different types of aggregation functions that you can perform. |
| `maxCount` | integer | yes | range 0.. | The maximum number of aggregation functions that you can perform with the given privacy budget. |
| `remainingCount` | integer | yes | range 0.. | The remaining number of aggregation functions that can be run with the available privacy budget. |

### DifferentialPrivacyPrivacyImpact

- Kind: structure
- Information about the number of aggregation functions that the member who can query can run given the epsilon and noise parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregations` | list<[DifferentialPrivacyPreviewAggregation](shapes-1.md#differentialprivacypreviewaggregation)> | yes |  | The number of aggregation functions that you can perform. |

### DifferentialPrivacySensitivityParameters

- Kind: structure
- Provides the sensitivity parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregationType` | [DifferentialPrivacyAggregationType](shapes-1.md#differentialprivacyaggregationtype) | yes |  | The type of aggregation function that was run. |
| `aggregationExpression` | string | yes | length 1.. | The aggregation expression that was run. |
| `userContributionLimit` | integer | yes | range 0.. | The maximum number of rows contributed by a user in a SQL query. |
| `minColumnValue` | float | no |  | The lower bound of the aggregation expression. |
| `maxColumnValue` | float | no |  | The upper bound of the aggregation expression. |

### DifferentialPrivacyTemplateParametersInput

- Kind: structure
- The epsilon and noise parameter values that you want to use for the differential privacy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | integer | yes | range 1..20 | The epsilon value that you want to use. |
| `usersNoisePerQuery` | integer | yes | range 10..100 | Noise added per query is measured in terms of the number of users whose contributions you want to obscure. This value governs the rate at which the privacy budget is depleted. |

### DifferentialPrivacyTemplateParametersOutput

- Kind: structure
- The epsilon and noise parameter values that were used for the differential privacy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | integer | yes | range 1..20 | The epsilon value that you specified. |
| `usersNoisePerQuery` | integer | yes | range 10..100 | Noise added per query is measured in terms of the number of users whose contributions you want to obscure. This value governs the rate at which the privacy budget is depleted. |

### DifferentialPrivacyTemplateUpdateParameters

- Kind: structure
- The epsilon and noise parameter values that you want to update in the differential privacy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | integer | no | range 1..20 | The updated epsilon value that you want to use. |
| `usersNoisePerQuery` | integer | no | range 10..100 | The updated value of noise added per query. It is measured in terms of the number of users whose contributions you want to obscure. This value governs the rate at which the privacy budget is depleted. |

### DirectAnalysisConfigurationDetails

- Kind: structure
- The direct analysis configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `receiverAccountIds` | list<string> | no |  | The account IDs for the member who received the results of a protected query. |

### ErrorMessageConfiguration

- Kind: structure
- A structure that defines the level of detail included in error messages returned by PySpark jobs. This configuration allows you to control the verbosity of error messages to help with troubleshooting PySpark jobs while maintaining appropriate security controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ErrorMessageType](shapes-1.md#errormessagetype) | yes |  | The level of detail for error messages returned by the PySpark job. When set to DETAILED, error messages include more information to help troubleshoot issues with your PySpark job.<br>Because this setting may expose sensitive data, it is recommended for development and testing environments. |

### ErrorMessageType

- Kind: enum

| Value | Description |
|---|---|
| `DETAILED` |  |

### GlueTableReference

- Kind: structure
- A reference to a table within an Glue data catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | [CommercialRegion](shapes-1.md#commercialregion) | no |  | The Amazon Web Services Region where the Glue table is located. This parameter is required to uniquely identify and access tables across different Regions. |
| `tableName` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the Glue table. |
| `databaseName` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_]+-)*([a-zA-Z0-9_]+))?$` | The name of the database the Glue table belongs to. |

### Hash

- Kind: structure
- Hash

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sha256` | string | no |  | The SHA-256 hash value. |

### IdMappingConfig

- Kind: structure
- The configuration settings for the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowUseAsDimensionColumn` | boolean | yes | model default `false` | An indicator as to whether you can use your column as a dimension column in the ID mapping table (`TRUE`) or not (`FALSE`).<br>Default is `FALSE`. |

### IdMappingTableInputReferenceConfig

- Kind: structure
- Provides the input reference configuration for the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputReferenceArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:.*:[0-9]+:(idmappingworkflow/.*)$` | The Amazon Resource Name (ARN) of the referenced resource in Entity Resolution. Valid values are ID mapping workflow ARNs. |
| `manageResourcePolicies` | boolean | yes |  | When `TRUE`, Clean Rooms manages permissions for the ID mapping table resource.<br>When `FALSE`, the resource owner manages permissions for the ID mapping table resource. |

### IdMappingTableInputReferenceProperties

- Kind: structure
- The input reference properties for the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingTableInputSource` | list<[IdMappingTableInputSource](shapes-1.md#idmappingtableinputsource)> | yes | length 2..2 | The input source of the ID mapping table. |

### IdMappingTableInputSource

- Kind: structure
- The input source of the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceAssociationId` | string | yes |  | The unique identifier of the ID namespace association. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | yes |  | The type of the input source of the ID mapping table. |

### IdMappingTableSchemaTypeProperties

- Kind: structure
- Additional properties that are specific to the type of the associated schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingTableInputSource` | list<[IdMappingTableInputSource](shapes-1.md#idmappingtableinputsource)> | yes | length 2..2 | Defines which ID namespace associations are used to create the ID mapping table. |
| `idMappingTableId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table. |

### IdMappingTableSummary

- Kind: structure
- Detailed information about the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this ID mapping table. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this ID mapping table. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership resource for this ID mapping table. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership resource for this ID mapping table. |
| `createTime` | timestamp | yes |  | The time at which this ID mapping table was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which this ID mapping table was updated. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of this ID mapping table. |
| `arn` | string | yes | length ..200; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idmappingtable/[\d\w-]+$` | The Amazon Resource Name (ARN) of this ID mapping table. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of this ID mapping table. |
| `inputReferenceConfig` | [IdMappingTableInputReferenceConfig](shapes-1.md#idmappingtableinputreferenceconfig) | yes |  | The input reference configuration for the ID mapping table. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of this ID mapping table. |

### IdNamespaceAssociation

- Kind: structure
- Provides information to create the ID namespace association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for this ID namespace association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idnamespaceassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the ID namespace association. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership resource for this ID namespace association. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership resource for this ID namespace association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this ID namespace association. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this ID namespace association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of this ID namespace association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ID namespace association. |
| `createTime` | timestamp | yes |  | The time at which the ID namespace association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the ID namespace association was updated. |
| `inputReferenceConfig` | [IdNamespaceAssociationInputReferenceConfig](shapes-1.md#idnamespaceassociationinputreferenceconfig) | yes |  | The input reference configuration for the ID namespace association. |
| `inputReferenceProperties` | [IdNamespaceAssociationInputReferenceProperties](shapes-1.md#idnamespaceassociationinputreferenceproperties) | yes |  | The input reference properties for the ID namespace association. |
| `idMappingConfig` | [IdMappingConfig](shapes-1.md#idmappingconfig) | no |  | The configuration settings for the ID mapping table. |

### IdNamespaceAssociationInputReferenceConfig

- Kind: structure
- Provides the information for the ID namespace association input reference configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputReferenceArn` | string | yes | length ..256; pattern `^arn:aws:entityresolution:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:idnamespace/[\d\w-]+$` | The Amazon Resource Name (ARN) of the Entity Resolution resource that is being associated to the collaboration. Valid resource ARNs are from the ID namespaces that you own. |
| `manageResourcePolicies` | boolean | yes |  | When `TRUE`, Clean Rooms manages permissions for the ID namespace association resource.<br>When `FALSE`, the resource owner manages permissions for the ID namespace association resource. |

### IdNamespaceAssociationInputReferenceProperties

- Kind: structure
- Provides the information for the ID namespace association input reference properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceType` | [IdNamespaceType](shapes-1.md#idnamespacetype) | yes |  | The ID namespace type for this ID namespace association. |
| `idMappingWorkflowsSupported` | list<document> | yes |  | Defines how ID mapping workflows are supported for this ID namespace association. |

### IdNamespaceAssociationInputReferencePropertiesSummary

- Kind: structure
- Detailed information about the ID namespace association input reference properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceType` | [IdNamespaceType](shapes-1.md#idnamespacetype) | yes |  | The ID namespace type for this ID namespace association. |

### IdNamespaceAssociationSummary

- Kind: structure
- Detailed information about the ID namespace association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership resource for this ID namespace association. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership resource for this ID namespace association. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this ID namespace association. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this ID namespace association. |
| `createTime` | timestamp | yes |  | The time at which this ID namespace association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which this ID namespace association has been updated. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of this ID namespace association. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idnamespaceassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of this ID namespace association. |
| `inputReferenceConfig` | [IdNamespaceAssociationInputReferenceConfig](shapes-1.md#idnamespaceassociationinputreferenceconfig) | yes |  | The input reference configuration details for this ID namespace association. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ID namespace association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ID namespace association. |
| `inputReferenceProperties` | [IdNamespaceAssociationInputReferencePropertiesSummary](shapes-1.md#idnamespaceassociationinputreferencepropertiessummary) | yes |  | The input reference properties for this ID namespace association. |

### IdNamespaceType

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE` |  |
| `TARGET` |  |

### InheritedAdditionalAnalyses

- Kind: structure
- Contains the inherited additional analyses constraint and its sources from parent tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | yes |  | The effective additional analyses setting inherited from parent tables. |
| `sources` | list<[InheritedAdditionalAnalysesSource](shapes-1.md#inheritedadditionalanalysessource)> | yes |  | The list of parent tables that contribute to this inherited constraint. |

### InheritedAdditionalAnalysesSource

- Kind: structure
- Contains information about a parent table that contributes an additional analyses constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the parent table. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the parent table. |
| `type` | [BaseTableDependencyType](shapes-1.md#basetabledependencytype) | yes |  | The type of the parent table. |
| `value` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | yes |  | The additional analyses setting defined on the parent table. |
| `sourceAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member who owns the parent table. |

### InheritedAllowedAdditionalAnalyses

- Kind: structure
- Contains the inherited allowed additional analyses constraint and its sources from parent tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | list<string> | yes | length 0..25 | The effective list of allowed additional analyses inherited from parent tables. |
| `sources` | list<[InheritedAllowedAdditionalAnalysesSource](shapes-1.md#inheritedallowedadditionalanalysessource)> | yes |  | The list of parent tables that contribute to this inherited constraint. |

### InheritedAllowedAdditionalAnalysesSource

- Kind: structure
- Contains information about a parent table that contributes an allowed additional analyses constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the parent table. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the parent table. |
| `type` | [BaseTableDependencyType](shapes-1.md#basetabledependencytype) | yes |  | The type of the parent table. |
| `value` | list<string> | yes | length 0..25 | The allowed additional analyses defined on the parent table. |
| `sourceAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member who owns the parent table. |

### InheritedAllowedResultReceivers

- Kind: structure
- Contains the inherited allowed result receivers constraint and its sources from parent tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | list<string> | yes |  | The effective list of Amazon Web Services account IDs allowed to receive results, inherited from parent tables. |
| `sources` | list<[InheritedAllowedResultReceiversSource](shapes-1.md#inheritedallowedresultreceiverssource)> | yes |  | The list of parent tables that contribute to this inherited constraint. |

### InheritedAllowedResultReceiversSource

- Kind: structure
- Contains information about a parent table that contributes an allowed result receivers constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the parent table. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the parent table. |
| `type` | [BaseTableDependencyType](shapes-1.md#basetabledependencytype) | yes |  | The type of the parent table. |
| `value` | list<string> | yes |  | The allowed result receiver account IDs defined on the parent table. |
| `sourceAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member who owns the parent table. |

### InheritedDisallowedOutputColumns

- Kind: structure
- Contains the inherited disallowed output columns constraint and the column lineage tracing each column to its source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | list<string> | yes |  | The list of column names that are disallowed from appearing in query output, inherited from parent tables. |
| `columnLineage` | list<[ColumnLineageEntry](shapes-1.md#columnlineageentry)> | yes |  | The lineage information that traces each disallowed output column back to its source in a parent table. |

### IntermediateTableAnalysisRuleType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |

### IntermediateTableColumn

- Kind: structure
- Contains the name and type of a column in an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the column. |
| `type` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The data type of the column. |

### IntermediateTableDependency

- Kind: structure
- Contains information about a base table that an intermediate table depends on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the dependency table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the dependency table. |
| `type` | [BaseTableDependencyType](shapes-1.md#basetabledependencytype) | yes |  | The type of the dependency table. |
| `parentType` | [BaseTableParentType](shapes-1.md#basetableparenttype) | yes |  | The type of dependency, either direct or indirect. A direct dependency is a table explicitly referenced in the stored query. An indirect dependency is a table referenced through another intermediate table. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member who owns the dependency table. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
