---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 1/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L2747-L2760 (shape `AnalysisType`, lines 2747-2760 of the model file, verbatim):

```json
    "com.amazonaws.glue#AnalysisType": {
      "type": "enum",
      "members": {
        "AUTO_UPGRADE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AUTO_UPGRADE"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The type of upgrade analysis. For auto-upgrade jobs, this value is\n         <code>AUTO_UPGRADE</code>.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- Access to a resource was denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### AdditionalOptionKeys

- Kind: enum

| Value | Description |
|---|---|
| `performanceTuning.caching` |  |
| `observations.scope` |  |
| `compositeRuleEvaluation.method` |  |

### AggFunction

- Kind: enum

| Value | Description |
|---|---|
| `avg` |  |
| `countDistinct` |  |
| `count` |  |
| `first` |  |
| `last` |  |
| `kurtosis` |  |
| `max` |  |
| `min` |  |
| `skewness` |  |
| `stddev_samp` |  |
| `stddev_pop` |  |
| `sum` |  |
| `sumDistinct` |  |
| `var_samp` |  |
| `var_pop` |  |

### Aggregate

- Kind: structure
- Specifies a transform that groups rows by chosen fields and computes the aggregated value by specified function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | Specifies the fields and rows to use as inputs for the aggregate transform. |
| `Groups` | list<list<string>> | yes |  | Specifies the fields to group by. |
| `Aggs` | list<[AggregateOperation](shapes-1.md#aggregateoperation)> | yes | length 1..30 | Specifies the aggregate functions to be performed on specified fields. |

### AggregateOperation

- Kind: structure
- Specifies the set of parameters needed to perform aggregation in the aggregate transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | list<string> | yes |  | Specifies the column on the data set on which the aggregation function will be applied. |
| `AggFunc` | [AggFunction](shapes-1.md#aggfunction) | yes |  | Specifies the aggregation function to apply.<br>Possible aggregation functions include: avg countDistinct, count, first, last, kurtosis, max, min, skewness, stddev_samp, stddev_pop, sum, sumDistinct, var_samp, var_pop |

### AllowFullTableExternalDataAccessEnum

- Kind: enum

| Value | Description |
|---|---|
| `True` |  |
| `False` |  |

### AllowedValue

- Kind: structure
- An object representing a value allowed for a property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the allowed value. |
| `Value` | string | yes | length 1..128 | The value allowed for the property. |

### AlreadyExistsException

- Kind: structure (error, client)
- A resource to be created or added already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### AmazonRedshiftAdvancedOption

- Kind: structure
- Specifies an optional value when connecting to the Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for the additional connection option. |
| `Value` | string | no |  | The value for the additional connection option. |

### AnalysisType

- Kind: enum
- The type of upgrade analysis. For auto-upgrade jobs, this value is `AUTO_UPGRADE`.

| Value | Description |
|---|---|
| `AUTO_UPGRADE` |  |

### AnnotationError

- Kind: structure
- A failed annotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID for the failed annotation. |
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID for the failed annotation. |
| `FailureReason` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason why the annotation failed. |

### AssetFormEntry

- Kind: structure
- A form on an asset, consisting of the form type identifier and its JSON content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormTypeId` | string | no | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type that defines this form's schema. |
| `Content` | string | no |  | The JSON content of the form, conforming to the schema of the specified form type. |

### AssetFormInput

- Kind: structure
- A form to set on an asset, consisting of the form type identifier and its JSON content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormTypeIdentifier` | string | no | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type that defines this form's schema. This field is required. |
| `Content` | string | no |  | The JSON content of the form, conforming to the schema of the specified form type. |

### AssetTypeFormOutput

- Kind: structure
- A form that is included in an asset type, identified by the form type that defines its schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormTypeId` | string | no | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type that defines the form's schema. |

### AssetTypeItem

- Kind: structure
- A summary of an asset type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..256 | The identifier of the asset type. |
| `Name` | string | no | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The name of the asset type. |

### AuditContext

- Kind: structure
- A structure containing the Lake Formation audit context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalAuditContext` | string | no | length 0..2048 | A string containing the additional audit context information. |
| `RequestedColumns` | list<string> | no |  | The requested columns for audit. |
| `AllColumnsRequested` | boolean | no |  | All columns request for audit. |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `OAUTH2` |  |
| `CUSTOM` |  |
| `IAM` |  |

### AuthorizationCodeProperties

- Kind: structure
- The set of properties required for the the OAuth2 `AUTHORIZATION_CODE` grant type workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCode` | string | no | length 1..4096; pattern `^\S+$`; sensitive | An authorization code to be used in the third leg of the `AUTHORIZATION_CODE` grant workflow. This is a single-use code which becomes invalid once exchanged for an access token, thus it is acceptable to have this value as a request parameter. |
| `RedirectUri` | string | no | length 0..512; pattern `^(https?):\/\/[^\s/$.?#].[^\s]*$` | The redirect URI where the user gets redirected to by authorization server when issuing an authorization code. The URI is subsequently used when the authorization code is exchanged for an access token. |

### AutoDataQuality

- Kind: structure
- Specifies configuration options for automatic data quality evaluation in Glue jobs. This structure enables automated data quality checks and monitoring during ETL operations, helping to ensure data integrity and reliability without manual intervention.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | Specifies whether automatic data quality evaluation is enabled. When set to `true`, data quality checks are performed automatically. |
| `EvaluationContext` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The evaluation context for the automatic data quality checks. This defines the scope and parameters for the data quality evaluation. |

### AutoUpgradeMetadata

