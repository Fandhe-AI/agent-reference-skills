---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json
---

# AWS Clean Rooms Service data types (cleanrooms) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cleanrooms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json#L15715-L15725 (shape `LogExportAnalysisType`, lines 15715-15725 of the model file, verbatim):

```json
    "com.amazonaws.cleanrooms#LogExportAnalysisType": {
      "type": "enum",
      "members": {
        "PROTECTED_QUERY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PROTECTED_QUERY"
          }
        }
      }
    },
```

## Options / Props

### AggregationThreshold

- Kind: structure
- Specifies the minimum number of distinct identities that each query output group must represent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityColumns` | list<string> | yes | length 1..1 | The identity column, such as `user_id`, whose distinct values Clean Rooms counts to enforce minimum aggregation thresholds. Currently, you can specify only one column, and its data type must be string, varchar, or char. |
| `minimumIdentityCount` | integer | yes | range 2..100000 | The minimum number of distinct identities that each query output group must represent. This threshold applies to all output columns in the table. To override this threshold for a specific column, use `outputColumnThresholds`. |
| `type` | [AggregationThresholdType](shapes-1.md#aggregationthresholdtype) | yes |  | The type of aggregation that the threshold enforces. Currently, the only supported value is `COUNT_DISTINCT`, which counts the distinct values in the identity column. |
| `outputColumnThresholds` | list<[OutputColumnThreshold](shapes-2.md#outputcolumnthreshold)> | no |  | The per-column overrides of `minimumIdentityCount`. An output column without an override uses `minimumIdentityCount`. |
| `allowedAggregateExpressionType` | [AllowedAggregateExpressionType](shapes-1.md#allowedaggregateexpressiontype) | yes |  | Specifies whether a query can aggregate a transformed column. This applies to the arguments of both aggregate and window functions. Valid values are:<br>`COLUMNS_ONLY` – A query can aggregate only a direct column reference, such as `SUM(amount)`, or a constant. Clean Rooms rejects a query that transforms a column and then aggregates it, such as `SUM(amount * 2)` or `SUM(ROUND(amount))`.<br>`ANY_EXPRESSION` – A query can aggregate any expression. This includes arithmetic, such as `SUM(price * quantity)`; a cast, such as `SUM(CAST(amount AS DECIMAL))`; a nested function call, such as `SUM(COALESCE(amount, 0))`; and a conditional, such as `SUM(CASE WHEN region = 'EU' THEN amount ELSE 0 END)`. |

### AnalysisLogExport

- Kind: structure
- An export of the redacted Apache Spark logs for a protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisLogExportId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the analysis log export. |
| `analysisId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the protected query that the analysis logs were exported for. |
| `analysisType` | [LogExportAnalysisType](shapes-2.md#logexportanalysistype) | yes |  | The type of analysis that the logs were exported for. Currently, only `PROTECTED_QUERY` is supported. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that the analysis log export belongs to. |
| `status` | [AnalysisLogExportStatus](shapes-1.md#analysislogexportstatus) | yes |  | The status of the analysis log export. Possible values are:<br>- `IN_PROGRESS` – The export is currently running.<br>- `SUCCESS` – The export completed successfully.<br>- `FAILED` – The export failed. See the `error` field for details. |
| `resultConfiguration` | [AnalysisLogExportResultConfiguration](shapes-1.md#analysislogexportresultconfiguration) | yes |  | Contains the details needed to write the exported analysis logs. |
| `createTime` | timestamp | yes |  | The time the analysis log export was created. |
| `updateTime` | timestamp | yes |  | The time the analysis log export was last updated. |
| `error` | [AnalysisLogExportError](shapes-1.md#analysislogexporterror) | no |  | The analysis log export error. This is present only when the export `status` is `FAILED`. |

### AnalysisLogExportSummary

- Kind: structure
- A summary of an analysis log export, including its identifier, status, analysis type, and creation time. Returned by `ListAnalysisLogExports`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisLogExportId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the analysis log export. |
| `analysisId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the protected query that the analysis logs were exported for. |
| `analysisType` | [LogExportAnalysisType](shapes-2.md#logexportanalysistype) | yes |  | The type of analysis that the logs were exported for. Currently, only `PROTECTED_QUERY` is supported. |
| `status` | [AnalysisLogExportStatus](shapes-1.md#analysislogexportstatus) | yes |  | The status of the analysis log export. Possible values are:<br>- `IN_PROGRESS` – The export is currently running.<br>- `SUCCESS` – The export completed successfully.<br>- `FAILED` – The export failed. |
| `createTime` | timestamp | yes |  | The time the analysis log export was created. |

### AnalysisParameter

- Kind: structure
- Optional. The member who can query can provide this placeholder for a literal data value in an analysis template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9a-zA-Z_]+$` | The name of the parameter. The name must use only alphanumeric or underscore (\_) characters. |
| `type` | [ParameterType](shapes-2.md#parametertype) | yes |  | The type of parameter. |
| `defaultValue` | string | no | length 0..1000 | Optional. The default value that is applied in the analysis template. The member who can query can override this value in the query editor. |

### AnalysisRule

- Kind: structure
- A specification about how data from the configured table can be used in a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the associated collaboration. |
| `type` | [AnalysisRuleType](shapes-1.md#analysisruletype) | yes |  | The type of analysis rule. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name for the analysis rule. |
| `createTime` | timestamp | yes |  | The time the analysis rule was created. |
| `updateTime` | timestamp | yes |  | The time the analysis rule was last updated. |
| `policy` | [AnalysisRulePolicy](shapes-2.md#analysisrulepolicy) | yes |  | A policy that describes the associated data usage limitations. |
| `collaborationPolicy` | [ConfiguredTableAssociationAnalysisRulePolicy](shapes-1.md#configuredtableassociationanalysisrulepolicy) | no |  |  |
| `consolidatedPolicy` | [ConsolidatedPolicy](shapes-2.md#consolidatedpolicy) | no |  | The consolidated policy for the analysis rule. |

### AnalysisRuleCustom

- Kind: structure
- A type of analysis rule that enables the table owner to approve custom SQL queries on their configured tables. It supports differential privacy, minimum aggregation thresholds, and comparison controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedAnalyses` | list<string> | yes | length 0.. | The ARN of the analysis templates that are allowed by the custom analysis rule. |
| `allowedAnalysisProviders` | list<string> | no | length 0.. | The IDs of the Amazon Web Services accounts that are allowed to query by the custom analysis rule. Required when `allowedAnalyses` is `ANY_QUERY`. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the direct query. |
| `disallowedOutputColumns` | list<string> | no |  | A list of columns that aren't allowed to be shown in the query output. |
| `differentialPrivacy` | [DifferentialPrivacyConfiguration](shapes-1.md#differentialprivacyconfiguration) | no |  | The differential privacy configuration. |
| `aggregationThresholds` | list<[AggregationThreshold](shapes-2.md#aggregationthreshold)> | no | length 1..1 | The aggregation thresholds that each query output group must satisfy. Clean Rooms filters out any group that represents fewer than the specified number of distinct identities. You can specify at most one threshold. You can't use aggregation thresholds with differential privacy, or when `allowedAnalyses` allows only jobs. |
| `comparisonControls` | [ComparisonControls](shapes-1.md#comparisoncontrols) | no |  | The controls that restrict how a query can compare the columns in the configured table. You can't use comparison controls with differential privacy, or when `allowedAnalyses` allows only jobs. |
| `allowedResultReceivers` | list<string> | no |  | The list of Amazon Web Services account IDs that are allowed to receive results from queries run on the configured table. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The list of allowed additional analyses for the custom analysis rule. |

### AnalysisRuleIdMappingTable

- Kind: structure
- Defines details for the analysis rule ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `joinColumns` | list<string> | yes | length 2..2 | The columns that query runners are allowed to use in an INNER JOIN statement. |
| `queryConstraints` | list<[QueryConstraint](shapes-2.md#queryconstraint)> | yes | length ..1 | The query constraints of the analysis rule ID mapping table. |
| `dimensionColumns` | list<string> | no |  | The columns that query runners are allowed to select, group by, or filter by. |

### AnalysisRulePolicy

- Kind: union
- Controls on the query specifications that can be run on configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [AnalysisRulePolicyV1](shapes-2.md#analysisrulepolicyv1) | no |  | Controls on the query specifications that can be run on configured table. |

### AnalysisRulePolicyV1

- Kind: union
- Controls on the query specifications that can be run on configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `list` | [AnalysisRuleList](shapes-1.md#analysisrulelist) | no |  | Analysis rule type that enables only list queries on a configured table. |
| `aggregation` | [AnalysisRuleAggregation](shapes-1.md#analysisruleaggregation) | no |  | Analysis rule type that enables only aggregation queries on a configured table. |
| `custom` | [AnalysisRuleCustom](shapes-2.md#analysisrulecustom) | no |  | Analysis rule type that enables custom SQL queries on a configured table. |
| `idMappingTable` | [AnalysisRuleIdMappingTable](shapes-2.md#analysisruleidmappingtable) | no |  | The ID mapping table. |

### AnalysisTemplateArtifact

- Kind: structure
- The analysis template artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [S3Location](shapes-2.md#s3location) | yes |  | The artifact location. |

### ChildResource

- Kind: structure
- Contains information about a child resource of a given resource in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the child resource. |
| `resourceType` | [ChildResourceType](shapes-1.md#childresourcetype) | yes |  | The type of the child resource. |
| `resourceName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the child resource. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member who owns the child resource. |
| `resourceStatus` | [ResourceStatus](shapes-2.md#resourcestatus) | no |  | The current status of the child resource. |

### CollaborationPrivacyBudgetSummary

- Kind: structure
- A summary of the collaboration privacy budgets. This summary includes the collaboration information, creation information, epsilon provided, and utility in terms of aggregations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration privacy budget. |
| `privacyBudgetTemplateId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration privacy budget template. |
| `privacyBudgetTemplateArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the collaboration privacy budget template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that includes this privacy budget. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that includes this privacy budget. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique identifier of the account that created this privacy budget. |
| `type` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | The type of privacy budget template. |
| `createTime` | timestamp | yes |  | The time at which the privacy budget was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the privacy budget was updated. |
| `budget` | [PrivacyBudget](shapes-2.md#privacybudget) | yes |  | The includes epsilon provided and utility in terms of aggregations. |

### CollaborationPrivacyBudgetTemplate

- Kind: structure
- An array that specifies the information for a collaboration's privacy budget template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration privacy budget template. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the collaboration privacy budget template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that includes this collaboration privacy budget template. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that includes this collaboration privacy budget template. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique identifier of the account that created this collaboration privacy budget template. |
| `createTime` | timestamp | yes |  | The time at which the collaboration privacy budget template was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the collaboration privacy budget template was updated. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | The type of privacy budget template. |
| `autoRefresh` | [PrivacyBudgetTemplateAutoRefresh](shapes-2.md#privacybudgettemplateautorefresh) | yes |  | How often the privacy budget refreshes.<br>Important:<br>If you plan to regularly bring new data into the collaboration, use `CALENDAR_MONTH` to automatically get a new privacy budget for the collaboration every calendar month. Choosing this option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queried across refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget refreshes. |
| `parameters` | [PrivacyBudgetTemplateParametersOutput](shapes-2.md#privacybudgettemplateparametersoutput) | yes |  | Specifies the epsilon and noise parameters for the privacy budget template. |

### CollaborationPrivacyBudgetTemplateSummary

- Kind: structure
- A summary of the collaboration's privacy budget template. This summary includes information about who created the privacy budget template and what collaborations it belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration privacy budget template. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the collaboration privacy budget template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this collaboration privacy budget template. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that contains this collaboration privacy budget template. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique identifier of the account that created this collaboration privacy budget template. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | The type of the privacy budget template. |
| `createTime` | timestamp | yes |  | The time at which the collaboration privacy budget template was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the collaboration privacy budget template was updated. |

### ConfiguredTableAnalysisRule

- Kind: structure
- A configured table analysis rule, which limits how data for this table can be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuredTableId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table. |
| `configuredTableArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtable/[\d\w-]+$` | The unique ARN for the configured table. |
| `policy` | [ConfiguredTableAnalysisRulePolicy](shapes-2.md#configuredtableanalysisrulepolicy) | yes |  | The policy that controls SQL query rules. |
| `type` | [ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype) | yes |  | The type of configured table analysis rule. |
| `createTime` | timestamp | yes |  | The time the configured table analysis rule was created. |
| `updateTime` | timestamp | yes |  | The time the configured table analysis rule was last updated. |

### ConfiguredTableAnalysisRulePolicy

- Kind: union
- Controls on the query specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [ConfiguredTableAnalysisRulePolicyV1](shapes-2.md#configuredtableanalysisrulepolicyv1) | no |  | Controls on the query specifications that can be run on a configured table. |

### ConfiguredTableAnalysisRulePolicyV1

- Kind: union
- Controls on the query specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `list` | [AnalysisRuleList](shapes-1.md#analysisrulelist) | no |  | Analysis rule type that enables only list queries on a configured table. |
| `aggregation` | [AnalysisRuleAggregation](shapes-1.md#analysisruleaggregation) | no |  | Analysis rule type that enables only aggregation queries on a configured table. |
| `custom` | [AnalysisRuleCustom](shapes-2.md#analysisrulecustom) | no |  |  |

### ConfiguredTableAssociation

- Kind: structure
- A configured table association links a configured table to a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtableassociation/[\d\w-]+/[\d\w-]+$` | The unique ARN for the configured table association. |
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table association. |
| `configuredTableId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table that the association refers to. |
| `configuredTableArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtable/[\d\w-]+$` | The unique ARN for the configured table that the association refers to. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership this configured table association belongs to. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership this configured table association belongs to. |
| `roleArn` | string | yes | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The service will assume this role to access catalog metadata and query the table. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the configured table association, in lowercase. The table is identified by this name when running protected queries against the underlying data. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the configured table association. |
| `analysisRuleTypes` | list<[ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype)> | no |  | The analysis rule types for the configured table association. |
| `createTime` | timestamp | yes |  | The time the configured table association was created. |
| `updateTime` | timestamp | yes |  | The time the configured table association was last updated. |
| `childResources` | list<[ChildResource](shapes-2.md#childresource)> | no |  | The child resources that depend on this configured table association. |

### ConsolidatedPolicy

- Kind: union
- Controls on the analysis specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [ConsolidatedPolicyV1](shapes-2.md#consolidatedpolicyv1) | no |  | The consolidated policy version 1. |

### ConsolidatedPolicyCustom

- Kind: structure
- Controls on the analysis specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedAnalyses` | list<string> | yes | length 0.. | The allowed analyses. |
| `allowedAnalysisProviders` | list<string> | no | length 0.. | The allowed analysis providers. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | Additional analyses for the consolidated policy. |
| `disallowedOutputColumns` | list<string> | no |  | Disallowed output columns |
| `differentialPrivacy` | [DifferentialPrivacyConfiguration](shapes-1.md#differentialprivacyconfiguration) | no |  |  |
| `aggregationThresholds` | list<[AggregationThreshold](shapes-2.md#aggregationthreshold)> | no | length 1..1 | The aggregation thresholds for the consolidated policy. |
| `comparisonControls` | [ComparisonControls](shapes-1.md#comparisoncontrols) | no |  | The comparison controls for the consolidated policy. |
| `allowedResultReceivers` | list<string> | no |  | The allowed result receivers. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The additional analyses allowed by the consolidated policy. |

### ConsolidatedPolicyV1

- Kind: union
- Controls on the analysis specifications that can be run on a configured table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `list` | [ConsolidatedPolicyList](shapes-1.md#consolidatedpolicylist) | no |  | The list of consolidated policies. |
| `aggregation` | [ConsolidatedPolicyAggregation](shapes-1.md#consolidatedpolicyaggregation) | no |  | The aggregation setting for the consolidated policy. |
| `custom` | [ConsolidatedPolicyCustom](shapes-2.md#consolidatedpolicycustom) | no |  | Custom policy |

### IdMappingTable

- Kind: structure
- Describes information about the ID mapping table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table. |
| `arn` | string | yes | length ..200; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/idmappingtable/[\d\w-]+$` | The Amazon Resource Name (ARN) of the ID mapping table. |
| `inputReferenceConfig` | [IdMappingTableInputReferenceConfig](shapes-1.md#idmappingtableinputreferenceconfig) | yes |  | The input reference configuration for the ID mapping table. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership resource for the ID mapping table. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership resource for the ID mapping table. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this ID mapping table. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains this ID mapping table. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ID mapping table. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the ID mapping table. |
| `createTime` | timestamp | yes |  | The time at which the ID mapping table was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the ID mapping table was updated. |
| `inputReferenceProperties` | [IdMappingTableInputReferenceProperties](shapes-1.md#idmappingtableinputreferenceproperties) | yes |  | The input reference properties for the ID mapping table. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services KMS key. |
| `childResources` | list<[ChildResource](shapes-2.md#childresource)> | no |  | The child resources that depend on this ID mapping table. |

### IntermediateTable

- Kind: structure
- Contains the details of an intermediate table in Clean Rooms. An intermediate table stores a query definition and its materialized results within a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/intermediatetable\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the intermediate table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the intermediate table. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the intermediate table. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership that contains the intermediate table. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains the intermediate table. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the intermediate table. |
| `childResources` | list<[ChildResource](shapes-2.md#childresource)> | no |  | The child resources that depend on this intermediate table. |
| `createTime` | timestamp | yes |  | The time the intermediate table was created. |
| `updateTime` | timestamp | yes |  | The time the intermediate table was last updated. |
| `status` | [IntermediateTableStatus](shapes-2.md#intermediatetablestatus) | yes |  | The current status of the intermediate table. |
| `statusReason` | string | no |  | The reason for the current status of the intermediate table. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the intermediate table data. |
| `populationAnalysisConfiguration` | [PopulationAnalysisConfiguration](shapes-2.md#populationanalysisconfiguration) | yes |  | The analysis configuration that defines the query used to populate the intermediate table. |
| `retentionInDays` | integer | no |  | The number of days that populated data is retained before expiring. |
| `tableDependencies` | list<[IntermediateTableDependency](shapes-1.md#intermediatetabledependency)> | no |  | The list of base tables that this intermediate table depends on. |
| `intermediateTableVersion` | [IntermediateTableActiveVersion](shapes-2.md#intermediatetableactiveversion) | no |  | The details of the currently active version of the intermediate table. |
| `analysisRuleTypes` | list<[IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype)> | no |  | The types of analysis rules associated with the intermediate table. |
| `schema` | [IntermediateTableSchema](shapes-2.md#intermediatetableschema) | no |  | The schema of the intermediate table, containing column definitions. Available after the table has been successfully populated. |

### IntermediateTableActiveVersion

- Kind: structure
- Contains the details of the currently active version of an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `versionId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the active version. |
| `analysisId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the protected query that created this version. |
| `analysisType` | [PopulateIntermediateTableAnalysisType](shapes-2.md#populateintermediatetableanalysistype) | yes |  | The type of analysis that created this version. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt this version's data. |
| `parameters` | map<string, string> | no | sensitive | The runtime parameters that were used when populating this version. |
| `inheritedConstraints` | [IntermediateTableInheritedConstraints](shapes-2.md#intermediatetableinheritedconstraints) | yes |  | The privacy constraints inherited from parent tables at the time this version was populated. |
| `expirationTime` | timestamp | no |  | The time when this version expires based on the retention period. |

### IntermediateTableAnalysisRule

- Kind: structure
- Contains the details of an analysis rule for an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intermediateTableIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table associated with this analysis rule. |
| `intermediateTableArn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/intermediatetable\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the intermediate table associated with this analysis rule. |
| `analysisRulePolicy` | [IntermediateTableAnalysisRulePolicy](shapes-2.md#intermediatetableanalysisrulepolicy) | yes |  | The policy of the analysis rule. |
| `analysisRuleType` | [IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype) | yes |  | The type of the analysis rule. |
| `createTime` | timestamp | yes |  | The time the analysis rule was created. |
| `updateTime` | timestamp | yes |  | The time the analysis rule was last updated. |

### IntermediateTableAnalysisRuleCustom

- Kind: structure
- Contains the custom analysis rule configuration for an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedAnalyses` | list<string> | no |  | The list of allowed analyses that can be performed on the intermediate table. |
| `additionalAnalyses` | [AdditionalAnalyses](shapes-1.md#additionalanalyses) | no |  | The setting that controls whether additional analyses are allowed on the intermediate table. |
| `allowedAdditionalAnalyses` | list<string> | no | length 0..25 | The list of allowed additional analyses for the intermediate table. |
| `allowedAnalysisProviders` | list<string> | no |  | The list of Amazon Web Services account IDs for the allowed analysis providers. |
| `allowedResultReceivers` | list<string> | no |  | The list of Amazon Web Services account IDs that are allowed to receive results from queries run on the intermediate table. |
| `differentialPrivacy` | [DifferentialPrivacyConfiguration](shapes-1.md#differentialprivacyconfiguration) | no |  |  |
| `disallowedOutputColumns` | list<string> | no |  | The list of columns that are not allowed in the query output. |
| `aggregationThresholds` | list<[AggregationThreshold](shapes-2.md#aggregationthreshold)> | no | length 1..1 | The aggregation thresholds that each query output group must satisfy. Clean Rooms filters out any group that represents fewer than the specified number of distinct identities. You can specify at most one threshold. You can't use aggregation thresholds with differential privacy, or when `allowedAnalyses` allows only jobs. |
| `comparisonControls` | [ComparisonControls](shapes-1.md#comparisoncontrols) | no |  | The controls that restrict how a query can compare the columns in the intermediate table. You can't use comparison controls with differential privacy, or when `allowedAnalyses` allows only jobs. |

### IntermediateTableAnalysisRulePolicy

- Kind: union
- Contains the policy for an intermediate table analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [IntermediateTableAnalysisRulePolicyV1](shapes-2.md#intermediatetableanalysisrulepolicyv1) | no |  | The version 1 policy for the analysis rule. |

### IntermediateTableAnalysisRulePolicyV1

- Kind: union
- Contains the version 1 policy for an intermediate table analysis rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `custom` | [IntermediateTableAnalysisRuleCustom](shapes-2.md#intermediatetableanalysisrulecustom) | no |  | The custom analysis rule policy. |

### IntermediateTableInheritedConstraints

- Kind: structure
- Contains the privacy constraints inherited from parent tables for an intermediate table version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `additionalAnalyses` | [InheritedAdditionalAnalyses](shapes-1.md#inheritedadditionalanalyses) | no |  | The inherited additional analyses constraint. |
| `allowedAdditionalAnalyses` | [InheritedAllowedAdditionalAnalyses](shapes-1.md#inheritedallowedadditionalanalyses) | no |  | The inherited allowed additional analyses constraint. |
| `allowedResultReceivers` | [InheritedAllowedResultReceivers](shapes-1.md#inheritedallowedresultreceivers) | no |  | The inherited allowed result receivers constraint. |
| `disallowedOutputColumns` | [InheritedDisallowedOutputColumns](shapes-1.md#inheriteddisallowedoutputcolumns) | no |  | The inherited disallowed output columns constraint. |

### IntermediateTableOutputConfiguration

- Kind: structure
- Contains the output configuration of an intermediate table when a protected query populates it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/intermediatetable\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the intermediate table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the intermediate table. |

### IntermediateTableSchema

- Kind: structure
- Contains the schema definition of an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columns` | list<[Column](shapes-1.md#column)> | yes |  | The list of columns in the intermediate table schema. |

### IntermediateTableSchemaTypeProperties

- Kind: structure
- Contains the schema type properties for an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intermediateTableId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table. |

### IntermediateTableStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `POPULATE_STARTED` |  |
| `POPULATE_SUCCESS` |  |
| `POPULATE_FAILED` |  |
| `DISALLOWED_BY_DATA_PROVIDER` |  |
| `BASE_TABLE_REMOVED` |  |
| `RETENTION_PERIOD_EXPIRED` |  |

### IntermediateTableSummary

- Kind: structure
- Contains summary information about an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table. |
| `arn` | string | yes | length ..256; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/intermediatetable\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the intermediate table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the intermediate table. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the intermediate table. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the membership that contains the intermediate table. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The Amazon Resource Name (ARN) of the collaboration that contains the intermediate table. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the intermediate table. |
| `createTime` | timestamp | yes |  | The time the intermediate table was created. |
| `updateTime` | timestamp | yes |  | The time the intermediate table was last updated. |
| `status` | [IntermediateTableStatus](shapes-2.md#intermediatetablestatus) | yes |  | The current status of the intermediate table. |
| `retentionInDays` | integer | no |  | The number of days that populated data is retained before expiring. |
| `analysisRuleTypes` | list<[IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype)> | no |  | The types of analysis rules associated with the intermediate table. |

### IntermediateTableVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `POPULATE_STARTED` |  |
| `POPULATE_SUCCESS` |  |
| `POPULATE_FAILED` |  |
| `RETENTION_PERIOD_EXPIRED` |  |

### IntermediateTableVersionSummary

- Kind: structure
- Contains summary information about a version of an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `versionId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the version. |
| `tableId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table that this version belongs to. |
| `createTime` | timestamp | yes |  | The time the version was created. |
| `analysisId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the protected query that created this version. |
| `status` | [IntermediateTableVersionStatus](shapes-2.md#intermediatetableversionstatus) | yes |  | The status of the version. |
| `analysisType` | [PopulateIntermediateTableAnalysisType](shapes-2.md#populateintermediatetableanalysistype) | yes |  | The type of analysis that created this version. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt this version's data. |
| `expirationTime` | timestamp | no |  | The time when this version expires based on the retention period. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error during processing of request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JobComputePaymentConfig

- Kind: structure
- An object representing the collaboration member's payment responsibilities set by the collaboration creator for query and job compute costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration creator has configured the collaboration member to pay for query and job compute costs (`TRUE`) or has not configured the collaboration member to pay for query and job compute costs (`FALSE`).<br>One or more members can be configured as payer candidates for query and job compute costs.<br>An error is returned if the collaboration creator sets a `FALSE` value for the member who can run queries and jobs. |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `BATCH` |  |
| `INCREMENTAL` |  |
| `DELETE_ONLY` |  |

### LogExportAnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `PROTECTED_QUERY` |  |

### MLMemberAbilities

- Kind: structure
- The ML member abilities for a collaboration member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customMLMemberAbilities` | list<[CustomMLMemberAbility](shapes-1.md#custommlmemberability)> | yes |  | The custom ML member abilities for a collaboration member. |

### MemberAbility

- Kind: enum

| Value | Description |
|---|---|
| `CAN_QUERY` |  |
| `CAN_RECEIVE_RESULTS` |  |
| `CAN_RUN_JOB` |  |
| `CAN_EXPORT_QUERY_ANALYSIS_LOG` |  |

### Membership

- Kind: structure
- The membership object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the membership. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the membership's associated collaboration. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership's collaboration. |
| `collaborationCreatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `collaborationCreatorDisplayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name of the collaboration creator. |
| `collaborationName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the membership's collaboration. |
| `createTime` | timestamp | yes |  | The time when the membership was created. |
| `updateTime` | timestamp | yes |  | The time the membership metadata was last updated. |
| `status` | string | yes |  | The status of the membership. |
| `memberAbilities` | list<[MemberAbility](shapes-2.md#memberability)> | yes |  | The abilities granted to the collaboration member. |
| `mlMemberAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | no |  | Specifies the ML member abilities that are granted to a collaboration member. |
| `queryLogStatus` | [MembershipQueryLogStatus](shapes-2.md#membershipquerylogstatus) | yes |  | An indicator as to whether query logging has been enabled or disabled for the membership.<br>When `ENABLED`, Clean Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `jobLogStatus` | [MembershipJobLogStatus](shapes-2.md#membershipjoblogstatus) | no |  | An indicator as to whether job logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `defaultResultConfiguration` | [MembershipProtectedQueryResultConfiguration](shapes-2.md#membershipprotectedqueryresultconfiguration) | no |  | The default protected query result configuration as specified by the member who can receive results. |
| `defaultJobResultConfiguration` | [MembershipProtectedJobResultConfiguration](shapes-2.md#membershipprotectedjobresultconfiguration) | no |  | The default job result configuration for the membership. |
| `paymentConfiguration` | [MembershipPaymentConfiguration](shapes-2.md#membershippaymentconfiguration) | yes |  | The payment responsibilities accepted by the collaboration member. |
| `isMetricsEnabled` | boolean | no |  | An indicator as to whether Amazon CloudWatch metrics are enabled for the membership.<br>When `true`, metrics about query execution are collected in Amazon CloudWatch. |

### MembershipJobComputePaymentConfig

- Kind: structure
- An object representing the payment responsibilities accepted by the collaboration member for query and job compute costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration member has accepted to pay for job compute costs (`TRUE`) or has not accepted to pay for query and job compute costs (`FALSE`).<br>There can be one or more members who are designated as payer candidates for queries and jobs.<br>An error message is returned for the following reasons:<br>- If you set the value to `FALSE` but you are responsible to pay for query and job compute costs.<br>- If you set the value to `TRUE` but you are not responsible to pay for query and job compute costs. |

### MembershipJobLogStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### MembershipMLPaymentConfig

- Kind: structure
- An object representing the collaboration member's machine learning payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelTraining` | [MembershipModelTrainingPaymentConfig](shapes-2.md#membershipmodeltrainingpaymentconfig) | no |  | The payment responsibilities accepted by the member for model training. |
| `modelInference` | [MembershipModelInferencePaymentConfig](shapes-2.md#membershipmodelinferencepaymentconfig) | no |  | The payment responsibilities accepted by the member for model inference. |
| `syntheticDataGeneration` | [MembershipSyntheticDataGenerationPaymentConfig](shapes-2.md#membershipsyntheticdatagenerationpaymentconfig) | no |  | The payment configuration for synthetic data generation for this machine learning membership. |

### MembershipModelInferencePaymentConfig

- Kind: structure
- An object representing the collaboration member's model inference payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration member has accepted to pay for model inference costs (`TRUE`) or has not accepted to pay for model inference costs (`FALSE`).<br>If the collaboration creator has not specified anyone to pay for model inference costs, then the member who can query is the default payer.<br>An error message is returned for the following reasons:<br>- If you set the value to `FALSE` but you are responsible to pay for model inference costs.<br>- If you set the value to `TRUE` but you are not responsible to pay for model inference costs. |

### MembershipModelTrainingPaymentConfig

- Kind: structure
- An object representing the collaboration member's model training payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration member has accepted to pay for model training costs (`TRUE`) or has not accepted to pay for model training costs (`FALSE`).<br>If the collaboration creator has not specified anyone to pay for model training costs, then the member who can query is the default payer.<br>An error message is returned for the following reasons:<br>- If you set the value to `FALSE` but you are responsible to pay for model training costs.<br>- If you set the value to `TRUE` but you are not responsible to pay for model training costs. |

### MembershipPaymentConfiguration

- Kind: structure
- An object representing the payment responsibilities accepted by the collaboration member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryCompute` | [MembershipQueryComputePaymentConfig](shapes-2.md#membershipquerycomputepaymentconfig) | yes |  | The payment responsibilities accepted by the collaboration member for query compute costs. |
| `machineLearning` | [MembershipMLPaymentConfig](shapes-2.md#membershipmlpaymentconfig) | no |  | The payment responsibilities accepted by the collaboration member for machine learning costs. |
| `jobCompute` | [MembershipJobComputePaymentConfig](shapes-2.md#membershipjobcomputepaymentconfig) | no |  | The payment responsibilities accepted by the collaboration member for job compute costs. |

### MembershipProtectedJobOutputConfiguration

- Kind: union
- Contains configurations for protected job results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedJobS3OutputConfigurationInput](shapes-2.md#protectedjobs3outputconfigurationinput) | no |  | Contains the configuration to write the job results to S3. |

### MembershipProtectedJobResultConfiguration

- Kind: structure
- Contains configurations for protected job results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [MembershipProtectedJobOutputConfiguration](shapes-2.md#membershipprotectedjoboutputconfiguration) | yes |  | The output configuration for a protected job result. |
| `roleArn` | string | yes | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The unique ARN for an IAM role that is used by Clean Rooms to write protected job results to the result location, given by the member who can receive results. |

### MembershipProtectedQueryOutputConfiguration

- Kind: union
- Contains configurations for protected query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedQueryS3OutputConfiguration](shapes-2.md#protectedquerys3outputconfiguration) | no |  |  |

### MembershipProtectedQueryResultConfiguration

- Kind: structure
- Contains configurations for protected query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [MembershipProtectedQueryOutputConfiguration](shapes-2.md#membershipprotectedqueryoutputconfiguration) | yes |  | Configuration for protected query results. |
| `roleArn` | string | no | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The unique ARN for an IAM role that is used by Clean Rooms to write protected query results to the result location, given by the member who can receive results. |

### MembershipQueryComputePaymentConfig

- Kind: structure
- An object representing the payment responsibilities accepted by the collaboration member for query compute costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration member has accepted to pay for query compute costs (`TRUE`) or has not accepted to pay for query compute costs (`FALSE`).<br>If the collaboration creator has not specified anyone to pay for query compute costs, then the member who can query is the default payer.<br>An error message is returned for the following reasons:<br>- If you set the value to `FALSE` but you are responsible to pay for query compute costs.<br>- If you set the value to `TRUE` but you are not responsible to pay for query compute costs. |

### MembershipQueryLogStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### MembershipSummary

- Kind: structure
- The membership object listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership's collaboration. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the membership's associated collaboration. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership's collaboration. |
| `collaborationCreatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier of the Amazon Web Services principal that created the collaboration. Currently only supports Amazon Web Services account ID. |
| `collaborationCreatorDisplayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name of the collaboration creator. |
| `collaborationName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name for the membership's collaboration. |
| `createTime` | timestamp | yes |  | The time when the membership was created. |
| `updateTime` | timestamp | yes |  | The time the membership metadata was last updated. |
| `status` | string | yes |  | The status of the membership. |
| `memberAbilities` | list<[MemberAbility](shapes-2.md#memberability)> | yes |  | The abilities granted to the collaboration member. |
| `mlMemberAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | no |  | Provides a summary of the ML abilities for the collaboration member. |
| `paymentConfiguration` | [MembershipPaymentConfiguration](shapes-2.md#membershippaymentconfiguration) | yes |  | The payment responsibilities accepted by the collaboration member. |

### MembershipSyntheticDataGenerationPaymentConfig

- Kind: structure
- Configuration for payment for synthetic data generation in a membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates if this membership is responsible for paying for synthetic data generation. |

### ModelInferencePaymentConfig

- Kind: structure
- An object representing the collaboration member's model inference payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration creator has configured the collaboration member to pay for model inference costs (`TRUE`) or has not configured the collaboration member to pay for model inference costs (`FALSE`).<br>One or more members can be configured as payer candidates for model inference costs.<br>If the collaboration creator hasn't specified anyone as the member paying for model inference costs, then the member who can query is the default payer. |

### ModelTrainingPaymentConfig

- Kind: structure
- An object representing the collaboration member's model training payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration creator has configured the collaboration member to pay for model training costs (`TRUE`) or has not configured the collaboration member to pay for model training costs (`FALSE`).<br>One or more members can be configured as payer candidates for model training costs.<br>If the collaboration creator hasn't specified anyone as the member paying for model training costs, then the member who can query is the default payer. |

### OutputColumnThreshold

- Kind: structure
- Specifies the minimum number of distinct identities for an individual output column. This value overrides the table-wide `minimumIdentityCount` that you set in `AggregationThreshold`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputColumnName` | string | yes | length 1..127; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The name of the output column that the override applies to. You can specify each column only once. |
| `minimumIdentityCount` | integer | yes | range 0..100000 | The minimum number of distinct identities that each query output group must represent for this column. Specify 0 to exempt the column from the threshold, or a value of 2 or greater to enforce a threshold. |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `SMALLINT` |  |
| `INTEGER` |  |
| `BIGINT` |  |
| `DECIMAL` |  |
| `REAL` |  |
| `DOUBLE_PRECISION` |  |
| `BOOLEAN` |  |
| `CHAR` |  |
| `VARCHAR` |  |
| `DATE` |  |
| `TIMESTAMP` |  |
| `TIMESTAMPTZ` |  |
| `TIME` |  |
| `TIMETZ` |  |
| `VARBYTE` |  |
| `BINARY` |  |
| `BYTE` |  |
| `CHARACTER` |  |
| `DOUBLE` |  |
| `FLOAT` |  |
| `INT` |  |
| `LONG` |  |
| `NUMERIC` |  |
| `SHORT` |  |
| `STRING` |  |
| `TIMESTAMP_LTZ` |  |
| `TIMESTAMP_NTZ` |  |
| `TINYINT` |  |

### PopulateIntermediateTableAnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `QUERY` |  |
| `JOB` |  |

### PopulationAnalysisConfiguration

- Kind: union
- Contains the configuration that defines the analysis used to populate an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sqlParameters` | [PopulationAnalysisSqlParameters](shapes-2.md#populationanalysissqlparameters) | no | sensitive | The SQL parameters for the population analysis, including the query string or analysis template ARN. |
| `jobParameters` | [PopulationAnalysisJobParameters](shapes-2.md#populationanalysisjobparameters) | no |  | Specifies the PySpark job parameters for the population analysis. Use `jobParameters` instead of `sqlParameters` when you populate the intermediate table with results from a PySpark job. |

### PopulationAnalysisJobParameters

- Kind: structure
- Contains the PySpark job parameters used to populate an intermediate table, including the ARN of the analysis template that defines the job. Use these parameters instead of SQL parameters when the analysis you use to populate the intermediate table is a PySpark analysis template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisTemplateArn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | Specifies the ARN of the PySpark analysis template that populates the intermediate table. Provide this ARN in `jobParameters` when you populate the intermediate table with results from a PySpark job. |

### PopulationAnalysisSqlParameters

- Kind: structure
- Contains the SQL parameters used to populate an intermediate table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryString` | string | no | length ..500000 | The SQL query string used to populate the intermediate table. |
| `analysisTemplateArn` | string | no | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template to use for populating the intermediate table. |

### PreviewPrivacyImpactParametersInput

- Kind: union
- Specifies the updated epsilon and noise parameters to preview. The preview allows you to see how the maximum number of each type of aggregation function would change with the new parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyPreviewParametersInput](shapes-1.md#differentialprivacypreviewparametersinput) | no |  | An array that specifies the epsilon and noise parameters. |

### PrivacyBudget

- Kind: union
- The epsilon parameter value and number of each aggregation function that you can perform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyPrivacyBudget](shapes-1.md#differentialprivacyprivacybudget) | no |  | An object that specifies the epsilon parameter and the utility in terms of total aggregations, as well as the remaining aggregations available. |
| `accessBudget` | [AccessBudget](shapes-1.md#accessbudget) | no |  | Access budget information associated with this privacy budget. |

### PrivacyBudgetSummary

- Kind: structure
- An array that summaries the specified privacy budget. This summary includes collaboration information, creation information, membership information, and privacy budget information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the privacy budget. |
| `privacyBudgetTemplateId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the privacy budget template. |
| `privacyBudgetTemplateArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the privacy budget template. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the member who created the privacy budget summary. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains this privacy budget. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that contains this privacy budget. |
| `type` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | Specifies the type of the privacy budget. |
| `createTime` | timestamp | yes |  | The time at which the privacy budget was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the privacy budget was updated. |
| `budget` | [PrivacyBudget](shapes-2.md#privacybudget) | yes |  | The provided privacy budget. |

### PrivacyBudgetTemplate

- Kind: structure
- An object that defines the privacy budget template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the privacy budget template. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the privacy budget template. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the member who created the privacy budget template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the collaboration that contains this privacy budget template. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that contains this privacy budget template. |
| `createTime` | timestamp | yes |  | The time at which the privacy budget template was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the privacy budget template was updated. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | Specifies the type of the privacy budget template. |
| `autoRefresh` | [PrivacyBudgetTemplateAutoRefresh](shapes-2.md#privacybudgettemplateautorefresh) | yes |  | How often the privacy budget refreshes.<br>Important:<br>If you plan to regularly bring new data into the collaboration, use `CALENDAR_MONTH` to automatically get a new privacy budget for the collaboration every calendar month. Choosing this option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queried across refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget refreshes. |
| `parameters` | [PrivacyBudgetTemplateParametersOutput](shapes-2.md#privacybudgettemplateparametersoutput) | yes |  | Specifies the epsilon and noise parameters for the privacy budget template. |

### PrivacyBudgetTemplateAutoRefresh

- Kind: enum

| Value | Description |
|---|---|
| `CALENDAR_MONTH` |  |
| `NONE` |  |

### PrivacyBudgetTemplateParametersInput

- Kind: union
- The epsilon and noise parameters that you want to use for the privacy budget template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyTemplateParametersInput](shapes-1.md#differentialprivacytemplateparametersinput) | no |  | An object that specifies the epsilon and noise parameters. |
| `accessBudget` | [AccessBudgetsPrivacyTemplateParametersInput](shapes-1.md#accessbudgetsprivacytemplateparametersinput) | no |  | Access budget configuration for the privacy budget template input, enabling integration with access budget functionality. |

### PrivacyBudgetTemplateParametersOutput

- Kind: union
- The epsilon and noise parameters that were used in the privacy budget template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyTemplateParametersOutput](shapes-1.md#differentialprivacytemplateparametersoutput) | no |  | The epsilon and noise parameters. |
| `accessBudget` | [AccessBudgetsPrivacyTemplateParametersOutput](shapes-1.md#accessbudgetsprivacytemplateparametersoutput) | no |  | Access budget configuration returned from the privacy budget template, containing the configured access budget settings. |

### PrivacyBudgetTemplateSummary

- Kind: structure
- A summary of the privacy budget template. The summary includes membership information, collaboration information, and creation information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the privacy budget template. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:privacybudgettemplate/[\d\w-]+$` | The ARN of the privacy budget template. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the member who created the privacy budget template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the collaboration that contains this privacy budget template. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The ARN of the collaboration that contains this privacy budget template. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | yes |  | The type of the privacy budget template. |
| `createTime` | timestamp | yes |  | The time at which the privacy budget template was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the privacy budget template was updated. |

### PrivacyBudgetTemplateUpdateParameters

- Kind: union
- The epsilon and noise parameters that you want to update in the privacy budget template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyTemplateUpdateParameters](shapes-1.md#differentialprivacytemplateupdateparameters) | no |  | An object that specifies the new values for the epsilon and noise parameters. |
| `accessBudget` | [AccessBudgetsPrivacyTemplateUpdateParameters](shapes-1.md#accessbudgetsprivacytemplateupdateparameters) | no |  | The new access budget configuration that completely replaces the existing access budget settings in the privacy budget template. |

### PrivacyBudgetType

- Kind: enum

| Value | Description |
|---|---|
| `DIFFERENTIAL_PRIVACY` |  |
| `ACCESS_BUDGET` |  |

### PrivacyImpact

- Kind: union
- Provides an estimate of the number of aggregation functions that the member who can query can run given the epsilon and noise parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `differentialPrivacy` | [DifferentialPrivacyPrivacyImpact](shapes-1.md#differentialprivacyprivacyimpact) | no |  | An object that lists the number and type of aggregation functions you can perform. |

### ProtectedJobAnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_ANALYSIS` |  |

### ProtectedJobConfigurationDetails

- Kind: union
- The protected job configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directAnalysisConfigurationDetails` | [ProtectedJobDirectAnalysisConfigurationDetails](shapes-2.md#protectedjobdirectanalysisconfigurationdetails) | no |  | The details needed to configure the direct analysis. |

### ProtectedJobDirectAnalysisConfigurationDetails

- Kind: structure
- The protected job direct analysis configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `receiverAccountIds` | list<string> | no |  | The receiver account IDs. |

### ProtectedJobError

- Kind: structure
- Details of the error that caused the protected job to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of why the protected job failed. |
| `code` | string | yes |  | A code that identifies the category of the failure. Valid values are:<br>- `MALFORMED_SCRIPT` – The job script or its execution environment is not valid (code, imports, entry point, virtual environment, or dependencies).<br>- `RESOURCE_NOT_FOUND` – A referenced resource doesn't exist.<br>- `INVALID_RESOURCE` – A referenced resource exists, but you can't use it because its configuration, state, or data is not valid.<br>- `RESOURCE_ACCESS_DENIED` – A required permission is missing for a data source or resource.<br>- `INSUFFICIENT_COMPUTE` – The job exceeded the available compute (memory, disk, or time).<br>- `TRANSIENT_ERROR` – A temporary condition caused the failure, such as throttling or a network interruption.<br>- `INTERNAL_ERROR` – Clean Rooms encountered an unexpected error. If the error persists, contact AWS Support.<br>- `UNKNOWN_ERROR` – The failure couldn't be classified.<br>For more information about error codes, see [https://docs.aws.amazon.com/clean-rooms/latest/userguide/error-codes.html](https://docs.aws.amazon.com/clean-rooms/latest/userguide/error-codes.html) in the Clean Rooms User Guide. |
| `retry` | [RetryInfo](shapes-2.md#retryinfo) | no |  | Contains information about whether running the same protected job again might succeed. |

### ProtectedJobMemberOutputConfigurationInput

- Kind: structure
- The protected job member output configuration input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The account ID. |

### ProtectedJobMemberOutputConfigurationOutput

- Kind: structure
- The protected job member output configuration output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The account ID. |

### ProtectedJobOutput

- Kind: union
- Contains details about the protected job output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedJobS3Output](shapes-2.md#protectedjobs3output) | no |  | If present, the output for a protected job with an `S3` output type. |
| `memberList` | list<[ProtectedJobSingleMemberOutput](shapes-2.md#protectedjobsinglememberoutput)> | no |  | The list of member Amazon Web Services account(s) that received the results of the job. |

### ProtectedJobOutputConfigurationInput

- Kind: union
- The protected job output configuration input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `member` | [ProtectedJobMemberOutputConfigurationInput](shapes-2.md#protectedjobmemberoutputconfigurationinput) | no |  | The member of the protected job output configuration input. |

### ProtectedJobOutputConfigurationOutput

- Kind: union
- The protected job output configuration output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedJobS3OutputConfigurationOutput](shapes-2.md#protectedjobs3outputconfigurationoutput) | no |  | If present, the output for a protected job with an `S3` output type. |
| `member` | [ProtectedJobMemberOutputConfigurationOutput](shapes-2.md#protectedjobmemberoutputconfigurationoutput) | no |  | The member output configuration for a protected job. |
| `intermediateTable` | [IntermediateTableOutputConfiguration](shapes-2.md#intermediatetableoutputconfiguration) | no |  | Specifies the intermediate table that the protected job populated, identified by its ID, Amazon Resource Name (ARN), and name. This field is present when the protected job was triggered by a `PopulateIntermediateTable` operation. |

### ProtectedJobParameters

- Kind: structure
- The parameters for the protected job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisTemplateArn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The ARN of the analysis template. |
| `parameters` | map<string, string> | no | sensitive | Runtime configuration values passed to the PySpark analysis script. Parameter names and types must match those defined in the analysis template. |

### ProtectedJobReceiverConfiguration

- Kind: structure
- The protected job receiver configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisType` | [ProtectedJobAnalysisType](shapes-2.md#protectedjobanalysistype) | yes |  | The analysis type for the protected job receiver configuration. |
| `configurationDetails` | [ProtectedJobConfigurationDetails](shapes-2.md#protectedjobconfigurationdetails) | no |  | The configuration details for the protected job receiver. |

### ProtectedJobResult

- Kind: structure
- Details about the job results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | [ProtectedJobOutput](shapes-2.md#protectedjoboutput) | yes |  | The output of the protected job. |

### ProtectedJobResultConfigurationInput

- Kind: structure
- The protected job result configuration input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [ProtectedJobOutputConfigurationInput](shapes-2.md#protectedjoboutputconfigurationinput) | yes |  | The output configuration for a protected job result. |

### ProtectedJobResultConfigurationOutput

- Kind: structure
- The output configuration for a protected job result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [ProtectedJobOutputConfigurationOutput](shapes-2.md#protectedjoboutputconfigurationoutput) | yes |  | The output configuration. |

### ProtectedJobS3Output

- Kind: structure
- Contains output information for protected jobs with an S3 output type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | string | yes |  | The S3 location for the protected job output. |

### ProtectedJobS3OutputConfigurationInput

- Kind: structure
- Contains input information for protected jobs with an S3 output type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultFormat` | [ResultFormat](shapes-2.md#resultformat) | no |  | The file format of the protected job results. If you don't specify a format, results are written as CSV. |
| `bucket` | string | yes | length 3..63; pattern `(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The S3 bucket for job output. |
| `keyPrefix` | string | no | length 0..512; pattern `^[\w!.=*/-]*$` | The S3 prefix to unload the protected job results. |

### ProtectedJobS3OutputConfigurationOutput

- Kind: structure
- The output configuration for a protected job's S3 output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The S3 bucket for job output. |
| `keyPrefix` | string | no | length 0..512; pattern `^[\w!.=*/-]*$` | The S3 prefix to unload the protected job results. |

### ProtectedJobSingleMemberOutput

- Kind: structure
- Details about the member who received the job result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member in the collaboration who can receive results from analyses. |

### ProtectedJobStatistics

- Kind: structure
- Contains statistics about the execution of the protected job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalDurationInMillis` | long | no |  | The duration of the protected job, from creation until job completion, in milliseconds. |
| `billedResourceUtilization` | [BilledJobResourceUtilization](shapes-1.md#billedjobresourceutilization) | no |  | The billed resource utilization for the protected job. |

### ProtectedJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `STARTED` |  |
| `CANCELLED` |  |
| `CANCELLING` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### ProtectedJobSummary

- Kind: structure
- The protected job summary for the objects listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the protected job. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership that initiated the protected job. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership that initiated the protected job. |
| `createTime` | timestamp | yes |  | The time the protected job was created. |
| `status` | [ProtectedJobStatus](shapes-2.md#protectedjobstatus) | yes |  | The status of the protected job. |
| `receiverConfigurations` | list<[ProtectedJobReceiverConfiguration](shapes-2.md#protectedjobreceiverconfiguration)> | yes | model default `[]` | The receiver configurations for the protected job. |
| `jobComputePayerAccountId` | string | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the job compute costs. |
| `intermediateTableConfiguration` | [IntermediateTableOutputConfiguration](shapes-2.md#intermediatetableoutputconfiguration) | no |  | The intermediate table that the protected job populated. This field is present when the protected job was triggered by a `PopulateIntermediateTable` operation. |

### ProtectedJobType

- Kind: enum

| Value | Description |
|---|---|
| `PYSPARK` |  |

### ProtectedJobWorkerComputeType

- Kind: enum

| Value | Description |
|---|---|
| `CR.1X` |  |
| `CR.4X` |  |
| `CR.8X` |  |

### ProtectedQueryDistributeOutput

- Kind: structure
- Contains the output information for a protected query with a distribute output configuration.<br>This output type allows query results to be distributed to multiple receivers, including S3 and collaboration members. It is only available for queries using the Spark analytics engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedQueryS3Output](shapes-2.md#protectedquerys3output) | no |  |  |
| `memberList` | list<[ProtectedQuerySingleMemberOutput](shapes-2.md#protectedquerysinglememberoutput)> | no |  | Contains the output results for each member location specified in the distribute output configuration. Each entry provides details about the result distribution to a specific collaboration member. |

### ProtectedQueryDistributeOutputConfiguration

- Kind: structure
- Specifies the configuration for distributing protected query results to multiple receivers, including S3 and collaboration members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `locations` | list<[ProtectedQueryDistributeOutputConfigurationLocation](shapes-2.md#protectedquerydistributeoutputconfigurationlocation)> | yes | length 1.. | A list of locations where you want to distribute the protected query results. Each location must specify either an S3 destination or a collaboration member destination.<br>Important:<br>You can't specify more than one S3 location.<br>You can't specify the query runner's account as a member location.<br>You must include either an S3 or member output configuration for each location, but not both. |

### ProtectedQueryDistributeOutputConfigurationLocation

- Kind: union
- Specifies where you'll distribute the results of your protected query. You must configure either an S3 destination or a collaboration member destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedQueryS3OutputConfiguration](shapes-2.md#protectedquerys3outputconfiguration) | no |  |  |
| `member` | [ProtectedQueryMemberOutputConfiguration](shapes-2.md#protectedquerymemberoutputconfiguration) | no |  |  |

### ProtectedQueryError

- Kind: structure
- Details of the error that caused the protected query to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of why the protected query failed. |
| `code` | string | yes |  | A code that identifies the category of the failure. Valid values are:<br>- `MALFORMED_QUERY` – The query is not valid (syntax, semantics, columns, or an unsupported operation).<br>- `RESOURCE_NOT_FOUND` – A referenced resource doesn't exist.<br>- `INVALID_RESOURCE` – A referenced resource exists, but you can't use it because its configuration, state, or data is not valid.<br>- `RESOURCE_ACCESS_DENIED` – A required permission is missing for a data source or resource.<br>- `INSUFFICIENT_COMPUTE` – The query exceeded the available compute (memory, disk, or time).<br>- `TRANSIENT_ERROR` – A temporary condition caused the failure, such as throttling or a network interruption.<br>- `INTERNAL_ERROR` – Clean Rooms encountered an unexpected error. If the error persists, contact AWS Support.<br>- `UNKNOWN_ERROR` – The failure couldn't be classified.<br>For more information about error codes, see [https://docs.aws.amazon.com/clean-rooms/latest/userguide/error-codes.html](https://docs.aws.amazon.com/clean-rooms/latest/userguide/error-codes.html) in the Clean Rooms User Guide. |
| `retry` | [RetryInfo](shapes-2.md#retryinfo) | no |  | Contains information about whether running the same protected query again might succeed. |

### ProtectedQueryMemberOutputConfiguration

- Kind: structure
- Contains configuration details for the protected query member output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The unique identifier for the account. |

### ProtectedQueryOutput

- Kind: union
- Contains details about the protected query output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedQueryS3Output](shapes-2.md#protectedquerys3output) | no |  | If present, the output for a protected query with an `S3` output type. |
| `memberList` | list<[ProtectedQuerySingleMemberOutput](shapes-2.md#protectedquerysinglememberoutput)> | no |  | The list of member Amazon Web Services account(s) that received the results of the query. |
| `distribute` | [ProtectedQueryDistributeOutput](shapes-2.md#protectedquerydistributeoutput) | no |  | Contains output information for protected queries that use a `distribute` output type. This output type lets you send query results to multiple locations - either to S3 or to collaboration members.<br>Note:<br>You can only use the `distribute` output type with the Spark analytics engine. |

### ProtectedQueryOutputConfiguration

- Kind: union
- Contains configuration details for protected query output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [ProtectedQueryS3OutputConfiguration](shapes-2.md#protectedquerys3outputconfiguration) | no |  | Required configuration for a protected query with an `s3` output type. |
| `member` | [ProtectedQueryMemberOutputConfiguration](shapes-2.md#protectedquerymemberoutputconfiguration) | no |  | Required configuration for a protected query with a `member` output type. |
| `distribute` | [ProtectedQueryDistributeOutputConfiguration](shapes-2.md#protectedquerydistributeoutputconfiguration) | no |  | Required configuration for a protected query with a `distribute` output type. |
| `intermediateTable` | [IntermediateTableOutputConfiguration](shapes-2.md#intermediatetableoutputconfiguration) | no |  | The intermediate table output configuration, present when the protected query was triggered by a populate operation. |

### ProtectedQueryResult

- Kind: structure
- Details about the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | [ProtectedQueryOutput](shapes-2.md#protectedqueryoutput) | yes |  | The output of the protected query. |

### ProtectedQueryResultConfiguration

- Kind: structure
- Contains configurations for protected query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputConfiguration` | [ProtectedQueryOutputConfiguration](shapes-2.md#protectedqueryoutputconfiguration) | yes |  | Configuration for protected query results. |

### ProtectedQueryS3Output

- Kind: structure
- Contains output information for protected queries with an S3 output type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | string | yes |  | The S3 location of the result. |

### ProtectedQueryS3OutputConfiguration

- Kind: structure
- Contains the configuration to write the query results to S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultFormat` | [ResultFormat](shapes-2.md#resultformat) | yes |  | Intended file format of the result. |
| `bucket` | string | yes | length 3..63; pattern `(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The S3 bucket to unload the protected query results. |
| `keyPrefix` | string | no | length 0..512; pattern `^[\w!.=*/-]*$` | The S3 prefix to unload the protected query results. |
| `singleFileOutput` | boolean | no |  | Indicates whether files should be output as a single file (`TRUE`) or output as multiple files (`FALSE`). This parameter is only supported for analyses with the Spark analytics engine. |

### ProtectedQuerySQLParameters

- Kind: structure
- The parameters for the SQL type Protected Query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryString` | string | no | length ..500000 | The query string to be submitted. |
| `analysisTemplateArn` | string | no | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) associated with the analysis template within a collaboration. |
| `parameters` | map<string, string> | no | sensitive | The protected query SQL parameters. |

### ProtectedQuerySingleMemberOutput

- Kind: structure
- Details about the member who received the query result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member in the collaboration who can receive results for the query. |

### ProtectedQueryStatistics

- Kind: structure
- Contains statistics about the execution of the protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalDurationInMillis` | long | no |  | The duration of the protected query, from creation until query completion, in milliseconds. |
| `billedResourceUtilization` | [BilledResourceUtilization](shapes-1.md#billedresourceutilization) | no |  | The billed resource utilization. |

### ProtectedQuerySummary

- Kind: structure
- The protected query summary for the objects listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the protected query. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership that initiated the protected query. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the membership that initiated the protected query. |
| `createTime` | timestamp | yes |  | The time the protected query was created. |
| `status` | string | yes |  | The status of the protected query. |
| `receiverConfigurations` | list<[ReceiverConfiguration](shapes-2.md#receiverconfiguration)> | yes | model default `[]` | The receiver configuration. |
| `queryComputePayerAccountId` | string | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the query compute costs. |
| `intermediateTableConfiguration` | [IntermediateTableOutputConfiguration](shapes-2.md#intermediatetableoutputconfiguration) | no |  | The intermediate table configuration, present when the protected query was triggered by a populate operation. |

### QueryComputePaymentConfig

- Kind: structure
- An object representing the collaboration member's payment responsibilities set by the collaboration creator for query compute costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates whether the collaboration creator has configured the collaboration member to pay for query compute costs (`TRUE`) or has not configured the collaboration member to pay for query compute costs (`FALSE`).<br>One or more members can be configured as payer candidates for query compute costs.<br>If the collaboration creator hasn't specified anyone as the member paying for query compute costs, then the member who can query is the default payer. |

### QueryConstraint

- Kind: union
- Provides any necessary query constraint information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requireOverlap` | [QueryConstraintRequireOverlap](shapes-2.md#queryconstraintrequireoverlap) | no |  | An array of column names that specifies which columns are required in the JOIN statement. |

### QueryConstraintRequireOverlap

- Kind: structure
- Provides the name of the columns that are required to overlap.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columns` | list<string> | no |  | The columns that are required to overlap. |

### ReceiverConfiguration

- Kind: structure
- The receiver configuration for a protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisType` | [AnalysisType](shapes-1.md#analysistype) | yes |  | The type of analysis for the protected query. The results of the query can be analyzed directly (`DIRECT_ANALYSIS`) or used as input into additional analyses (`ADDITIONAL_ANALYSIS`), such as a query that is a seed for a lookalike ML model. |
| `configurationDetails` | [ConfigurationDetails](shapes-1.md#configurationdetails) | no |  | The configuration details of the receiver configuration. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The Id of the missing resource. |
| `resourceType` | string | yes |  | The type of the missing resource. |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `POPULATE_STARTED` |  |
| `POPULATE_SUCCESS` |  |
| `POPULATE_FAILED` |  |
| `DISALLOWED_BY_DATA_PROVIDER` |  |
| `BASE_TABLE_REMOVED` |  |
| `RETENTION_PERIOD_EXPIRED` |  |

### ResultFormat

- Kind: enum
- File format of the returned data.

| Value | Description |
|---|---|
| `CSV` |  |
| `PARQUET` |  |

### RetryInfo

- Kind: structure
- Contains information about whether running a failed protected query or protected job again might succeed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryable` | boolean | no |  | Specifies whether running the same request again might succeed. `true` means that the failure was transient. `false` means that running the same request again is not expected to succeed. |

### S3Location

- Kind: structure
- The S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The bucket name. |
| `key` | string | yes | length 1..1024; pattern `^[a-zA-Z0-9!_.*'()-/]+$` | The object key. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
