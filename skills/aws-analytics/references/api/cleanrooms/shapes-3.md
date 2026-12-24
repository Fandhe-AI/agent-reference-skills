---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json
---

# AWS Clean Rooms Service data types (cleanrooms) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cleanrooms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json#L19482-L19492 (shape `SchemaConfiguration`, lines 19482-19492 of the model file, verbatim):

```json
    "com.amazonaws.cleanrooms#SchemaConfiguration": {
      "type": "enum",
      "members": {
        "DIFFERENTIAL_PRIVACY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DIFFERENTIAL_PRIVACY"
          }
        }
      }
    },
```

## Options / Props

### AnalysisSource

- Kind: union
- The structure that defines the body of the analysis template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 0..500000; sensitive | The query text. |
| `artifacts` | [AnalysisTemplateArtifacts](shapes-3.md#analysistemplateartifacts) | no |  | The artifacts of the analysis source. |

### AnalysisTemplate

- Kind: structure
- The analysis template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the analysis template. |
| `arn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the associated collaboration of the analysis template. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the analysis template’s associated collaboration. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of a member who created the analysis template. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The Amazon Resource Name (ARN) of the member who created the analysis template. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the analysis template. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis template. |
| `createTime` | timestamp | yes |  | The time that the analysis template was created. |
| `updateTime` | timestamp | yes |  | The time that the analysis template was last updated. |
| `schema` | [AnalysisSchema](shapes-1.md#analysisschema) | yes |  | The entire schema object. |
| `format` | [AnalysisFormat](shapes-1.md#analysisformat) | yes |  | The format of the analysis template. |
| `source` | [AnalysisSource](shapes-3.md#analysissource) | yes |  | The source of the analysis template. |
| `sourceMetadata` | [AnalysisSourceMetadata](shapes-1.md#analysissourcemetadata) | no |  | The source metadata for the analysis template. |
| `analysisParameters` | list<[AnalysisParameter](shapes-2.md#analysisparameter)> | no | length 0..50 | The parameters of the analysis template. |
| `validations` | list<[AnalysisTemplateValidationStatusDetail](shapes-1.md#analysistemplatevalidationstatusdetail)> | no |  | Information about the validations performed on the analysis template. |
| `errorMessageConfiguration` | [ErrorMessageConfiguration](shapes-1.md#errormessageconfiguration) | no |  | The configuration that specifies the level of detail in error messages returned by analyses using this template. When set to `DETAILED`, error messages include more information to help troubleshoot issues with PySpark jobs. Detailed error messages may expose underlying data, including sensitive information. Recommended for faster troubleshooting in development and testing environments. |
| `syntheticDataParameters` | [SyntheticDataParameters](shapes-3.md#syntheticdataparameters) | no |  | The parameters used to generate synthetic data for this analysis template. |

### AnalysisTemplateArtifacts

- Kind: structure
- The analysis template artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryPoint` | [AnalysisTemplateArtifact](shapes-2.md#analysistemplateartifact) | yes |  | The entry point for the analysis template artifacts. |
| `additionalArtifacts` | list<[AnalysisTemplateArtifact](shapes-2.md#analysistemplateartifact)> | no | length 1..1 | Additional artifacts for the analysis template. |
| `roleArn` | string | yes | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The role ARN for the analysis template artifacts. |

### Change

- Kind: structure
- Represents a single change within a collaboration change request, containing the change identifier and specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `specificationType` | [ChangeSpecificationType](shapes-1.md#changespecificationtype) | yes |  | The type of specification for this change. |
| `specification` | [ChangeSpecification](shapes-3.md#changespecification) | yes |  | The specification details for this change. |
| `types` | list<[ChangeType](shapes-1.md#changetype)> | yes | length 1.. | The list of change types that were applied. |

### ChangeInput

- Kind: structure
- Specifies a change to apply to a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `specificationType` | [ChangeSpecificationType](shapes-1.md#changespecificationtype) | yes |  | The type of specification for the change. Currently supports `MEMBER` for member-related changes. |
| `specification` | [ChangeSpecification](shapes-3.md#changespecification) | yes |  | The specification details for the change. The structure depends on the specification type. |

### ChangeSpecification

- Kind: union
- A union that contains the specification details for different types of changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `member` | [MemberChangeSpecification](shapes-3.md#memberchangespecification) | no |  | The member change specification when the change type is `MEMBER`. |
| `collaboration` | [CollaborationChangeSpecification](shapes-1.md#collaborationchangespecification) | no |  | The collaboration configuration changes being requested. Currently, this only supports modifying which change types are auto-approved for the collaboration. |

### Collaboration

- Kind: structure
- The multi-party data share environment. The collaboration contains metadata about its purpose and participants.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the collaboration. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the collaboration. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A human-readable identifier provided by the collaboration owner. Display names are not unique. |
| `description` | string | no | length 0..255; pattern `^(?!\s+$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the collaboration provided by the collaboration owner. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `creatorDisplayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A display name of the collaboration creator. |
| `createTime` | timestamp | yes |  | The time when the collaboration was created. |
| `updateTime` | timestamp | yes |  | The time the collaboration metadata was last updated. |
| `memberStatus` | string | yes |  | The status of a member in a collaboration. |
| `membershipId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for your membership within the collaboration. |
| `membershipArn` | string | no | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for your membership within the collaboration. |
| `dataEncryptionMetadata` | [DataEncryptionMetadata](shapes-1.md#dataencryptionmetadata) | no |  | The settings for client-side encryption for cryptographic computing. |
| `queryLogStatus` | [CollaborationQueryLogStatus](shapes-1.md#collaborationquerylogstatus) | yes |  | An indicator as to whether query logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `jobLogStatus` | [CollaborationJobLogStatus](shapes-1.md#collaborationjoblogstatus) | no |  | An indicator as to whether job logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `analyticsEngine` | [AnalyticsEngine](shapes-1.md#analyticsengine) | no |  | The analytics engine for the collaboration.<br>Note:<br>After July 16, 2025, the `CLEAN_ROOMS_SQL` parameter will no longer be available. |
| `autoApprovedChangeTypes` | list<[AutoApprovedChangeType](shapes-1.md#autoapprovedchangetype)> | no |  | The types of change requests that are automatically approved for this collaboration. |
| `allowedResultRegions` | list<[SupportedS3Region](shapes-3.md#supporteds3region)> | no |  | The Amazon Web Services Regions where collaboration query results can be stored. Returns the list of Region identifiers that were specified when the collaboration was created. This list is used to enforce regional storage policies and compliance requirements. |
| `isMetricsEnabled` | boolean | no |  | An indicator as to whether metrics are enabled for the collaboration.<br>When `true`, collaboration members can opt in to Amazon CloudWatch metrics for their membership queries. |

### CollaborationAnalysisTemplate

- Kind: structure
- The analysis template within a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the analysis template. |
| `arn` | string | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) of the analysis template. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the analysis template’s associated collaboration. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the analysis template. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis template. |
| `createTime` | timestamp | yes |  | The time that the analysis template within a collaboration was created. |
| `updateTime` | timestamp | yes |  | The time that the analysis template in the collaboration was last updated. |
| `schema` | [AnalysisSchema](shapes-1.md#analysisschema) | yes |  | The entire schema object. |
| `format` | [AnalysisFormat](shapes-1.md#analysisformat) | yes |  | The format of the analysis template in the collaboration. |
| `source` | [AnalysisSource](shapes-3.md#analysissource) | no |  | The source of the analysis template within a collaboration. |
| `sourceMetadata` | [AnalysisSourceMetadata](shapes-1.md#analysissourcemetadata) | no |  | The source metadata for the collaboration analysis template. |
| `analysisParameters` | list<[AnalysisParameter](shapes-2.md#analysisparameter)> | no | length 0..50 | The analysis parameters that have been specified in the analysis template. |
| `validations` | list<[AnalysisTemplateValidationStatusDetail](shapes-1.md#analysistemplatevalidationstatusdetail)> | no |  | The validations that were performed. |
| `errorMessageConfiguration` | [ErrorMessageConfiguration](shapes-1.md#errormessageconfiguration) | no |  | The configuration that specifies the level of detail in error messages returned by analyses using this template. When set to `DETAILED`, error messages include more information to help troubleshoot issues with PySpark jobs. Detailed error messages may expose underlying data, including sensitive information. Recommended for faster troubleshooting in development and testing environments. |
| `syntheticDataParameters` | [SyntheticDataParameters](shapes-3.md#syntheticdataparameters) | no |  | The synthetic data generation parameters configured for this collaboration analysis template. |

### CollaborationChangeRequest

- Kind: structure
- Represents a request to modify a collaboration. Change requests enable structured modifications to collaborations after they have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the change request. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the collaboration being modified. |
| `createTime` | timestamp | yes |  | The time when the change request was created. |
| `updateTime` | timestamp | yes |  | The time when the change request was last updated. |
| `status` | [ChangeRequestStatus](shapes-1.md#changerequeststatus) | yes |  | The current status of the change request. Valid values are `PENDING`, `APPROVED`, `DENIED`, `COMMITTED`, and `CANCELLED`. |
| `isAutoApproved` | boolean | yes |  | Whether the change request was automatically approved based on the collaboration's auto-approval settings. |
| `changes` | list<[Change](shapes-3.md#change)> | yes | length 1..10 | The list of changes specified in this change request. |
| `approvals` | map<string, [ApprovalStatusDetails](shapes-1.md#approvalstatusdetails)> | no | length 1..50 | A list of approval details from collaboration members, including approval status and multi-party approval workflow information. |

### CollaborationChangeRequestSummary

- Kind: structure
- Summary information about a collaboration change request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the change request. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the collaboration. |
| `createTime` | timestamp | yes |  | The time when the change request was created. |
| `updateTime` | timestamp | yes |  | The time when the change request was last updated. |
| `status` | [ChangeRequestStatus](shapes-1.md#changerequeststatus) | yes |  | The current status of the change request. |
| `isAutoApproved` | boolean | yes |  | Whether the change request was automatically approved. |
| `changes` | list<[Change](shapes-3.md#change)> | yes | length 1..10 | Summary of the changes in this change request. |
| `approvals` | map<string, [ApprovalStatusDetails](shapes-1.md#approvalstatusdetails)> | no | length 1..50 | Summary of approval statuses from all collaboration members for this change request. |

### ColumnClassificationDetails

- Kind: structure
- Contains classification information for data columns, including mappings that specify how columns should be handled during synthetic data generation and privacy analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnMapping` | list<[SyntheticDataColumnProperties](shapes-3.md#syntheticdatacolumnproperties)> | yes | length 5..1000 | A mapping that defines the classification of data columns for synthetic data generation and specifies how each column should be handled during the privacy-preserving data synthesis process. |

### ComputeConfiguration

- Kind: union
- The configuration of the compute resources for an analysis with the Spark analytics engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `worker` | [WorkerComputeConfiguration](shapes-3.md#workercomputeconfiguration) | no |  | The worker configuration for the compute environment. |

### ConfiguredTable

- Kind: structure
- A table that has been configured for use in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtable/[\d\w-]+$` | The unique ARN for the configured table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A name for the configured table. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description for the configured table. |
| `tableReference` | [TableReference](shapes-3.md#tablereference) | yes |  | The table that this configured table represents. |
| `tableType` | [TableReferenceType](shapes-3.md#tablereferencetype) | no |  | Type of the Configured Table DataSource, example: Glue, Snowflake, Athena, Databricks |
| `createTime` | timestamp | yes |  | The time the configured table was created. |
| `updateTime` | timestamp | yes |  | The time the configured table was last updated |
| `analysisRuleTypes` | list<[ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype)> | yes |  | The types of analysis rules associated with this configured table. Currently, only one analysis rule may be associated with a configured table. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | yes |  | The analysis method for the configured table.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `allowedColumns` | list<string> | yes | length 1.. | The columns within the underlying Glue table that can be used within collaborations. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | no |  | The selected analysis methods for the configured table. |

### ConfiguredTableSummary

- Kind: structure
- The configured table summary for the objects listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the configured table. |
| `arn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:configuredtable/[\d\w-]+$` | The unique ARN of the configured table. |
| `name` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured table. |
| `tableType` | [TableReferenceType](shapes-3.md#tablereferencetype) | no |  | Type of the Configured Table DataSource, example: Glue, Snowflake, Athena, Databricks |
| `createTime` | timestamp | yes |  | The time the configured table was created. |
| `updateTime` | timestamp | yes |  | The time the configured table was last updated. |
| `analysisRuleTypes` | list<[ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype)> | yes |  | The types of analysis rules associated with this configured table. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | yes |  | The analysis method for the configured tables.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | no |  | The selected analysis methods for the configured table summary. |

### IntermediateTableComputeConfiguration

- Kind: union
- Contains the compute configuration for an intermediate table population operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryComputeConfiguration` | [WorkerComputeConfiguration](shapes-3.md#workercomputeconfiguration) | no |  |  |
| `jobComputeConfiguration` | [ProtectedJobComputeConfiguration](shapes-3.md#protectedjobcomputeconfiguration) | no |  | Specifies the compute configuration for the PySpark job that populates the intermediate table. |

### MLPaymentConfig

- Kind: structure
- An object representing the collaboration member's machine learning payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelTraining` | [ModelTrainingPaymentConfig](shapes-2.md#modeltrainingpaymentconfig) | no |  | The payment responsibilities accepted by the member for model training. |
| `modelInference` | [ModelInferencePaymentConfig](shapes-2.md#modelinferencepaymentconfig) | no |  | The payment responsibilities accepted by the member for model inference. |
| `syntheticDataGeneration` | [SyntheticDataGenerationPaymentConfig](shapes-3.md#syntheticdatagenerationpaymentconfig) | no |  | The payment configuration for machine learning synthetic data generation. |

### MLSyntheticDataParameters

- Kind: structure
- Parameters that control the generation of synthetic data for machine learning, including privacy settings and column classification details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | double | yes | range 0.0001..10 | The epsilon value for differential privacy when generating synthetic data. Lower values provide stronger privacy guarantees but may reduce data utility. |
| `maxMembershipInferenceAttackScore` | double | yes | range 0.5..1 | The maximum acceptable score for membership inference attack vulnerability. Synthetic data generation fails if the score for the resulting data exceeds this threshold. |
| `columnClassification` | [ColumnClassificationDetails](shapes-3.md#columnclassificationdetails) | yes |  | Classification details for data columns that specify how each column should be treated during synthetic data generation. |

### MemberChangeSpecification

- Kind: structure
- Specifies changes to collaboration membership, including adding new members with their abilities and display names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the member to add to the collaboration. |
| `memberAbilities` | list<[MemberAbility](shapes-2.md#memberability)> | yes |  | The abilities granted to the collaboration member. These determine what actions the member can perform within the collaboration.<br>Note:<br>The following values are currently not supported: `CAN_QUERY` and `CAN_RUN_JOB`.<br>Set the value of `memberAbilities` to `[]` to allow a member to contribute data.<br>Set the value of `memberAbilities` to `[CAN_RECEIVE_RESULTS]` to allow a member to contribute data and receive results.<br>Set the value of `memberAbilities` to `[CAN_EXPORT_QUERY_ANALYSIS_LOG]` so that the member can export the analysis logs for a protected query. Having this ability isn't sufficient on its own: You can export logs only for queries that you ran or paid for. |
| `mlMemberAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | no |  |  |
| `paymentConfiguration` | [PaymentConfiguration](shapes-3.md#paymentconfiguration) | no |  |  |
| `displayName` | string | no | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | Specifies the display name that will be shown for this member in the collaboration. While this field is required when inviting new members, it becomes optional when modifying abilities of existing collaboration members. |

### MemberSpecification

- Kind: structure
- Basic metadata used to construct a new member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `memberAbilities` | list<[MemberAbility](shapes-2.md#memberability)> | yes |  | The abilities granted to the collaboration member. |
| `mlMemberAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | no |  | The ML abilities granted to the collaboration member. |
| `displayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The member's display name. |
| `paymentConfiguration` | [PaymentConfiguration](shapes-3.md#paymentconfiguration) | no |  | The collaboration member's payment responsibilities set by the collaboration creator.<br>If the collaboration creator hasn't speciﬁed anyone as the member paying for query compute costs, then the member who can query is the default payer. |

### MemberSummary

- Kind: structure
- The member object listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services account ID. |
| `status` | string | yes |  | The status of the member. |
| `displayName` | string | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The member's display name. |
| `abilities` | list<[MemberAbility](shapes-2.md#memberability)> | yes |  | The abilities granted to the collaboration member. |
| `mlAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | no |  | Provides a summary of the ML abilities for the collaboration member. |
| `createTime` | timestamp | yes |  | The time when the member was created. |
| `updateTime` | timestamp | yes |  | The time the member metadata was last updated. |
| `membershipId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the member's associated membership, if present. |
| `membershipArn` | string | no | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The unique ARN for the member's associated membership, if present. |
| `paymentConfiguration` | [PaymentConfiguration](shapes-3.md#paymentconfiguration) | yes |  | The collaboration member's payment responsibilities set by the collaboration creator. |

### PaymentConfiguration

- Kind: structure
- An object representing the collaboration member's payment responsibilities set by the collaboration creator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryCompute` | [QueryComputePaymentConfig](shapes-2.md#querycomputepaymentconfig) | yes |  | The collaboration member's payment responsibilities set by the collaboration creator for query compute costs. |
| `machineLearning` | [MLPaymentConfig](shapes-3.md#mlpaymentconfig) | no |  | An object representing the collaboration member's machine learning payment responsibilities set by the collaboration creator. |
| `jobCompute` | [JobComputePaymentConfig](shapes-2.md#jobcomputepaymentconfig) | no |  | The compute configuration for the job. |

### ProtectedJob

- Kind: structure
- The parameters for an Clean Rooms protected job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a protected job instance. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | he identifier for the membership. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The ARN of the membership. |
| `createTime` | timestamp | yes |  | The creation time of the protected job. |
| `jobParameters` | [ProtectedJobParameters](shapes-2.md#protectedjobparameters) | no |  | The job parameters for the protected job. |
| `status` | [ProtectedJobStatus](shapes-2.md#protectedjobstatus) | yes |  | The status of the protected job. |
| `resultConfiguration` | [ProtectedJobResultConfigurationOutput](shapes-2.md#protectedjobresultconfigurationoutput) | no |  | Contains any details needed to write the job results. |
| `statistics` | [ProtectedJobStatistics](shapes-2.md#protectedjobstatistics) | no |  | The statistics of the protected job. |
| `result` | [ProtectedJobResult](shapes-2.md#protectedjobresult) | no |  | The result of the protected job. |
| `error` | [ProtectedJobError](shapes-2.md#protectedjoberror) | no |  | The error from the protected job. |
| `computeConfiguration` | [ProtectedJobComputeConfiguration](shapes-3.md#protectedjobcomputeconfiguration) | no |  | The compute configuration for the protected job. |
| `jobComputePayerAccountId` | string | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the job compute costs. |

### ProtectedJobComputeConfiguration

- Kind: union
- The configuration of the compute resources for a PySpark job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `worker` | [ProtectedJobWorkerComputeConfiguration](shapes-3.md#protectedjobworkercomputeconfiguration) | no |  | The worker configuration for the compute environment. |

### ProtectedJobWorkerComputeConfiguration

- Kind: structure
- The configuration of the compute resources for a PySpark job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ProtectedJobWorkerComputeType](shapes-2.md#protectedjobworkercomputetype) | yes |  | The worker compute configuration type. |
| `number` | integer | yes | range 4..1024 | The number of workers for a PySpark job. |
| `properties` | [WorkerComputeConfigurationProperties](shapes-3.md#workercomputeconfigurationproperties) | no |  | The configuration properties for the worker compute environment. These properties allow you to customize the compute settings for your Clean Rooms workloads. |

### ProtectedQuery

- Kind: structure
- The parameters for an Clean Rooms protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a protected query instance. |
| `membershipId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the membership. |
| `membershipArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+$` | The ARN of the membership. |
| `createTime` | timestamp | yes |  | The time at which the protected query was created. |
| `sqlParameters` | [ProtectedQuerySQLParameters](shapes-2.md#protectedquerysqlparameters) | no | sensitive | The protected query SQL parameters. |
| `status` | string | yes |  | The status of the query. |
| `resultConfiguration` | [ProtectedQueryResultConfiguration](shapes-2.md#protectedqueryresultconfiguration) | no |  | Contains any details needed to write the query results. |
| `statistics` | [ProtectedQueryStatistics](shapes-2.md#protectedquerystatistics) | no |  | Statistics about protected query execution. |
| `result` | [ProtectedQueryResult](shapes-2.md#protectedqueryresult) | no |  | The result of the protected query. |
| `error` | [ProtectedQueryError](shapes-2.md#protectedqueryerror) | no |  | An error thrown by the protected query. |
| `differentialPrivacy` | [DifferentialPrivacyParameters](shapes-1.md#differentialprivacyparameters) | no |  | The sensitivity parameters of the differential privacy results of the protected query. |
| `computeConfiguration` | [ComputeConfiguration](shapes-3.md#computeconfiguration) | no |  | The compute configuration for the protected query. |
| `queryComputePayerAccountId` | string | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the query compute costs. |

### Schema

- Kind: structure
- A schema is a relation within a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columns` | list<[Column](shapes-1.md#column)> | yes |  | The columns for the relation that this schema represents. |
| `partitionKeys` | list<[Column](shapes-1.md#column)> | yes |  | The partition keys for the dataset underlying this schema. |
| `analysisRuleTypes` | list<[AnalysisRuleType](shapes-1.md#analysisruletype)> | yes |  | The analysis rule types that are associated with the schema. Currently, only one entry is present. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | no |  | The analysis method for the schema.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | no |  | The selected analysis methods for the schema. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique account ID for the Amazon Web Services account that owns the schema. |
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | A name for the schema. The schema relation is referred to by this name when queried by a protected query. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the collaboration that the schema belongs to. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique Amazon Resource Name (ARN) for the collaboration that the schema belongs to. |
| `description` | string | yes | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description for the schema. |
| `createTime` | timestamp | yes |  | The time at which the schema was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the schema was updated. |
| `type` | [SchemaType](shapes-3.md#schematype) | yes |  | The type of schema. |
| `schemaStatusDetails` | list<[SchemaStatusDetail](shapes-3.md#schemastatusdetail)> | yes | model default `[]` | Details about the status of the schema. Currently, only one entry is present. |
| `resourceArn` | string | no | length ..200; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/(configuredtableassociation\|idmappingtable)\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the schema resource. |
| `schemaTypeProperties` | [SchemaTypeProperties](shapes-3.md#schematypeproperties) | no |  | The schema type properties. |

### SchemaAnalysisRuleRequest

- Kind: structure
- Defines the information that's necessary to retrieve an analysis rule schema. Schema analysis rules are uniquely identiﬁed by a combination of the schema name and the analysis rule type for a given collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis rule schema that you are requesting. |
| `type` | [AnalysisRuleType](shapes-1.md#analysisruletype) | yes |  | The type of analysis rule schema that you are requesting. |

### SchemaConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `DIFFERENTIAL_PRIVACY` |  |

### SchemaStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `NOT_READY` |  |

### SchemaStatusDetail

- Kind: structure
- Information about the schema status.<br>A status of `READY` means that based on the schema analysis rule, queries of the given analysis rule type are properly configured to run queries on this schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [SchemaStatus](shapes-3.md#schemastatus) | yes |  | The status of the schema, indicating if it is ready to query. |
| `reasons` | list<[SchemaStatusReason](shapes-3.md#schemastatusreason)> | no |  | The reasons why the schema status is set to its current state. |
| `analysisRuleType` | [AnalysisRuleType](shapes-1.md#analysisruletype) | no |  | The analysis rule type for which the schema status has been evaluated. |
| `configurations` | list<[SchemaConfiguration](shapes-3.md#schemaconfiguration)> | no |  | The configuration details of the schema analysis rule for the given type. |
| `analysisType` | [AnalysisType](shapes-1.md#analysistype) | yes |  | The type of analysis that can be performed on the schema.<br>A schema can have an `analysisType` of `DIRECT_ANALYSIS`, `ADDITIONAL_ANALYSIS_FOR_AUDIENCE_GENERATION`, or both. |

### SchemaStatusReason

- Kind: structure
- A reason why the schema status is set to its current value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [SchemaStatusReasonCode](shapes-3.md#schemastatusreasoncode) | yes |  | The schema status reason code. |
| `message` | string | yes |  | An explanation of the schema status reason code. |

### SchemaStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `ANALYSIS_RULE_MISSING` |  |
| `ANALYSIS_TEMPLATES_NOT_CONFIGURED` |  |
| `ANALYSIS_PROVIDERS_NOT_CONFIGURED` |  |
| `DIFFERENTIAL_PRIVACY_POLICY_NOT_CONFIGURED` |  |
| `ID_MAPPING_TABLE_NOT_POPULATED` |  |
| `COLLABORATION_ANALYSIS_RULE_NOT_CONFIGURED` |  |
| `ADDITIONAL_ANALYSES_NOT_CONFIGURED` |  |
| `RESULT_RECEIVERS_NOT_CONFIGURED` |  |
| `ADDITIONAL_ANALYSES_NOT_ALLOWED` |  |
| `RESULT_RECEIVERS_NOT_ALLOWED` |  |
| `ANALYSIS_RULE_TYPES_NOT_COMPATIBLE` |  |
| `INTERMEDIATE_TABLE_NOT_POPULATED` |  |
| `INTERMEDIATE_TABLE_ANALYSIS_RULE_MISSING` |  |
| `INTERMEDIATE_TABLE_BASE_TABLE_REMOVED` |  |
| `INTERMEDIATE_TABLE_INHERITED_CONSTRAINTS_VIOLATED` |  |
| `INTERMEDIATE_TABLE_DISALLOWED_BY_DATA_PROVIDER` |  |
| `INTERMEDIATE_TABLE_RETENTION_PERIOD_EXPIRED` |  |

### SchemaSummary

- Kind: structure
- The schema summary for the objects listed by the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name for the schema object. |
| `type` | [SchemaType](shapes-3.md#schematype) | yes |  | The type of schema object. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^\d+$` | The unique account ID for the Amazon Web Services account that owns the schema. |
| `createTime` | timestamp | yes |  | The time the schema object was created. |
| `updateTime` | timestamp | yes |  | The time the schema object was last updated. |
| `collaborationId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the collaboration that the schema belongs to. |
| `collaborationArn` | string | yes | length ..100; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:collaboration/[\d\w-]+$` | The unique ARN for the collaboration that the schema belongs to. |
| `analysisRuleTypes` | list<[AnalysisRuleType](shapes-1.md#analysisruletype)> | yes |  | The types of analysis rules that are associated with this schema object. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | no |  | The analysis method for the associated schema.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `resourceArn` | string | no | length ..200; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership\/[\d\w-]+\/(configuredtableassociation\|idmappingtable)\/[\d\w-]+$` | The Amazon Resource Name (ARN) of the schema summary resource. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | no |  | The selected analysis methods for the schema. |

### SchemaType

- Kind: enum

| Value | Description |
|---|---|
| `TABLE` |  |
| `ID_MAPPING_TABLE` |  |
| `INTERMEDIATE_TABLE` |  |

### SchemaTypeProperties

- Kind: union
- Information about the schema type properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingTable` | [IdMappingTableSchemaTypeProperties](shapes-1.md#idmappingtableschematypeproperties) | no |  | The ID mapping table for the schema type properties. |
| `intermediateTable` | [IntermediateTableSchemaTypeProperties](shapes-2.md#intermediatetableschematypeproperties) | no |  | The schema type properties for an intermediate table. |
| `configuredTableAssociation` | [ConfiguredTableAssociationSchemaTypeProperties](shapes-1.md#configuredtableassociationschematypeproperties) | no |  | The schema type properties for a configured table association. |

### SelectedAnalysisMethod

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_QUERY` |  |
| `DIRECT_JOB` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request denied because service quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `quotaName` | string | yes |  | The name of the quota. |
| `quotaValue` | double | yes |  | The value of the quota. |

### SnowflakeTableReference

- Kind: structure
- A reference to a table within Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | length ..256; pattern `^arn:aws:secretsmanager:[a-z]{2}-[a-z]+-[0-9]:\d{12}:secret:.*$` | The secret ARN of the Snowflake table reference. |
| `accountIdentifier` | string | yes | length 3..256; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}\p{Zs}.]+$` | The account identifier for the Snowflake table reference. |
| `databaseName` | string | yes | length 1..256; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}\p{Zs}]+$` | The name of the database the Snowflake table belongs to. |
| `tableName` | string | yes | length 1..256; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}\p{Zs}]+$` | The name of the Snowflake table. |
| `schemaName` | string | yes | length 1..256; pattern `^[\p{L}\p{M}\p{N}\p{Pc}\p{Pd}\p{Zs}]+$` | The schema name of the Snowflake table reference. |
| `tableSchema` | [SnowflakeTableSchema](shapes-3.md#snowflaketableschema) | yes |  | The schema of the Snowflake table. |

### SnowflakeTableSchema

- Kind: union
- The schema of a Snowflake table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | list<[SnowflakeTableSchemaV1](shapes-3.md#snowflaketableschemav1)> | no | length 1..250 | The schema of a Snowflake table. |

### SnowflakeTableSchemaV1

- Kind: structure
- The Snowflake table schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_ ]+-)*([a-z0-9_ ]+))?$` | The column name. |
| `columnType` | string | yes | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The column's data type. Supported data types: `ARRAY`, `BIGINT`, `BOOLEAN`, `CHAR`, `DATE`, `DECIMAL`, `DOUBLE`, `DOUBLE PRECISION`, `FLOAT`, `FLOAT4`, `INT`, `INTEGER`, `MAP`, `NUMERIC`, `NUMBER`, `REAL`, `SMALLINT`, `STRING`, `TIMESTAMP`, `TIMESTAMP_LTZ`, `TIMESTAMP_NTZ`, `DATETIME`, `TINYINT`, `VARCHAR`, `TEXT`, `CHARACTER`. |

### SupportedS3Region

- Kind: enum

| Value | Description |
|---|---|
| `us-west-1` |  |
| `us-west-2` |  |
| `us-east-1` |  |
| `us-east-2` |  |
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-east-2` |  |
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

### SyntheticDataColumnProperties

- Kind: structure
- Properties that define how a specific data column should be handled during synthetic data generation, including its name, type, and role in predictive modeling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_]+-)*([a-z0-9_]+))?$` | The name of the data column as it appears in the dataset. |
| `columnType` | [SyntheticDataColumnType](shapes-3.md#syntheticdatacolumntype) | yes |  | The data type of the column, which determines how the synthetic data generation algorithm processes and synthesizes values for this column. |
| `isPredictiveValue` | boolean | yes |  | Indicates if this column contains predictive values that should be treated as target variables in machine learning models. This affects how the synthetic data generation preserves statistical relationships. |

### SyntheticDataColumnType

- Kind: enum

| Value | Description |
|---|---|
| `CATEGORICAL` |  |
| `NUMERICAL` |  |

### SyntheticDataGenerationPaymentConfig

- Kind: structure
- Payment configuration for synthetic data generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isResponsible` | boolean | yes |  | Indicates who is responsible for paying for synthetic data generation. |

### SyntheticDataParameters

- Kind: union
- The parameters that control how synthetic data is generated, including privacy settings, column classifications, and other configuration options that affect the data synthesis process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mlSyntheticDataParameters` | [MLSyntheticDataParameters](shapes-3.md#mlsyntheticdataparameters) | no |  | The machine learning-specific parameters for synthetic data generation. |

### TableReference

- Kind: union
- A pointer to the dataset that underlies this table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glue` | [GlueTableReference](shapes-1.md#gluetablereference) | no |  | If present, a reference to the Glue table referred to by this table reference. |
| `snowflake` | [SnowflakeTableReference](shapes-3.md#snowflaketablereference) | no |  | If present, a reference to the Snowflake table referred to by this table reference. |
| `athena` | [AthenaTableReference](shapes-1.md#athenatablereference) | no |  | If present, a reference to the Athena table referred to by this table reference. |
| `databricks` | [DatabricksTableReference](shapes-1.md#databrickstablereference) | no |  | If present, a reference to the Databricks table referred to by this table reference. |

### TableReferenceType

- Kind: enum

| Value | Description |
|---|---|
| `GLUE` |  |
| `SNOWFLAKE` |  |
| `ATHENA` |  |
| `DATABRICKS` |  |

### TargetProtectedJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CANCELLED` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateMembershipPaymentConfiguration

- Kind: structure
- An object representing the payment responsibilities to update for the membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryCompute` | [MembershipQueryComputePaymentConfig](shapes-2.md#membershipquerycomputepaymentconfig) | no |  |  |
| `machineLearning` | [MembershipMLPaymentConfig](shapes-2.md#membershipmlpaymentconfig) | no |  |  |
| `jobCompute` | [MembershipJobComputePaymentConfig](shapes-2.md#membershipjobcomputepaymentconfig) | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the specified constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `reason` | [ValidationExceptionReason](shapes-3.md#validationexceptionreason) | no |  | A reason code for the exception. |
| `fieldList` | list<[ValidationExceptionField](shapes-3.md#validationexceptionfield)> | no |  | Validation errors for specific input parameters. |

### ValidationExceptionField

- Kind: structure
- Describes validation errors for specific input parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the input parameter. |
| `message` | string | yes |  | A message for the input validation error. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FIELD_VALIDATION_FAILED` |  |
| `INVALID_CONFIGURATION` |  |
| `INVALID_QUERY` |  |
| `IAM_SYNCHRONIZATION_DELAY` |  |

### WorkerComputeConfiguration

- Kind: structure
- The configuration of the compute resources for workers running an analysis with the Clean Rooms SQL analytics engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [WorkerComputeType](shapes-3.md#workercomputetype) | no | model default `"CR.1X"` | The worker compute configuration type. |
| `number` | integer | no | range 2..1024; model default `16` | The number of workers.<br>SQL queries support a minimum value of 2 and a maximum value of 400.<br>PySpark jobs support a minimum value of 4 and a maximum value of 128. |
| `properties` | [WorkerComputeConfigurationProperties](shapes-3.md#workercomputeconfigurationproperties) | no |  | The configuration properties for the worker compute environment. These properties allow you to customize the compute settings for your Clean Rooms workloads. |

### WorkerComputeConfigurationProperties

- Kind: union
- The configuration properties that define the compute environment settings for workers in Clean Rooms. These properties enable customization of the underlying compute environment to optimize performance for your specific workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spark` | map<string, string> | no | length 0..50 | The Spark configuration properties for SQL and PySpark workloads. This map contains key-value pairs that configure Apache Spark settings to optimize performance for your data processing jobs. You can specify up to 50 Spark properties, with each key being 1-200 characters and each value being 0-500 characters. These properties allow you to adjust compute capacity for large datasets and complex workloads. |

### WorkerComputeType

- Kind: enum

| Value | Description |
|---|---|
| `CR.1X` |  |
| `CR.4X` |  |
| `CR.8X` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