- Kind: structure
- \<text>The auto-upgrade assessment information for a job configured with glueVersion=auto.\</text>

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | \<text>The target Glue runtime version the job is being upgraded to.\</text> |
| `SourceVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | \<text>The source Glue runtime version the job was running before auto-version was enabled.\</text> |
| `Status` | [AutoUpgradeStatus](shapes-1.md#autoupgradestatus) | no |  | \<text>The current auto-upgrade lifecycle status (OBSERVING, UPGRADING, UPGRADE_SUCCEEDED, UPGRADE_FAILED, STOPPED, WAITING_FOR_CONSENT).\</text> |
| `AnalysisId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | \<text>The unique identifier of the auto-upgrade assessment analysis.\</text> |

### AutoUpgradeStatus

- Kind: enum
- The current phase of the auto-upgrade lifecycle for a job configured with `GlueVersion=auto`.

| Value | Description |
|---|---|
| `OBSERVING` |  |
| `UPGRADING` |  |
| `UPGRADE_SUCCEEDED` |  |
| `UPGRADE_FAILED` |  |
| `STOPPED` |  |
| `WAITING_FOR_CONSENT` |  |

### BackfillErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ENCRYPTED_PARTITION_ERROR` |  |
| `INTERNAL_ERROR` |  |
| `INVALID_PARTITION_TYPE_DATA_ERROR` |  |
| `MISSING_PARTITION_VALUE_ERROR` |  |
| `UNSUPPORTED_PARTITION_CHARACTER_ERROR` |  |

### BasicAuthenticationCredentials

- Kind: structure
- For supplying basic auth credentials when not providing a `SecretArn` value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 0..512; pattern `^\S+$` | The username to connect to the data source. |
| `Password` | string | no | length 0..512; pattern `.*`; sensitive | The password to connect to the data source. |

### BasicCatalogTarget

- Kind: structure
- Specifies a target that uses a Glue Data Catalog table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of your data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | The partition keys used to distribute data across multiple partitions or shards based on a specific key or set of key. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database that contains the table you want to use as the target. This database must already exist in the Data Catalog. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The table that defines the schema of your output data. This table must already exist in the Data Catalog. |

### BatchStopJobRunSuccessfulSubmission

- Kind: structure
- Records a successful request to stop a specified `JobRun`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition used in the job run that was stopped. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The `JobRunId` of the job run that was stopped. |

### BetweenConfiguration

- Kind: structure
- Configuration that defines how BETWEEN range filter operations are translated into REST API request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowBoundKey` | string | no |  | The parameter name used for the lower bound value in a BETWEEN filter operation. |
| `HighBoundKey` | string | no |  | The parameter name used for the upper bound value in a BETWEEN filter operation. |
| `Template` | string | no |  | A template string for constructing the BETWEEN filter expression. |

### BinaryColumnStatisticsData

- Kind: structure
- Defines column statistics supported for bit sequence data values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumLength` | long | yes | range 0..; model default `0` | The size of the longest bit sequence in the column. |
| `AverageLength` | double | yes | range 0.0..; model default `0` | The average bit sequence length in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |

### BlueprintDetails

- Kind: structure
- The details of a blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The run ID for this blueprint. |

### BlueprintRun

- Kind: structure
- The details of a blueprint run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The run ID for this blueprint run. |
| `WorkflowName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a workflow that is created as a result of a successful blueprint run. If a blueprint run has an error, there will not be a workflow created. |
| `State` | [BlueprintRunState](shapes-1.md#blueprintrunstate) | no |  | The state of the blueprint run. Possible values are:<br>- Running — The blueprint run is in progress.<br>- Succeeded — The blueprint run completed successfully.<br>- Failed — The blueprint run failed and rollback is complete.<br>- Rolling Back — The blueprint run failed and rollback is in progress. |
| `StartedOn` | timestamp | no |  | The date and time that the blueprint run started. |
| `CompletedOn` | timestamp | no |  | The date and time that the blueprint run completed. |
| `ErrorMessage` | string | no |  | Indicates any errors that are seen while running the blueprint. |
| `RollbackErrorMessage` | string | no |  | If there are any errors while creating the entities of a workflow, we try to roll back the created entities until that point and delete them. This attribute indicates the errors seen while trying to delete the entities that are created. |
| `Parameters` | string | no | length 1..131072 | The blueprint parameters as a string. You will have to provide a value for each key that is required from the parameter spec that is defined in the `Blueprint$ParameterSpec`. |
| `RoleArn` | string | no | length 1..1024; pattern `^arn:aws[^:]*:iam::[0-9]*:role/.+$` | The role ARN. This role will be assumed by the Glue service and will be used to create the workflow and other entities of a workflow. |

### BlueprintRunState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `ROLLING_BACK` |  |

### BlueprintStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `FAILED` |  |

### BooleanColumnStatisticsData

- Kind: structure
- Defines column statistics supported for Boolean data columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfTrues` | long | yes | range 0..; model default `0` | The number of true values in the column. |
| `NumberOfFalses` | long | yes | range 0..; model default `0` | The number of false values in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |

### Capabilities

- Kind: structure
- Specifies the supported authentication types returned by the `DescribeConnectionType` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedAuthenticationTypes` | list<[AuthenticationType](shapes-1.md#authenticationtype)> | yes |  | A list of supported authentication types. |
| `SupportedDataOperations` | list<[DataOperation](shapes-1.md#dataoperation)> | yes |  | A list of supported data operations. |
| `SupportedComputeEnvironments` | list<[ComputeEnvironment](shapes-1.md#computeenvironment)> | yes |  | A list of supported compute environments. |

### CatalogDiscoveryError

- Kind: structure
- A problem with a change to the catalog discovery mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 0..128 | The code that identifies the problem. |
| `ErrorMessage` | string | no | length 0..1024 | A description of the problem. |

### CatalogDiscoveryMode

- Kind: enum
- Whether business context and search is turned on for a Data Catalog.

| Value | Description |
|---|---|
| `OPTED_IN` |  |
| `OPTED_OUT` |  |

### CatalogEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SSE-KMS` |  |
| `SSE-KMS-WITH-SERVICE-ROLE` |  |

### CatalogEntry

- Kind: structure
- Specifies a table definition in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in which the table metadata resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table in question. |

### CatalogImportStatus

- Kind: structure
- A structure containing migration status information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportCompleted` | boolean | no | model default `false` | `True` if the migration has completed, or `False` otherwise. |
| `ImportTime` | timestamp | no |  | The time that the migration was started. |
| `ImportedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the person who initiated the migration. |

### CatalogTableConfigOptions

- Kind: structure
- The configuration for a Glue Data Catalog table used to store data quality results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the Glue Data Catalog. |
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table in the Glue Data Catalog. |
| `S3Location` | string | no |  | The Amazon S3 location for storing the results. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the Glue Data Catalog. |

### CatalogTarget

- Kind: structure
- Specifies an Glue Data Catalog target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database to be synchronized. |
| `Tables` | list<string> | yes | length 1.. | A list of the tables to be synchronized. |
| `ConnectionName` | string | no |  | The name of the connection for an Amazon S3-backed Data Catalog table to be a target of the crawl when using a `Catalog` connection type paired with a `NETWORK` Connection type. |
| `EventQueueArn` | string | no |  | A valid Amazon SQS ARN. For example, `arn:aws:sqs:region:account:sqs`. |
| `DlqEventQueueArn` | string | no |  | A valid Amazon dead-letter SQS ARN. For example, `arn:aws:sqs:region:account:deadLetterQueue`. |

### CloudWatchEncryption

- Kind: structure
- Specifies how Amazon CloudWatch data should be encrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchEncryptionMode` | [CloudWatchEncryptionMode](shapes-1.md#cloudwatchencryptionmode) | no |  | The encryption mode to use for CloudWatch data. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data. |

### CloudWatchEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SSE-KMS` |  |

### CodeGenEdge

- Kind: structure
- Represents a directional edge in a directed acyclic graph (DAG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_]*$` | The ID of the node at which the edge starts. |
| `Target` | string | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_]*$` | The ID of the node at which the edge ends. |
| `TargetParameter` | string | no |  | The target of the edge. |

### CodeGenNode

- Kind: structure
- Represents a node in a directed acyclic graph (DAG)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_]*$` | A node identifier that is unique within the node's graph. |
| `NodeType` | string | yes |  | The type of node that this is. |
| `Args` | list<[CodeGenNodeArg](shapes-1.md#codegennodearg)> | yes | length 0..50 | Properties of the node, in the form of name-value pairs. |
| `LineNumber` | integer | no | model default `0` | The line number of the node. |

### CodeGenNodeArg

- Kind: structure
- An argument or property of a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the argument or property. |
| `Value` | string | yes |  | The value of the argument or property. |
| `Param` | boolean | no | model default `false` | True if the value is used as a parameter. |

### Column

- Kind: structure
- A column in a `Table`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `Column`. |
| `Type` | string | no | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the `Column`. |
| `Comment` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A free-form text comment. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define properties associated with the column. |

### ColumnImportance

- Kind: structure
- A structure containing the column name and column importance score for a column.<br>Column importance helps you understand how columns contribute to your model, by identifying which columns in your records are more important than others.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a column. |
| `Importance` | double | no | range 0.0..1.0 | The column importance score for the column, as a decimal. |

### ColumnRowFilter

- Kind: structure
- A filter that uses both column-level and row-level filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A string containing the name of the column. |
| `RowFilterExpression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string containing the row-level filter expression. |

### ColumnStatisticsState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### ColumnStatisticsTaskNotRunningException

- Kind: structure (error, client)
- An exception thrown when you try to stop a task run when there is no task running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ColumnStatisticsTaskRun

- Kind: structure
- The object that shows the details of the column stats run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerId` | string | no | length 0..12 | The Amazon Web Services account ID. |
| `ColumnStatisticsTaskRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the particular column statistics task run. |
| `DatabaseName` | string | no |  | The database where the table resides. |
| `TableName` | string | no |  | The name of the table for which column statistics is generated. |
| `ColumnNameList` | list<string> | no |  | A list of the column names. If none is supplied, all column names for the table will be used by default. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |
| `Role` | string | no |  | The IAM role that the service assumes to generate statistics. |
| `SampleSize` | double | no | range 0..100; model default `0` | The percentage of rows used to generate statistics. If none is supplied, the entire table will be used to generate stats. |
| `SecurityConfiguration` | string | no | length 0..128 | Name of the security configuration that is used to encrypt CloudWatch logs for the column stats task run. |
| `NumberOfWorkers` | integer | no | range 1..; model default `0` | The number of workers used to generate column statistics. The job is preconfigured to autoscale up to 25 instances. |
| `WorkerType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of workers being used for generating stats. The default is `g.1x`. |
| `ComputationType` | [ComputationType](shapes-1.md#computationtype) | no |  | The type of column statistics computation. |
| `Status` | [ColumnStatisticsState](shapes-1.md#columnstatisticsstate) | no |  | The status of the task run. |
| `CreationTime` | timestamp | no |  | The time that this task was created. |
| `LastUpdated` | timestamp | no |  | The last point in time when this task was modified. |
| `StartTime` | timestamp | no |  | The start time of the task. |
| `EndTime` | timestamp | no |  | The end time of the task. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error message for the job. |
| `DPUSeconds` | double | no | range 0.0..; model default `0` | The calculated DPU usage in seconds for all autoscaled workers. |

### ColumnStatisticsTaskRunningException

- Kind: structure (error, client)
- An exception thrown when you try to start another job while running a column stats generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ColumnStatisticsTaskStoppingException

- Kind: structure (error, client)
- An exception thrown when you try to stop a task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ColumnStatisticsType

- Kind: enum

| Value | Description |
|---|---|
| `BOOLEAN` |  |
| `DATE` |  |
| `DECIMAL` |  |
| `DOUBLE` |  |
| `LONG` |  |
| `STRING` |  |
| `BINARY` |  |

### CompactionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `binpack` |  |
| `sort` |  |
| `z-order` |  |

### Comparator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `GREATER_THAN` |  |
| `LESS_THAN` |  |
| `GREATER_THAN_EQUALS` |  |
| `LESS_THAN_EQUALS` |  |

### Compatibility

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DISABLED` |  |
| `BACKWARD` |  |
| `BACKWARD_ALL` |  |
| `FORWARD` |  |
| `FORWARD_ALL` |  |
| `FULL` |  |
| `FULL_ALL` |  |

### CompressionType

- Kind: enum

| Value | Description |
|---|---|
| `gzip` |  |
| `bzip2` |  |

### ComputationType

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `INCREMENTAL` |  |

### ComputeEnvironment

- Kind: enum

| Value | Description |
|---|---|
| `SPARK` |  |
| `ATHENA` |  |
| `PYTHON` |  |

### ConcurrentModificationException

- Kind: structure (error, client)
- Two processes are trying to modify a resource simultaneously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ConcurrentRunsExceededException

- Kind: structure (error, client)
- Too many jobs are being run concurrently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ConditionCheckFailureException

- Kind: structure (error, client)
- A specified condition was not satisfied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ConditionExpression

- Kind: structure
- Condition expression defined in the Glue Studio data preparation recipe node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | string | yes | length 1..128; pattern `^[A-Z\_]+$` | The condition of the condition expression. |
| `Value` | string | no | length 0..1024 | The value of the condition expression. |
| `TargetColumn` | string | yes | length 1..1024 | The target column of the condition expressions. |

### ConfigurationObject

- Kind: structure
- Specifies the values that an admin sets for each job or session parameter configured in a Glue usage profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | A default value for the parameter. |
| `AllowedValues` | list<string> | no |  | A list of allowed values for the parameter. |
| `MinValue` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | A minimum allowed value for the parameter. |
| `MaxValue` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | A maximum allowed value for the parameter. |

### ConfigurationSource

- Kind: enum

| Value | Description |
|---|---|
| `catalog` |  |
| `table` |  |

### ConflictException

- Kind: structure (error, client)
- The `CreatePartitions` API was called on a table that has indexes enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ConfusionMatrix

- Kind: structure
- The confusion matrix shows you what your transform is predicting accurately and what types of errors it is making.<br>For more information, see [Confusion matrix](https://en.wikipedia.org/wiki/Confusion_matrix) in Wikipedia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumTruePositives` | long | no |  | The number of matches in the data that the transform correctly found, in the confusion matrix for your transform. |
| `NumFalsePositives` | long | no |  | The number of nonmatches in the data that the transform incorrectly classified as a match, in the confusion matrix for your transform. |
| `NumTrueNegatives` | long | no |  | The number of nonmatches in the data that the transform correctly rejected, in the confusion matrix for your transform. |
| `NumFalseNegatives` | long | no |  | The number of matches in the data that the transform didn't find, in the confusion matrix for your transform. |

### ConnectionPasswordEncryption

- Kind: structure
- The data structure used by the Data Catalog to encrypt the password as part of `CreateConnection` or `UpdateConnection` and store it in the `ENCRYPTED_PASSWORD` field in the connection properties. You can enable catalog encryption or only password encryption.<br>When a `CreationConnection` request arrives containing a password, the Data Catalog first encrypts the password using your KMS key. It then encrypts the whole connection object again if catalog encryption is also enabled.<br>This encryption requires that you set KMS key permissions to enable or restrict access on the password key according to your security requirements. For example, you might want only administrators to have decrypt permission on the password key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReturnConnectionPasswordEncrypted` | boolean | yes | model default `false` | When the `ReturnConnectionPasswordEncrypted` flag is set to "true", passwords remain encrypted in the responses of `GetConnection` and `GetConnections`. This encryption takes effect independently from catalog encryption. |
| `AwsKmsKeyId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An KMS key that is used to encrypt the connection password.<br>If connection password protection is enabled, the caller of `CreateConnection` and `UpdateConnection` needs at least `kms:Encrypt` permission on the specified KMS key, to encrypt passwords before storing them in the Data Catalog.<br>You can set the decrypt permission to enable or restrict access on the password key according to your security requirements. |

### ConnectionPropertyKey

- Kind: enum

| Value | Description |
|---|---|
| `HOST` |  |
| `PORT` |  |
| `USERNAME` |  |
| `PASSWORD` |  |
| `ENCRYPTED_PASSWORD` |  |
| `JDBC_DRIVER_JAR_URI` |  |
| `JDBC_DRIVER_CLASS_NAME` |  |
| `JDBC_ENGINE` |  |
| `JDBC_ENGINE_VERSION` |  |
| `CONFIG_FILES` |  |
| `INSTANCE_ID` |  |
| `JDBC_CONNECTION_URL` |  |
| `JDBC_ENFORCE_SSL` |  |
| `CUSTOM_JDBC_CERT` |  |
| `SKIP_CUSTOM_JDBC_CERT_VALIDATION` |  |
| `CUSTOM_JDBC_CERT_STRING` |  |
| `CONNECTION_URL` |  |
| `KAFKA_BOOTSTRAP_SERVERS` |  |
| `KAFKA_SSL_ENABLED` |  |
| `KAFKA_CUSTOM_CERT` |  |
| `KAFKA_SKIP_CUSTOM_CERT_VALIDATION` |  |
| `KAFKA_CLIENT_KEYSTORE` |  |
| `KAFKA_CLIENT_KEYSTORE_PASSWORD` |  |
| `KAFKA_CLIENT_KEY_PASSWORD` |  |
| `ENCRYPTED_KAFKA_CLIENT_KEYSTORE_PASSWORD` |  |
| `ENCRYPTED_KAFKA_CLIENT_KEY_PASSWORD` |  |
| `KAFKA_SASL_MECHANISM` |  |
| `KAFKA_SASL_PLAIN_USERNAME` |  |
| `KAFKA_SASL_PLAIN_PASSWORD` |  |
| `ENCRYPTED_KAFKA_SASL_PLAIN_PASSWORD` |  |
| `KAFKA_SASL_SCRAM_USERNAME` |  |
| `KAFKA_SASL_SCRAM_PASSWORD` |  |
| `KAFKA_SASL_SCRAM_SECRETS_ARN` |  |
| `ENCRYPTED_KAFKA_SASL_SCRAM_PASSWORD` |  |
| `KAFKA_SASL_GSSAPI_KEYTAB` |  |
| `KAFKA_SASL_GSSAPI_KRB5_CONF` |  |
| `KAFKA_SASL_GSSAPI_SERVICE` |  |
| `KAFKA_SASL_GSSAPI_PRINCIPAL` |  |
| `SECRET_ID` |  |
| `CONNECTOR_URL` |  |
| `CONNECTOR_TYPE` |  |
| `CONNECTOR_CLASS_NAME` |  |
| `ENDPOINT` |  |
| `ENDPOINT_TYPE` |  |
| `ROLE_ARN` |  |
| `REGION` |  |
| `WORKGROUP_NAME` |  |
| `CLUSTER_IDENTIFIER` |  |
| `DATABASE` |  |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `JDBC` |  |
| `SFTP` |  |
| `MONGODB` |  |
| `KAFKA` |  |
| `NETWORK` |  |
| `MARKETPLACE` |  |
| `CUSTOM` |  |
| `SALESFORCE` |  |
| `VIEW_VALIDATION_REDSHIFT` |  |
| `VIEW_VALIDATION_ATHENA` |  |
| `GOOGLEADS` |  |
| `GOOGLESHEETS` |  |
| `GOOGLEANALYTICS4` |  |
| `SERVICENOW` |  |
| `MARKETO` |  |
| `SAPODATA` |  |
| `ZENDESK` |  |
| `JIRACLOUD` |  |
| `NETSUITEERP` |  |
| `HUBSPOT` |  |
| `FACEBOOKADS` |  |
| `INSTAGRAMADS` |  |
| `ZOHOCRM` |  |
| `SALESFORCEPARDOT` |  |
| `SALESFORCEMARKETINGCLOUD` |  |
| `ADOBEANALYTICS` |  |
| `SLACK` |  |
| `LINKEDIN` |  |
| `MIXPANEL` |  |
| `ASANA` |  |
| `STRIPE` |  |
| `SMARTSHEET` |  |
| `DATADOG` |  |
| `WOOCOMMERCE` |  |
| `INTERCOM` |  |
| `SNAPCHATADS` |  |
| `PAYPAL` |  |
| `QUICKBOOKS` |  |
| `FACEBOOKPAGEINSIGHTS` |  |
| `FRESHDESK` |  |
| `TWILIO` |  |
| `DOCUSIGNMONITOR` |  |
| `FRESHSALES` |  |
| `ZOOM` |  |
| `GOOGLESEARCHCONSOLE` |  |
| `SALESFORCECOMMERCECLOUD` |  |
| `SAPCONCUR` |  |
| `DYNATRACE` |  |
| `MICROSOFTDYNAMIC365FINANCEANDOPS` |  |
| `MICROSOFTTEAMS` |  |
| `BLACKBAUDRAISEREDGENXT` |  |
| `MAILCHIMP` |  |
| `GITLAB` |  |
| `PENDO` |  |
| `PRODUCTBOARD` |  |
| `CIRCLECI` |  |
| `PIPEDIVE` |  |
| `SENDGRID` |  |
| `AZURECOSMOS` |  |
| `AZURESQL` |  |
| `BIGQUERY` |  |
| `BLACKBAUD` |  |
| `CLOUDERAHIVE` |  |
| `CLOUDERAIMPALA` |  |
| `CLOUDWATCH` |  |
| `CLOUDWATCHMETRICS` |  |
| `CMDB` |  |
| `DATALAKEGEN2` |  |
| `DB2` |  |
| `DB2AS400` |  |
| `DOCUMENTDB` |  |
| `DOMO` |  |
| `DYNAMODB` |  |
| `GOOGLECLOUDSTORAGE` |  |
| `HBASE` |  |
| `KUSTOMER` |  |
| `MICROSOFTDYNAMICS365CRM` |  |
| `MONDAY` |  |
| `MYSQL` |  |
| `OKTA` |  |
| `OPENSEARCH` |  |
| `ORACLE` |  |
| `PIPEDRIVE` |  |
| `POSTGRESQL` |  |
| `SAPHANA` |  |
| `SQLSERVER` |  |
| `SYNAPSE` |  |
| `TERADATA` |  |
| `TERADATANOS` |  |
| `TIMESTREAM` |  |
| `TPCDS` |  |
| `VERTICA` |  |

### ConnectionTypeBrief

- Kind: structure
- Brief information about a supported connection type returned by the `ListConnectionTypes` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The name of the connection type. |
| `DisplayName` | string | no | length 1..128 | The human-readable name for the connection type that is displayed in the Glue console. |
| `Vendor` | string | no | length 1..128 | The name of the vendor or provider that created or maintains this connection type. |
| `Description` | string | no | length 0..1024 | A description of the connection type. |
| `Categories` | list<string> | no |  | A list of categories that this connection type belongs to. Categories help users filter and find appropriate connection types based on their use cases. |
| `Capabilities` | [Capabilities](shapes-1.md#capabilities) | no |  | The supported authentication types, data interface types (compute environments), and data operations of the connector. |
| `LogoUrl` | string | no |  | The URL of the logo associated with a connection type. |
| `ConnectionTypeVariants` | list<[ConnectionTypeVariant](shapes-1.md#connectiontypevariant)> | no |  | A list of variants available for this connection type. Different variants may provide specialized configurations for specific use cases or implementations of the same general connection type. |

### ConnectionTypeVariant

- Kind: structure
- Represents a variant of a connection type in Glue. Connection type variants provide specific configurations and behaviors for different implementations of the same general connection type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionTypeVariantName` | string | no | length 1..128 | The unique identifier for the connection type variant. This name is used internally to identify the specific variant of a connection type. |
| `DisplayName` | string | no | length 1..128 | The human-readable name for the connection type variant that is displayed in the Glue console. |
| `Description` | string | no | length 0..1024 | A detailed description of the connection type variant, including its purpose, use cases, and any specific configuration requirements. |
| `LogoUrl` | string | no |  | The URL of the logo associated with a connection type variant. |

### ConnectionsList

- Kind: structure
- Specifies the connections used by a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Connections` | list<string> | no | length 0..1000 | A list of connections used by the job. |

### ConnectorDataTarget

- Kind: structure
- Specifies a target generated with standard connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of this target node. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The `connectionType`, as provided to the underlying Glue library. This node type supports the following connection types:<br>- `opensearch`<br>- `azuresql`<br>- `azurecosmos`<br>- `bigquery`<br>- `saphana`<br>- `teradata`<br>- `vertica` |
| `Data` | map<string, string> | yes |  | A map specifying connection options for the node. You can find standard connection options for the corresponding connection type in the [Connection parameters](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-connect.html) section of the Glue documentation. |
| `Inputs` | list<string> | no | length 1..1 | The nodes that are inputs to the data target. |

### ConnectorOAuth2GrantType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |
| `JWT_BEARER` |  |
| `AUTHORIZATION_CODE` |  |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION_JSON` |  |
| `URL_ENCODED` |  |

### Crawl

- Kind: structure
- The details of a crawl in the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [CrawlState](shapes-1.md#crawlstate) | no |  | The state of the crawler. |
| `StartedOn` | timestamp | no |  | The date and time on which the crawl started. |
| `CompletedOn` | timestamp | no |  | The date and time on which the crawl completed. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error message associated with the crawl. |
| `LogGroup` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The log group associated with the crawl. |
| `LogStream` | string | no | length 1..512; pattern `^[^:*]*$` | The log stream associated with the crawl. |

### CrawlState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `ERROR` |  |

### CrawlerHistory

- Kind: structure
- Contains the information for a run of a crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlId` | string | no |  | A UUID identifier for each crawl. |
| `State` | [CrawlerHistoryState](shapes-1.md#crawlerhistorystate) | no |  | The state of the crawl. |
| `StartTime` | timestamp | no |  | The date and time on which the crawl started. |
| `EndTime` | timestamp | no |  | The date and time on which the crawl ended. |
| `Summary` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A run summary for the specific crawl in JSON. Contains the catalog tables and partitions that were added, updated, or deleted. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | If an error occurred, the error message associated with the crawl. |
| `LogGroup` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The log group associated with the crawl. |
| `LogStream` | string | no | length 1..512; pattern `^[^:*]*$` | The log stream associated with the crawl. |
| `MessagePrefix` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The prefix for a CloudWatch message about this crawl. |
| `DPUHour` | double | no | range 0.0..; model default `0` | The number of data processing units (DPU) used in hours for the crawl. |

### CrawlerHistoryState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### CrawlerLineageSettings

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### CrawlerMetrics

- Kind: structure
- Metrics for a specified crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler. |
| `TimeLeftSeconds` | double | no | range 0.0..; model default `0` | The estimated time left to complete a running crawl. |
| `StillEstimating` | boolean | no | model default `false` | True if the crawler is still estimating how long it will take to complete this run. |
| `LastRuntimeSeconds` | double | no | range 0.0..; model default `0` | The duration of the crawler's most recent run, in seconds. |
| `MedianRuntimeSeconds` | double | no | range 0.0..; model default `0` | The median duration of this crawler's runs, in seconds. |
| `TablesCreated` | integer | no | range 0..; model default `0` | The number of tables created by this crawler. |
| `TablesUpdated` | integer | no | range 0..; model default `0` | The number of tables updated by this crawler. |
| `TablesDeleted` | integer | no | range 0..; model default `0` | The number of tables deleted by this crawler. |
| `AssetsCreated` | integer | no | range 0..; model default `0` | The number of assets created by this crawler. |
| `AssetsUpdated` | integer | no | range 0..; model default `0` | The number of assets updated by this crawler. |
| `AssetsDeleted` | integer | no | range 0..; model default `0` | The number of assets deleted by this crawler. |

### CrawlerNodeDetails

- Kind: structure
- The details of a Crawler node present in the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Crawls` | list<[Crawl](shapes-1.md#crawl)> | no |  | A list of crawls represented by the crawl node. |

### CrawlerNotRunningException

- Kind: structure (error, client)
- The specified crawler is not running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### CrawlerProvisioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `PROVISIONED` |  |
| `FAILED` |  |

### CrawlerRunningException

- Kind: structure (error, client)
- The operation cannot be performed because the crawler is already running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### CrawlerState

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `RUNNING` |  |
| `STOPPING` |  |

### CrawlerStoppingException

- Kind: structure (error, client)
- The specified crawler is stopping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### CreateCsvClassifierRequest

- Kind: structure
- Specifies a custom CSV classifier for `CreateClassifier` to create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `Delimiter` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what separates each column entry in the row. |
| `QuoteSymbol` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what combines content into a single column value. Must be different from the column delimiter. |
| `ContainsHeader` | [CsvHeaderOption](shapes-1.md#csvheaderoption) | no |  | Indicates whether the CSV file contains a header. |
| `Header` | list<string> | no |  | A list of strings representing column names. |
| `DisableValueTrimming` | boolean | no |  | Specifies not to trim values before identifying the type of column values. The default value is true. |
| `AllowSingleColumn` | boolean | no |  | Enables the processing of files that contain only one column. |
| `CustomDatatypeConfigured` | boolean | no |  | Enables the configuration of custom datatypes. |
| `CustomDatatypes` | list<string> | no |  | Creates a list of supported custom datatypes. |
| `Serde` | [CsvSerdeOption](shapes-1.md#csvserdeoption) | no |  | Sets the SerDe for processing CSV in the classifier, which will be applied in the Data Catalog. Valid values are `OpenCSVSerDe`, `LazySimpleSerDe`, and `None`. You can specify the `None` value when you want the crawler to do the detection. |

### CreateGrokClassifierRequest

- Kind: structure
- Specifies a `grok` classifier for `CreateClassifier` to create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Classification` | string | yes |  | An identifier of the data format that the classifier matches, such as Twitter, JSON, Omniture logs, Amazon CloudWatch Logs, and so on. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the new classifier. |
| `GrokPattern` | string | yes | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\t]*$` | The grok pattern used by this classifier. |
| `CustomPatterns` | string | no | length 0..16000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Optional custom grok patterns used by this classifier. |

### CreateJsonClassifierRequest

- Kind: structure
- Specifies a JSON classifier for `CreateClassifier` to create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `JsonPath` | string | yes |  | A `JsonPath` string defining the JSON data for the classifier to classify. Glue supports a subset of JsonPath, as described in [Writing JsonPath Custom Classifiers](https://docs.aws.amazon.com/glue/latest/dg/custom-classifier.html#custom-classifier-json). |

### CreateXMLClassifierRequest

- Kind: structure
- Specifies an XML classifier for `CreateClassifier` to create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Classification` | string | yes |  | An identifier of the data format that the classifier matches. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `RowTag` | string | no |  | The XML tag designating the element that contains each record in an XML document being parsed. This can't identify a self-closing element (closed by `/>`). An empty row element that contains only attributes can be parsed as long as it ends with a closing tag (for example, `<row item_a="A" item_b="B"></row>` is okay, but `<row item_a="A" item_b="B" />` is not). |

### CsvClassifier

- Kind: structure
- A classifier for custom `CSV` content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `CreationTime` | timestamp | no |  | The time that this classifier was registered. |
| `LastUpdated` | timestamp | no |  | The time that this classifier was last updated. |
| `Version` | long | no | model default `0` | The version of this classifier. |
| `Delimiter` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what separates each column entry in the row. |
| `QuoteSymbol` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what combines content into a single column value. It must be different from the column delimiter. |
| `ContainsHeader` | [CsvHeaderOption](shapes-1.md#csvheaderoption) | no |  | Indicates whether the CSV file contains a header. |
| `Header` | list<string> | no |  | A list of strings representing column names. |
| `DisableValueTrimming` | boolean | no |  | Specifies not to trim values before identifying the type of column values. The default value is `true`. |
| `AllowSingleColumn` | boolean | no |  | Enables the processing of files that contain only one column. |
| `CustomDatatypeConfigured` | boolean | no |  | Enables the custom datatype to be configured. |
| `CustomDatatypes` | list<string> | no |  | A list of custom datatypes including "BINARY", "BOOLEAN", "DATE", "DECIMAL", "DOUBLE", "FLOAT", "INT", "LONG", "SHORT", "STRING", "TIMESTAMP". |
| `Serde` | [CsvSerdeOption](shapes-1.md#csvserdeoption) | no |  | Sets the SerDe for processing CSV in the classifier, which will be applied in the Data Catalog. Valid values are `OpenCSVSerDe`, `LazySimpleSerDe`, and `None`. You can specify the `None` value when you want the crawler to do the detection. |

### CsvHeaderOption

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `PRESENT` |  |
| `ABSENT` |  |

### CsvSerdeOption

- Kind: enum

| Value | Description |
|---|---|
| `OpenCSVSerDe` |  |
| `LazySimpleSerDe` |  |
| `None` |  |

### CustomEntityType

- Kind: structure
- An object representing a custom pattern for detecting sensitive data across the columns and rows of your structured data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the custom pattern that allows it to be retrieved or deleted later. This name must be unique per Amazon Web Services account. |
| `RegexString` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A regular expression string that is used for detecting sensitive data in a custom pattern. |
| `ContextWords` | list<string> | no | length 1..20 | A list of context words. If none of these context words are found within the vicinity of the regular expression the data will not be detected as sensitive data.<br>If no context words are passed only a regular expression is checked. |

### DDBELTCatalogAdditionalOptions

- Kind: structure
- Specifies additional options for DynamoDB ELT catalog operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamodbExport` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the DynamoDB export configuration for the ELT operation. |
| `DynamodbUnnestDDBJson` | boolean | no | model default `false` | Specifies whether to unnest DynamoDB JSON format. When set to `true`, nested JSON structures in DynamoDB items are flattened. |

### DQCompositeRuleEvaluationMethod

- Kind: enum

| Value | Description |
|---|---|
| `COLUMN` |  |
| `ROW` |  |

### DQResultsPublishingOptions

- Kind: structure
- Options to configure how your data quality evaluation results are published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationContext` | string | no | pattern `^[A-Za-z0-9_-]*$` | The context of the evaluation. |
| `ResultsS3Prefix` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 prefix prepended to the results. |
| `CloudWatchMetricsEnabled` | boolean | no |  | Enable metrics for your data quality results. |
| `ResultsPublishingEnabled` | boolean | no |  | Enable publishing for your data quality results. |

### DQStopJobOnFailureOptions

- Kind: structure
- Options to configure how your job will stop if your data quality evaluation fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StopJobOnFailureTiming` | [DQStopJobOnFailureTiming](shapes-1.md#dqstopjobonfailuretiming) | no |  | When to stop job if your data quality evaluation fails. Options are Immediate or AfterDataLoad. |

### DQStopJobOnFailureTiming

- Kind: enum

| Value | Description |
|---|---|
| `Immediate` |  |
| `AfterDataLoad` |  |

### DQTransformOutput

- Kind: enum

| Value | Description |
|---|---|
| `PrimaryInput` |  |
| `EvaluationResults` |  |

### DataFormat

- Kind: enum

| Value | Description |
|---|---|
| `AVRO` |  |
| `JSON` |  |
| `PROTOBUF` |  |

### DataLakeAccessProperties

- Kind: structure
- Input properties to configure data lake access for your catalog resource in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakeAccess` | boolean | no | model default `false` | Turns on or off data lake access for Apache Spark applications that access Amazon Redshift databases in the Data Catalog from any non-Redshift engine, such as Amazon Athena, Amazon EMR, or Glue ETL. |
| `DataTransferRole` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | A role that will be assumed by Glue for transferring data into/out of the staging bucket during a query. |
| `KmsKey` | string | no |  | An encryption key that will be used for the staging bucket that will be created along with the catalog. |
| `CatalogType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies a federated catalog type for the native catalog resource. The currently supported type is `aws:redshift`. |

### DataLakeAccessPropertiesOutput

- Kind: structure
- The output properties of the data lake access configuration for your catalog resource in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakeAccess` | boolean | no | model default `false` | Turns on or off data lake access for Apache Spark applications that access Amazon Redshift databases in the Data Catalog. |
| `DataTransferRole` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | A role that will be assumed by Glue for transferring data into/out of the staging bucket during a query. |
| `KmsKey` | string | no |  | An encryption key that will be used for the staging bucket that will be created along with the catalog. |
| `ManagedWorkgroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The managed Redshift Serverless compute name that is created for your catalog resource. |
| `ManagedWorkgroupStatus` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The managed Redshift Serverless compute status. |
| `RedshiftDatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The default Redshift database resource name in the managed compute. |
| `StatusMessage` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A message that gives more detailed information about the managed workgroup status. |
| `CatalogType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies a federated catalog type for the native catalog resource. The currently supported type is `aws:redshift`. |

### DataLakePrincipal

- Kind: structure
- The Lake Formation principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakePrincipalIdentifier` | string | no | length 1..255 | An identifier for the Lake Formation principal. |

### DataOperation

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `WRITE` |  |

### DataQualityAggregatedMetrics

- Kind: structure
- A summary of metrics showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalRowsProcessed` | double | no |  | The total number of rows that were processed during the data quality evaluation. |
| `TotalRowsPassed` | double | no |  | The total number of rows that passed all applicable data quality rules. |
| `TotalRowsFailed` | double | no |  | The total number of rows that failed one or more data quality rules. |
| `TotalRulesProcessed` | double | no |  | The total number of data quality rules that were evaluated. |
| `TotalRulesPassed` | double | no |  | The total number of data quality rules that passed their evaluation criteria. |
| `TotalRulesFailed` | double | no |  | The total number of data quality rules that failed their evaluation criteria. |

### DataQualityEncryption

- Kind: structure
- Specifies how Data Quality assets in your account should be encrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataQualityEncryptionMode` | [DataQualityEncryptionMode](shapes-1.md#dataqualityencryptionmode) | no |  | The encryption mode to use for encrypting Data Quality assets. These assets include data quality rulesets, results, statistics, anomaly detection models and observations.<br>Valid values are `SSEKMS` for encryption using a customer-managed KMS key, or `DISABLED`. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data. |

### DataQualityEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SSE-KMS` |  |

### DataQualityEngine

- Kind: enum

| Value | Description |
|---|---|
| `SPARK` |  |
| `PYTHON` |  |

### DataQualityEvaluationConfigDataSource

- Kind: structure
- The data source that a data quality evaluation configuration applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueTables` | [DataQualityEvaluationConfigGlueTables](shapes-1.md#dataqualityevaluationconfiggluetables) | no |  | The Glue Data Catalog tables that the configuration applies to. |

### DataQualityEvaluationConfigGlueTables

- Kind: structure
- Identifies the Glue Data Catalog tables that a data quality evaluation configuration applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the Glue Data Catalog. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database name in the Glue Data Catalog. |
| `TableNamePattern` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | For the `CATALOG` and `DATABASE` levels, a glob pattern, such as `orders_*`, that selects tables. If you don't specify a pattern, every table at the level is in scope. For the `TABLE` level, the name of the table. |
| `PreProcessingQuery` | string | no | length 0..51200; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | SQL Query of SparkSQL format that can be used to pre-process the data for the table in Glue Data Catalog, before running the Data Quality Operation.<br>For the `CATALOG` and `DATABASE` levels, use the `{{DATABASE_NAME}}` and `{{TABLE_NAME}}` placeholders, which are filled in for each table. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to the Glue Data Catalog. |
| `AdditionalOptions` | map<string, string> | no | length 1..10 | Options for reading the table. The following keys are supported:<br>- `pushDownPredicate`: to filter on partitions without having to list and read all the files in your dataset.<br>- `catalogPartitionPredicate`: to use server-side partition pruning using partition indexes in the Glue Data Catalog. |

### DataQualityEvaluationConfigLevel

- Kind: enum

| Value | Description |
|---|---|
| `CATALOG` |  |
| `DATABASE` |  |
| `TABLE` |  |

### DataQualityEvaluationConfigListGlueTables

- Kind: structure
- Identifies the Glue Data Catalog tables that a data quality evaluation configuration applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the Glue Data Catalog. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database name in the Glue Data Catalog. |
| `TableNamePattern` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | For the `CATALOG` and `DATABASE` levels, a glob pattern, such as `orders_*`, that selects tables. If you don't specify a pattern, every table at the level is in scope. For the `TABLE` level, the name of the table. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
