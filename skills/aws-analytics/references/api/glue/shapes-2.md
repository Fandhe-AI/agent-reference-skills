---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 2/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L33064-L33074 (shape `HyperTargetCompressionType`, lines 33064-33074 of the model file, verbatim):

```json
    "com.amazonaws.glue#HyperTargetCompressionType": {
      "type": "enum",
      "members": {
        "UNCOMPRESSED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "uncompressed"
          }
        }
      }
    },
```

## Options / Props

### AssetsExport

- Kind: structure
- The export setting for asset metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether asset metadata is exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |

### AthenaConnectorSource

- Kind: structure
- Specifies a connector to an Amazon Athena data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection that is associated with the connector. |
| `ConnectorName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of a connector that assists with accessing the data store in Glue Studio. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of connection, such as marketplace.athena or custom.athena, designating a connection to an Amazon Athena data store. |
| `ConnectionTable` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the data source. |
| `SchemaName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the Cloudwatch log group to read from. For example, `/aws-glue/jobs/output`. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the custom Athena source. |

### BatchStopJobRunError

- Kind: structure
- Records an error that occurred when attempting to stop a specified job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition that is used in the job run in question. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The `JobRunId` of the job run in question. |
| `ErrorDetail` | [ErrorDetail](shapes-2.md#errordetail) | no |  | Specifies details about the error that was encountered. |

### BatchUpdatePartitionFailureEntry

- Kind: structure
- Contains information about a batch update partition error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionValueList` | list<string> | no | length 0..100 | A list of values defining the partitions. |
| `ErrorDetail` | [ErrorDetail](shapes-2.md#errordetail) | no |  | The details about the batch update partition error. |

### CatalogDeltaSource

- Kind: structure
- Specifies a Delta Lake data source that is registered in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Delta Lake data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalDeltaOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Delta Lake source. |

### CatalogHudiSource

- Kind: structure
- Specifies a Hudi data source that is registered in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Hudi data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalHudiOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Hudi source. |

### CatalogIcebergSource

- Kind: structure
- Specifies an Apache Iceberg data source that is registered in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Iceberg data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalIcebergOptions` | map<string, string> | no |  | Specifies additional connection options for the Iceberg data source. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Iceberg source. |

### CatalogSource

- Kind: structure
- Specifies a data store in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `PartitionPredicate` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Partitions satisfying this predicate are deleted. Files within the retention period in these partitions are not deleted. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the catalog source. |

### ColumnError

- Kind: structure
- Encapsulates a column name that failed and the reason for failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column that failed. |
| `Error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | An error message with the reason for the failure of an operation. |

### ConnectorDataSource

- Kind: structure
- Specifies a source generated with standard connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of this source node. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The `connectionType`, as provided to the underlying Glue library. This node type supports the following connection types:<br>- `opensearch`<br>- `azuresql`<br>- `azurecosmos`<br>- `bigquery`<br>- `saphana`<br>- `teradata`<br>- `vertica` |
| `Data` | map<string, string> | yes |  | A map specifying connection options for the node. You can find standard connection options for the corresponding connection type in the [Connection parameters](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-connect.html) section of the Glue documentation. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for this source. |

### CrawlsFilter

- Kind: structure
- A list of fields, comparators and value that you can use to filter the crawler runs for a specified crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [FieldName](shapes-2.md#fieldname) | no |  | A key used to filter the crawler runs for a specified crawler. Valid values for each of the field names are:<br>- `CRAWL_ID`: A string representing the UUID identifier for a crawl.<br>- `STATE`: A string representing the state of the crawl.<br>- `START_TIME` and `END_TIME`: The epoch timestamp in milliseconds.<br>- `DPU_HOUR`: The number of data processing unit (DPU) hours used for the crawl. |
| `FilterOperator` | [FilterOperator](shapes-2.md#filteroperator) | no |  | A defined comparator that operates on the value. The available operators are:<br>- `GT`: Greater than.<br>- `GE`: Greater than or equal to.<br>- `LT`: Less than.<br>- `LE`: Less than or equal to.<br>- `EQ`: Equal to.<br>- `NE`: Not equal to. |
| `FieldValue` | string | no |  | The value provided for comparison on the crawl field. |

### CustomCode

- Kind: structure
- Specifies a transform that uses custom code you provide to perform the data transformation. The output is a collection of DynamicFrames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1.. | The data inputs identified by their node names. |
| `Code` | string | yes | pattern `^[\s\S]*$` | The custom code that is used to perform the data transformation. |
| `ClassName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name defined for the custom code node class. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the custom code transform. |

### DDBELTConnectionOptions

- Kind: structure
- Specifies connection options for DynamoDB ELT (Extract, Load, Transform) operations. This structure contains configuration parameters for connecting to and extracting data from DynamoDB tables using the ELT connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamodbExport` | [DdbExportType](shapes-2.md#ddbexporttype) | no |  | Specifies the export type for DynamoDB data extraction. This parameter determines how data is exported from the DynamoDB table during the ELT process. |
| `DynamodbUnnestDDBJson` | boolean | no | model default `false` | A boolean value that specifies whether to unnest DynamoDB JSON format during data extraction. When set to `true`, the connector will flatten nested JSON structures from DynamoDB items. When set to `false`, the original DynamoDB JSON structure is preserved. |
| `DynamodbTableArn` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Resource Name (ARN) of the DynamoDB table to extract data from. This parameter specifies the source table for the ELT operation. |
| `DynamodbS3Bucket` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the Amazon S3 bucket used for intermediate storage during the DynamoDB ELT process. This bucket is used to temporarily store exported DynamoDB data before it is processed by the ELT job. |
| `DynamodbS3Prefix` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The S3 object key prefix for files stored in the intermediate S3 bucket during the DynamoDB ELT process. This prefix helps organize and identify the temporary files created during data extraction. |
| `DynamodbS3BucketOwner` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Web Services account ID of the owner of the S3 bucket specified in `DynamodbS3Bucket`. This parameter is required when the S3 bucket is owned by a different Amazon Web Services account than the one running the ELT job, enabling cross-account access to the intermediate storage bucket. |
| `DynamodbStsRoleArn` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Resource Name (ARN) of the Amazon Web Services Security Token Service (STS) role to assume for accessing DynamoDB and S3 resources during the ELT operation. This role must have the necessary permissions to read from the DynamoDB table and write to the intermediate S3 bucket. |

### DataCatalogEncryptionSettings

- Kind: structure
- Contains configuration information for maintaining Data Catalog security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionAtRest` | [EncryptionAtRest](shapes-2.md#encryptionatrest) | no |  | Specifies the encryption-at-rest configuration for the Data Catalog. |
| `ConnectionPasswordEncryption` | [ConnectionPasswordEncryption](shapes-1.md#connectionpasswordencryption) | no |  | When connection password protection is enabled, the Data Catalog uses a customer-provided key to encrypt the password as part of `CreateConnection` or `UpdateConnection` and store it in the `ENCRYPTED_PASSWORD` field in the connection properties. You can enable catalog encryption or only password encryption. |

### DataQualityAnalyzerResult

- Kind: structure
- Describes the result of the evaluation of a data quality analyzer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality analyzer. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | A description of the data quality analyzer. |
| `EvaluationMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | An evaluation message. |
| `EvaluatedMetrics` | map<string, double> | no | sensitive | A map of metrics associated with the evaluation of the analyzer. |
| `EvaluatedDistributions` | map<string, [DistributionData](shapes-2.md#distributiondata)> | no | sensitive | A map of distribution metrics associated with the evaluation of the analyzer. |

### DataQualityEvaluationConfigListDataSource

- Kind: structure
- The data source that a data quality evaluation configuration applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueTables` | [DataQualityEvaluationConfigListGlueTables](shapes-1.md#dataqualityevaluationconfiglistgluetables) | no |  | The Glue Data Catalog tables that the configuration applies to. |

### DataQualityEvaluationConfigListDetails

- Kind: structure
- Describes a data quality evaluation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | The evaluation run mode of the configuration's results, which is `EVALUATION_CONFIG`. |
| `CreatedOn` | timestamp | no |  | The time when the configuration was created. |
| `LastModifiedOn` | timestamp | no |  | The time when the configuration was last modified. |
| `Level` | [DataQualityEvaluationConfigLevel](shapes-1.md#dataqualityevaluationconfiglevel) | no |  | The Glue Data Catalog hierarchical level that the configuration applies to. |
| `DataSource` | [DataQualityEvaluationConfigListDataSource](shapes-2.md#dataqualityevaluationconfiglistdatasource) | no |  | The catalog, database, or table that the configuration applies to. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality ruleset that tables are evaluated with. |
| `ManagedRulesetName` | [DataQualityEvaluationConfigManagedRuleset](shapes-2.md#dataqualityevaluationconfigmanagedruleset) | no |  | The built-in ruleset that tables are evaluated with. |
| `PauseRuns` | boolean | no |  | Specifies whether evaluations are paused. |

### DataQualityEvaluationConfigManagedRuleset

- Kind: enum

| Value | Description |
|---|---|
| `SIMPLE` |  |
| `ADVANCED` |  |

### DataQualityEvaluationConfigTrigger

- Kind: enum

| Value | Description |
|---|---|
| `ONCE` |  |
| `SCHEDULE` |  |
| `METADATA_CHANGE` |  |

### DataQualityEvaluationRunMode

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `EVALUATION_CONFIG` |  |

### DataQualityExport

- Kind: structure
- The export setting for data quality results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether data quality results are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |

### DataQualityGlueTable

- Kind: structure
- The database and table in the Glue Data Catalog that is used for input or output data for Data Quality Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database name in the Glue Data Catalog. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A table name in the Glue Data Catalog. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the Glue Data Catalog. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to the Glue Data Catalog. |
| `AdditionalOptions` | map<string, string> | no | length 1..10 | Additional options for the table. Currently there are two keys supported:<br>- `pushDownPredicate`: to filter on partitions without having to list and read all the files in your dataset.<br>- `catalogPartitionPredicate`: to use server-side partition pruning using partition indexes in the Glue Data Catalog. |
| `PreProcessingQuery` | string | no | length 0..51200; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | SQL Query of SparkSQL format that can be used to pre-process the data for the table in Glue Data Catalog, before running the Data Quality Operation. |

### DataQualityMetricValues

- Kind: structure
- Describes the data quality metric value according to the analysis of historical data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActualValue` | double | no |  | The actual value of the data quality metric. |
| `ExpectedValue` | double | no |  | The expected value of the data quality metric according to the analysis of historical data. |
| `LowerLimit` | double | no |  | The lower limit of the data quality metric value according to the analysis of historical data. |
| `UpperLimit` | double | no |  | The upper limit of the data quality metric value according to the analysis of historical data. |

### DataQualityModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### DataQualityResultDescription

- Kind: structure
- Describes a data quality result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique result ID for this data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The table name associated with the data quality result. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job name associated with the data quality result. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job run ID associated with the data quality result. |
| `StartedOn` | timestamp | no |  | The time that the run started for this data quality result. |

### DataQualityResultFilterCriteria

- Kind: structure
- Criteria used to return data quality results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | Filter results by the specified data source. For example, retrieving all results for an Glue table. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Filter results by the specified job name. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Filter results by the specified job run ID. |
| `StartedAfter` | timestamp | no |  | Filter results by runs that started after this time. |
| `StartedBefore` | timestamp | no |  | Filter results by runs that started before this time. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | Filter results by how their evaluation run started: `ON_DEMAND` or `EVALUATION_CONFIG`. Results that no evaluation run produced match neither value. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Filter results by the evaluation configuration name which started the evaluation run. |

### DataQualityResultsV2Description

- Kind: structure
- Describes a data quality result returned by `ListDataQualityResultsV2`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique result ID for this data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The table associated with the data quality result, if any. |
| `ResultPublishedOn` | timestamp | no |  | The date and time when this data quality result was published. |
| `Dimensions` | map<string, string> | no | length 1..10 | A map of platform-specific identifiers, such as cluster, application, workgroup, or project IDs, that identify where the data quality evaluation ran. |
| `EvaluationContext` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The evaluation context for the data quality result. This value identifies a specific data quality result, or a series of related results, within a run. |
| `Descriptors` | map<string, string> | no | length 0..10 | A map of user-provided descriptors that add contextual metadata and configuration to the data quality result, such as database name, table name, team, or environment. |

### DataQualityResultsV2FilterCriteria

- Kind: structure
- Describes the criteria used to filter the data quality results returned by `ListDataQualityResultsV2`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The data source used to filter the results. For example, you can retrieve all results for an Glue table. `DatabaseName` and `TableName` are required. If you omit `CatalogId`, the catalog of the calling account is used.<br>When you filter by data source, a page of results can be empty but still include a `NextToken`. Keep requesting pages until `NextToken` is absent. |
| `PublishedAfter` | timestamp | no |  | The time after which to include published results. |
| `PublishedBefore` | timestamp | no |  | The time before which to include published results. |
| `Dimensions` | map<string, string> | no | length 1..10 | The platform dimensions to filter results by. |
| `EvaluationContext` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The evaluation context to filter results by. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | Filter results by how their evaluation run started: `ON_DEMAND` or `EVALUATION_CONFIG`. Results that no evaluation run produced match neither value. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Filter results by the evaluation configuration name which started the evaluation run. |

### DataQualityRuleRecommendationRunAdditionalRunOptions

- Kind: structure
- Additional run options you can specify for a recommendation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomLogGroupPrefix` | string | no |  | A custom prefix for the CloudWatch log group names. When specified, recommendation run logs are written to `<CustomLogGroupPrefix>/error` and `<CustomLogGroupPrefix>/output` instead of the default `/aws-glue/data-quality/error` and `/aws-glue/data-quality/output` log groups. |

### DataQualityRuleRecommendationRunFilter

- Kind: structure
- A filter for listing data quality recommendation runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | yes |  | Filter based on a specified data source (Glue table). |
| `StartedBefore` | timestamp | no |  | Filter based on time for results started before provided time. |
| `StartedAfter` | timestamp | no |  | Filter based on time for results started after provided time. |

### DataQualityRuleResult

- Kind: structure
- Describes the result of the evaluation of a data quality rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality rule. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | A description of the data quality rule. |
| `EvaluationMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | An evaluation message. |
| `Result` | [DataQualityRuleResultStatus](shapes-2.md#dataqualityruleresultstatus) | no |  | A pass or fail status for the rule. |
| `EvaluatedMetrics` | map<string, double> | no | sensitive | A map of metrics associated with the evaluation of the rule. |
| `EvaluatedRule` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | The evaluated rule. |
| `RuleMetrics` | map<string, double> | no | sensitive | A map containing metrics associated with the evaluation of the rule based on row-level results. |
| `Labels` | map<string, string> | no |  | A map containing labels assigned to the data quality rule. |

### DataQualityRuleResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASS` |  |
| `FAIL` |  |
| `ERROR` |  |

### DataQualityRuleResultsOptions

- Kind: structure
- The configuration for writing data quality rule results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WriteDataQualityRuleResultsEnabled` | boolean | no |  | Set to true to write data quality rule results. |
| `CatalogTableConfig` | [CatalogTableConfigOptions](shapes-1.md#catalogtableconfigoptions) | no |  | The Glue Data Catalog table configuration for storing the rule results. |

### DataQualityRulesetEvaluationRunFilter

- Kind: structure
- The filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | yes |  | Filter based on a data source (an Glue table) associated with the run. |
| `StartedBefore` | timestamp | no |  | Filter results by runs that started before this time. |
| `StartedAfter` | timestamp | no |  | Filter results by runs that started after this time. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Filter results by the name of the ruleset. |

### DataQualityRulesetFilterCriteria

- Kind: structure
- The criteria used to filter data quality rulesets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset filter criteria. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description of the ruleset filter criteria. |
| `CreatedBefore` | timestamp | no |  | Filter on rulesets created before this date. |
| `CreatedAfter` | timestamp | no |  | Filter on rulesets created after this date. |
| `LastModifiedBefore` | timestamp | no |  | Filter on rulesets last modified before this date. |
| `LastModifiedAfter` | timestamp | no |  | Filter on rulesets last modified after this date. |
| `TargetTable` | [DataQualityTargetTable](shapes-2.md#dataqualitytargettable) | no |  | The name and database name of the target table. |

### DataQualityRulesetListDetails

- Kind: structure
- Describes a data quality ruleset returned by `GetDataQualityRuleset`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality ruleset. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the data quality ruleset. |
| `CreatedOn` | timestamp | no |  | The date and time the data quality ruleset was created. |
| `LastModifiedOn` | timestamp | no |  | The date and time the data quality ruleset was last modified. |
| `TargetTable` | [DataQualityTargetTable](shapes-2.md#dataqualitytargettable) | no |  | An object representing an Glue table. |
| `RecommendationRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | When a ruleset was created from a recommendation run, this run ID is generated to link the two together. |
| `RuleCount` | integer | no |  | The number of rules in the ruleset. |

### DataQualityTargetTable

- Kind: structure
- An object representing an Glue table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the Glue table exists. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog id where the Glue table exists. |

### DataQualityTelemetry

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VcpuHours` | double | no |  |  |
| `FlagsEnabled` | map<string, string> | no | length 0..30 |  |
| `LibraryVersion` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` |  |
| `SparkVersion` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` |  |
| `HostRuntimeVersion` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` |  |
| `Engine` | [DataQualityEngine](shapes-1.md#dataqualityengine) | no |  |  |

### DataSource

- Kind: structure
- A data source (an Glue table) for which you want data quality results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueTable` | [GlueTable](shapes-2.md#gluetable) | no |  | An Glue table. |
| `DataQualityGlueTable` | [DataQualityGlueTable](shapes-2.md#dataqualitygluetable) | no |  | An Glue table for Data Quality Operations. |

### DatabaseAttributes

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `TARGET_DATABASE` |  |

### DatabaseIdentifier

- Kind: structure
- A structure that describes a target database for resource linking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database. |
| `Region` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Region of the target database. |

### Datatype

- Kind: structure
- A structure representing the datatype of the value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[A-Za-z0-9_-]*$` | The datatype of the value. |
| `Label` | string | yes | pattern `^[A-Za-z0-9_-]*$` | A label assigned to the datatype. |

### DateColumnStatisticsData

- Kind: structure
- Defines column statistics supported for timestamp data columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumValue` | timestamp | no |  | The lowest value in the column. |
| `MaximumValue` | timestamp | no |  | The highest value in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |
| `NumberOfDistinctValues` | long | yes | range 0..; model default `0` | The number of distinct values in a column. |

### DdbExportType

- Kind: enum

| Value | Description |
|---|---|
| `ddb` |  |
| `s3` |  |

### DecimalColumnStatisticsData

- Kind: structure
- Defines column statistics supported for fixed-point number data columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumValue` | [DecimalNumber](shapes-2.md#decimalnumber) | no |  | The lowest value in the column. |
| `MaximumValue` | [DecimalNumber](shapes-2.md#decimalnumber) | no |  | The highest value in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |
| `NumberOfDistinctValues` | long | yes | range 0..; model default `0` | The number of distinct values in a column. |

### DecimalNumber

- Kind: structure
- Contains a numeric value in decimal format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnscaledValue` | blob | yes |  | The unscaled numeric value. |
| `Scale` | integer | yes | model default `0` | The scale that determines where the decimal point falls in the unscaled value. |

### DeleteBehavior

- Kind: enum

| Value | Description |
|---|---|
| `LOG` |  |
| `DELETE_FROM_DATABASE` |  |
| `DEPRECATE_IN_DATABASE` |  |

### DeltaTarget

- Kind: structure
- Specifies a Delta data store to crawl one or more Delta tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeltaTables` | list<string> | no |  | A list of the Amazon S3 paths to the Delta tables. |
| `ConnectionName` | string | no |  | The name of the connection to use to connect to the Delta table target. |
| `WriteManifest` | boolean | no |  | Specifies whether to write the manifest files to the Delta table path. |
| `CreateNativeDeltaTable` | boolean | no |  | Specifies whether the crawler will create native tables, to allow integration with query engines that support querying of the Delta transaction log directly. |

### DeltaTargetCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `uncompressed` |  |
| `snappy` |  |

### DevEndpointCustomLibraries

- Kind: structure
- Custom libraries to be loaded into a development endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtraPythonLibsS3Path` | string | no |  | The paths to one or more Python libraries in an Amazon Simple Storage Service (Amazon S3) bucket that should be loaded in your `DevEndpoint`. Multiple values must be complete paths separated by a comma.<br>Note:<br>You can only use pure Python libraries with a `DevEndpoint`. Libraries that rely on C extensions, such as the [pandas](http://pandas.pydata.org/) Python data analysis library, are not currently supported. |
| `ExtraJarsS3Path` | string | no |  | The path to one or more Java `.jar` files in an S3 bucket that should be loaded in your `DevEndpoint`.<br>Note:<br>You can only use pure Java/Scala libraries with a `DevEndpoint`. |

### DistributionData

- Kind: structure
- The distribution data for a statistic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BinEdges` | list<string> | no |  | The bin edge values for the distribution. |
| `Count` | list<integer> | no |  | The frequency count for each bin in the distribution. |
| `DataType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the column for the distribution. |
| `NullCount` | integer | no |  | The number of rows with a null value in the column. Null values are not included in any bin. |
| `TailCount` | integer | no |  | The number of rows in values that are not included in the bins because they are less frequent than the values returned. Applies only to value distributions. |

### DistributionResultsOptions

- Kind: structure
- The configuration for writing distribution results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WriteDistributionResultsEnabled` | boolean | no |  | Set to true to write distribution results. |
| `CatalogTableConfig` | [CatalogTableConfigOptions](shapes-1.md#catalogtableconfigoptions) | no |  | The Glue Data Catalog table configuration for storing the distribution results. |

### DoubleColumnStatisticsData

- Kind: structure
- Defines column statistics supported for floating-point number data columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumValue` | double | no | model default `0` | The lowest value in the column. |
| `MaximumValue` | double | no | model default `0` | The highest value in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |
| `NumberOfDistinctValues` | long | yes | range 0..; model default `0` | The number of distinct values in a column. |

### DropDuplicates

- Kind: structure
- Specifies a transform that removes rows of repeating data from a data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Columns` | list<list<string>> | no |  | The name of the columns to be merged or removed if repeating. |

### DropFields

- Kind: structure
- Specifies a transform that chooses the data property keys that you want to drop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Paths` | list<list<string>> | yes |  | A JSON path to a variable in the data structure. |

### DynamoDBCatalogSource

- Kind: structure
- Specifies a DynamoDB data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `PitrEnabled` | boolean | no |  | Specifies whether Point-in-Time Recovery (PITR) is enabled for the DynamoDB table. When set to `true`, allows reading from a specific point in time. The default value is `false`. |
| `AdditionalOptions` | [DDBELTCatalogAdditionalOptions](shapes-1.md#ddbeltcatalogadditionaloptions) | no |  | Specifies additional connection options for the DynamoDB data source. |

### DynamoDBELTConnectorSource

- Kind: structure
- Specifies a DynamoDB ELT connector source for extracting data from DynamoDB tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the DynamoDB ELT connector source. |
| `ConnectionOptions` | [DDBELTConnectionOptions](shapes-2.md#ddbeltconnectionoptions) | no |  | The connection options for the DynamoDB ELT connector source. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the DynamoDB ELT connector source. |

### DynamoDBTarget

- Kind: structure
- Specifies an Amazon DynamoDB table to crawl.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The name of the DynamoDB table to crawl. |
| `scanAll` | boolean | no |  | Indicates whether to scan all the records, or to sample rows from the table. Scanning all the records can take a long time when the table is not a high throughput table.<br>A value of `true` means to scan all records, while a value of `false` means to sample the records. If no value is specified, the value defaults to `true`. |
| `scanRate` | double | no |  | The percentage of the configured read capacity units to use by the Glue crawler. Read capacity units is a term defined by DynamoDB, and is a numeric value that acts as rate limiter for the number of reads that can be performed on that table per second.<br>The valid values are null or a value between 0.1 to 1.5. A null value is used when user does not provide a value, and defaults to 0.5 of the configured Read Capacity Unit (for provisioned tables), or 0.25 of the max configured Read Capacity Unit (for tables using on-demand mode). |

### Edge

- Kind: structure
- An edge represents a directed connection between two Glue components that are part of the workflow the edge belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique of the node within the workflow where the edge starts. |
| `DestinationId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique of the node within the workflow where the edge ends. |

### EnableHybridValues

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |

### EncryptionAtRest

- Kind: structure
- Specifies the encryption-at-rest configuration for the Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogEncryptionMode` | [CatalogEncryptionMode](shapes-1.md#catalogencryptionmode) | yes |  | The encryption-at-rest mode for encrypting Data Catalog data. |
| `SseAwsKmsKeyId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the KMS key to use for encryption at rest. |
| `CatalogEncryptionServiceRole` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | The role that Glue assumes to encrypt and decrypt the Data Catalog objects on the caller's behalf. |

### Entity

- Kind: structure
- An entity supported by a given `ConnectionType`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityName` | string | no |  | The name of the entity. |
| `Label` | string | no |  | Label used for the entity. |
| `IsParentEntity` | boolean | no |  | A Boolean value which helps to determine whether there are sub objects that can be listed. |
| `Description` | string | no |  | A description of the entity. |
| `Category` | string | no |  | The type of entities that are present in the response. This value depends on the source connection. For example this is `SObjects` for Salesforce and `databases` or `schemas` or `tables` for sources like Amazon Redshift. |
| `CustomProperties` | map<string, string> | no |  | An optional map of keys which may be returned for an entity by a connector. |

### EntityNotFoundException

- Kind: structure (error, client)
- A specified entity does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |
| `FromFederationSource` | boolean | no |  | Indicates whether or not the exception relates to a federated source. |

### ErrorDetail

- Kind: structure
- Contains details about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The code associated with this error. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A message describing the error. |

### ErrorDetails

- Kind: structure
- An object containing error details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code for an error. |
| `ErrorMessage` | string | no |  | The error message for an error. |

### EvaluateDataQuality

- Kind: structure
- Specifies your data quality evaluation criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data quality evaluation. |
| `Inputs` | list<string> | yes | length 1..1 | The inputs of your data quality evaluation. |
| `Ruleset` | string | yes | length 1..65536; pattern `^([\u0020-\u007E\r\s\n])*$` | The ruleset for your data quality evaluation. |
| `Output` | [DQTransformOutput](shapes-1.md#dqtransformoutput) | no |  | The output of your data quality evaluation. |
| `PublishingOptions` | [DQResultsPublishingOptions](shapes-1.md#dqresultspublishingoptions) | no |  | Options to configure how your results are published. |
| `StopJobOnFailureOptions` | [DQStopJobOnFailureOptions](shapes-1.md#dqstopjobonfailureoptions) | no |  | Options to configure how your job will stop if your data quality evaluation fails. |

### EvaluateDataQualityMultiFrame

- Kind: structure
- Specifies your data quality evaluation criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data quality evaluation. |
| `Inputs` | list<string> | yes | length 1.. | The inputs of your data quality evaluation. The first input in this list is the primary data source. |
| `AdditionalDataSources` | map<string, string> | no |  | The aliases of all data sources except primary. |
| `Ruleset` | string | yes | length 1..65536; pattern `^([\u0020-\u007E\r\s\n])*$` | The ruleset for your data quality evaluation. |
| `PublishingOptions` | [DQResultsPublishingOptions](shapes-1.md#dqresultspublishingoptions) | no |  | Options to configure how your results are published. |
| `AdditionalOptions` | map<[AdditionalOptionKeys](shapes-1.md#additionaloptionkeys), string> | no |  | Options to configure runtime behavior of the transform. |
| `StopJobOnFailureOptions` | [DQStopJobOnFailureOptions](shapes-1.md#dqstopjobonfailureoptions) | no |  | Options to configure how your job will stop if your data quality evaluation fails. |

### EventBatchingCondition

- Kind: structure
- Batch condition that must be met (specified number of events received or batch time window expired) before EventBridge event trigger fires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | yes | range 1..100 | Number of events that must be received from Amazon EventBridge before EventBridge event trigger fires. |
| `BatchWindow` | integer | no | range 1..900 | Window of time in seconds after which EventBridge event trigger fires. Window starts when first event is received. |

### ExecutionAttempt

- Kind: structure
- A run attempt for a column statistics task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ExecutionStatus](shapes-2.md#executionstatus) | no |  | The status of the last column statistics task run. |
| `ColumnStatisticsTaskRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A task run ID for the last column statistics task run. |
| `ExecutionTimestamp` | timestamp | no |  | A timestamp when the last column statistics task run occurred. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An error message associated with the last column statistics task run. |

### ExecutionClass

- Kind: enum

| Value | Description |
|---|---|
| `FLEX` |  |
| `STANDARD` |  |

### ExecutionProperty

- Kind: structure
- An execution property of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConcurrentRuns` | integer | no | model default `0` | The maximum number of concurrent runs allowed for the job. The default is 1. An error is returned when this threshold is reached. The maximum value you can specify is controlled by a service limit. |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `STARTED` |  |

### ExistCondition

- Kind: enum

| Value | Description |
|---|---|
| `MUST_EXIST` |  |
| `NOT_EXIST` |  |
| `NONE` |  |

### ExportEncryptionConfiguration

- Kind: structure
- The encryption configuration for exported data catalog metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseAlgorithm` | string | no |  | The server-side encryption algorithm used for the exported data. Valid values are `AES256` and `aws:kms`. |
| `KmsKeyArn` | string | no | pattern `^arn:aws[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+$` | The ARN of the KMS key used to encrypt the exported data. |

### ExportLabelsTaskRunProperties

- Kind: structure
- Specifies configuration properties for an exporting labels task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputS3Path` | string | no |  | The Amazon Simple Storage Service (Amazon S3) path where you will export the labels. |

### ExportSetting

- Kind: enum
- The export setting for the data catalog.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ExportStatus

- Kind: enum
- The current status of the data catalog export.

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `FAILED` |  |

### FederatedDatabase

- Kind: structure
- A database that points to an entity outside the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | length 1..512; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the federated database. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to the external metastore. |
| `ConnectionType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of connection used to access the federated database, such as JDBC, ODBC, or other supported connection protocols. |

### FederatedResourceAlreadyExistsException

- Kind: structure (error, client)
- A federated resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message describing the problem. |
| `AssociatedGlueResource` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The associated Glue resource already exists. |

### FederatedTable

- Kind: structure
- A table that points to an entity outside the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | length 1..512; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the federated table. |
| `DatabaseIdentifier` | string | no | length 1..512; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the federated database. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to the external metastore. |
| `ConnectionType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of connection used to access the federated table, specifying the protocol or method for connecting to the external data source. |

### FederationSourceErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDeniedException` |  |
| `EntityNotFoundException` |  |
| `InvalidCredentialsException` |  |
| `InvalidInputException` |  |
| `InvalidResponseException` |  |
| `OperationTimeoutException` |  |
| `OperationNotSupportedException` |  |
| `InternalServiceException` |  |
| `PartialFailureException` |  |
| `ThrottlingException` |  |

### FederationSourceException

- Kind: structure (error, client)
- A federation source failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FederationSourceErrorCode` | [FederationSourceErrorCode](shapes-2.md#federationsourceerrorcode) | no |  | The error code of the problem. |
| `Message` | string | no |  | The message describing the problem. |

### FederationSourceRetryableException

- Kind: structure (error, client)
- A federation source failed, but the operation may be retried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### Field

- Kind: structure
- The `Field` object has information about the different properties associated with a field in the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no |  | A unique identifier for the field. |
| `Label` | string | no |  | A readable label used for the field. |
| `Description` | string | no |  | A description of the field. |
| `FieldType` | [FieldDataType](shapes-2.md#fielddatatype) | no |  | The type of data in the field. |
| `IsPrimaryKey` | boolean | no |  | Indicates whether this field can used as a primary key for the given entity. |
| `IsNullable` | boolean | no |  | Indicates whether this field can be nullable or not. |
| `IsRetrievable` | boolean | no |  | Indicates whether this field can be added in Select clause of SQL query or whether it is retrievable or not. |
| `IsFilterable` | boolean | no |  | Indicates whether this field can used in a filter clause (`WHERE` clause) of a SQL statement when querying data. |
| `IsPartitionable` | boolean | no |  | Indicates whether a given field can be used in partitioning the query made to SaaS. |
| `IsCreateable` | boolean | no |  | Indicates whether this field can be created as part of a destination write. |
| `IsUpdateable` | boolean | no |  | Indicates whether this field can be updated as part of a destination write. |
| `IsUpsertable` | boolean | no |  | Indicates whether this field can be upserted as part of a destination write. |
| `IsDefaultOnCreate` | boolean | no |  | Indicates whether this field is populated automatically when the object is created, such as a created at timestamp. |
| `SupportedValues` | list<string> | no |  | A list of supported values for the field. |
| `SupportedFilterOperators` | list<[FieldFilterOperator](shapes-2.md#fieldfilteroperator)> | no |  | Indicates the support filter operators for this field. |
| `ParentField` | string | no |  | A parent field name for a nested field. |
| `NativeDataType` | string | no |  | The data type returned by the SaaS API, such as “picklist” or “textarea” from Salesforce. |
| `CustomProperties` | map<string, string> | no |  | Optional map of keys which may be returned. |

### FieldDataType

- Kind: enum

| Value | Description |
|---|---|
| `INT` |  |
| `SMALLINT` |  |
| `BIGINT` |  |
| `FLOAT` |  |
| `LONG` |  |
| `DATE` |  |
| `BOOLEAN` |  |
| `MAP` |  |
| `ARRAY` |  |
| `STRING` |  |
| `TIMESTAMP` |  |
| `DECIMAL` |  |
| `BYTE` |  |
| `SHORT` |  |
| `DOUBLE` |  |
| `STRUCT` |  |
| `BINARY` |  |
| `UNION` |  |

### FieldDefinition

- Kind: structure
- Defines a field in an entity schema for REST connector data sources, specifying the field name and data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the field in the entity schema. |
| `FieldDataType` | [FieldDataType](shapes-2.md#fielddatatype) | yes |  | The data type of the field. |
| `ResponseDateFormat` | string | no |  | The format pattern for parsing date values from API responses. Required when the API uses a non-ISO-8601 format. Accepts Java `DateTimeFormatter` patterns (for example, `EEE, d MMM yyyy HH:mm:ss Z`), `EPOCH_SECONDS` for Unix epoch seconds, or `EPOCH_MILLIS` for Unix epoch milliseconds. |
| `IsPartitionable` | boolean | no |  | Indicates whether this field can be used for partitioning queries to the data source. |
| `IsNullable` | boolean | no |  | Indicates whether this field can contain null values. |
| `IsQueryable` | boolean | no |  | Indicates whether this field can be used in filter predicates when querying data. |
| `IsOrderable` | boolean | no |  | Indicates whether this field can be used for ordering results. |
| `FilterOverrides` | [FilterOverrides](shapes-2.md#filteroverrides) | no |  | Per-field overrides for filter behavior, allowing customization of how filters are applied to this specific field. |

### FieldFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `BETWEEN` |  |
| `EQUAL_TO` |  |
| `NOT_EQUAL_TO` |  |
| `GREATER_THAN_OR_EQUAL_TO` |  |
| `LESS_THAN_OR_EQUAL_TO` |  |
| `CONTAINS` |  |
| `ORDER_BY` |  |

### FieldName

- Kind: enum

| Value | Description |
|---|---|
| `CRAWL_ID` |  |
| `STATE` |  |
| `START_TIME` |  |
| `END_TIME` |  |
| `DPU_HOUR` |  |

### FillMissingValues

- Kind: structure
- Specifies a transform that locates records in the dataset that have missing values and adds a new field with a value determined by imputation. The input data set is used to train the machine learning model that determines what the missing value should be.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `ImputedPath` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A JSON path to a variable in the data structure for the dataset that is imputed. |
| `FilledPath` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A JSON path to a variable in the data structure for the dataset that is filled. |

### Filter

- Kind: structure
- Specifies a transform that splits a dataset into two, based on a filter condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `LogicalOperator` | [FilterLogicalOperator](shapes-2.md#filterlogicaloperator) | yes |  | The operator used to filter rows by comparing the key value to a specified value. |
| `Filters` | list<[FilterExpression](shapes-2.md#filterexpression)> | yes |  | Specifies a filter expression. |

### FilterConfiguration

- Kind: structure
- Configuration that defines how filter predicates are applied to REST API requests, supporting both query parameter and filter string strategies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterMode` | [FilterMode](shapes-2.md#filtermode) | yes |  | The strategy for applying filters to requests. Use `QUERY_PARAMS` to pass filters as individual query parameters, or `FILTER_STRING` to construct a single filter expression string. |
| `OperatorMappings` | map<string, string> | no |  | A map of logical filter operators to their API-specific string representations. Supported operator keys are: `EQUAL_TO`, `NOT_EQUAL_TO`, `LESS_THAN`, `GREATER_THAN`, `LESS_THAN_OR_EQUAL_TO`, `GREATER_THAN_OR_EQUAL_TO`, `CONTAINS`, `BETWEEN`, `AND`, and `OR`. |
| `DateTimeFormat` | string | no |  | The global date and time format for filter expressions. Accepts Java `DateTimeFormatter` patterns (for example, `EEE, d MMM yyyy HH:mm:ss Z`), `EPOCH_SECONDS` for Unix epoch seconds, or `EPOCH_MILLIS` for Unix epoch milliseconds. If not specified, values are passed as-is in ISO-8601 format. |
| `StripQuotes` | boolean | no |  | Indicates whether surrounding double quotes should be stripped from filter values before processing. |
| `BetweenConfiguration` | [BetweenConfiguration](shapes-1.md#betweenconfiguration) | no |  | Configuration for handling BETWEEN range filter operations. |
| `FilterStringConfiguration` | [FilterStringConfiguration](shapes-2.md#filterstringconfiguration) | no |  | Configuration for constructing filter expressions when `FilterMode` is set to `FILTER_STRING`. |

### FilterExpression

- Kind: structure
- Specifies a filter expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | [FilterOperation](shapes-2.md#filteroperation) | yes |  | The type of operation to perform in the expression. |
| `Negated` | boolean | no |  | Whether the expression is to be negated. |
| `Values` | list<[FilterValue](shapes-2.md#filtervalue)> | yes |  | A list of filter values. |

### FilterLogicalOperator

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### FilterMode

- Kind: enum
- The strategy used to apply filter predicates to REST API requests.

| Value | Description |
|---|---|
| `QUERY_PARAMS` |  |
| `FILTER_STRING` |  |

### FilterOperation

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `LT` |  |
| `GT` |  |
| `LTE` |  |
| `GTE` |  |
| `REGEX` |  |
| `ISNULL` |  |

### FilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `GT` |  |
| `GE` |  |
| `LT` |  |
| `LE` |  |
| `EQ` |  |
| `NE` |  |

### FilterOverrides

- Kind: structure
- Configuration that defines per-field overrides for filter behavior, allowing individual fields to customize how filter operations are applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no |  | An override for the field name to use in filter expressions, if different from the schema field name. |
| `OperatorMappings` | map<string, string> | no |  | A map of logical filter operators to their field-specific API representations, overriding the global operator mappings. Supported operator keys are: `EQUAL_TO`, `NOT_EQUAL_TO`, `LESS_THAN`, `GREATER_THAN`, `LESS_THAN_OR_EQUAL_TO`, `GREATER_THAN_OR_EQUAL_TO`, `CONTAINS`, `BETWEEN`, `AND`, and `OR`. |
| `BetweenConfiguration` | [BetweenConfiguration](shapes-1.md#betweenconfiguration) | no |  | Field-specific configuration for handling BETWEEN range filter operations. |
| `DateTimeFormat` | string | no |  | The date and time format for filter expressions on this field, overriding the global `DateTimeFormat`. Accepts Java `DateTimeFormatter` patterns (for example, `EEE, d MMM yyyy HH:mm:ss Z`), `EPOCH_SECONDS` for Unix epoch seconds, or `EPOCH_MILLIS` for Unix epoch milliseconds. |

### FilterStringConfiguration

- Kind: structure
- Configuration for constructing filter expression strings when using the `FILTER_STRING` filter mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryParameterName` | string | yes |  | The query parameter name used to send the constructed filter expression string in API requests. |
| `QuoteStringValues` | boolean | no |  | Indicates whether string and date values should be wrapped with a quote character in the filter expression. |
| `QuoteCharacter` | string | no |  | The character used to quote values when `QuoteStringValues` is true. Defaults to double quotes if not specified. |

### FilterValue

- Kind: structure
- Represents a single entry in the list of values for a `FilterExpression`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [FilterValueType](shapes-2.md#filtervaluetype) | yes |  | The type of filter value. |
| `Value` | list<string> | yes |  | The value to be associated. |

### FilterValueType

- Kind: enum

| Value | Description |
|---|---|
| `COLUMNEXTRACTED` |  |
| `CONSTANT` |  |

### FindMatchesMetrics

- Kind: structure
- The evaluation metrics for the find matches algorithm. The quality of your machine learning transform is measured by getting your transform to predict some matches and comparing the results to known matches from the same dataset. The quality metrics are based on a subset of your data, so they are not precise.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AreaUnderPRCurve` | double | no | range 0.0..1.0 | The area under the precision/recall curve (AUPRC) is a single number measuring the overall quality of the transform, that is independent of the choice made for precision vs. recall. Higher values indicate that you have a more attractive precision vs. recall tradeoff.<br>For more information, see [Precision and recall](https://en.wikipedia.org/wiki/Precision_and_recall) in Wikipedia. |
| `Precision` | double | no | range 0.0..1.0 | The precision metric indicates when often your transform is correct when it predicts a match. Specifically, it measures how well the transform finds true positives from the total true positives possible.<br>For more information, see [Precision and recall](https://en.wikipedia.org/wiki/Precision_and_recall) in Wikipedia. |
| `Recall` | double | no | range 0.0..1.0 | The recall metric indicates that for an actual match, how often your transform predicts the match. Specifically, it measures how well the transform finds true positives from the total records in the source data.<br>For more information, see [Precision and recall](https://en.wikipedia.org/wiki/Precision_and_recall) in Wikipedia. |
| `F1` | double | no | range 0.0..1.0 | The maximum F1 metric indicates the transform's accuracy between 0 and 1, where 1 is the best accuracy.<br>For more information, see [F1 score](https://en.wikipedia.org/wiki/F1_score) in Wikipedia. |
| `ConfusionMatrix` | [ConfusionMatrix](shapes-1.md#confusionmatrix) | no |  | The confusion matrix shows you what your transform is predicting accurately and what types of errors it is making.<br>For more information, see [Confusion matrix](https://en.wikipedia.org/wiki/Confusion_matrix) in Wikipedia. |
| `ColumnImportances` | list<[ColumnImportance](shapes-1.md#columnimportance)> | no | length 0..100 | A list of `ColumnImportance` structures containing column importance metrics, sorted in order of descending importance. |

### FindMatchesParameters

- Kind: structure
- The parameters to configure the find matches transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryKeyColumnName` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a column that uniquely identifies rows in the source table. Used to help identify matching records. |
| `PrecisionRecallTradeoff` | double | no | range 0.0..1.0 | The value selected when tuning your transform for a balance between precision and recall. A value of 0.5 means no preference; a value of 1.0 means a bias purely for precision, and a value of 0.0 means a bias for recall. Because this is a tradeoff, choosing values close to 1.0 means very low recall, and choosing values close to 0.0 results in very low precision.<br>The precision metric indicates how often your model is correct when it predicts a match.<br>The recall metric indicates that for an actual match, how often your model predicts the match. |
| `AccuracyCostTradeoff` | double | no | range 0.0..1.0 | The value that is selected when tuning your transform for a balance between accuracy and cost. A value of 0.5 means that the system balances accuracy and cost concerns. A value of 1.0 means a bias purely for accuracy, which typically results in a higher cost, sometimes substantially higher. A value of 0.0 means a bias purely for cost, which results in a less accurate `FindMatches` transform, sometimes with unacceptable accuracy.<br>Accuracy measures how well the transform finds true positives and true negatives. Increasing accuracy requires more machine resources and cost. But it also results in increased recall.<br>Cost measures how many compute resources, and thus money, are consumed to run the transform. |
| `EnforceProvidedLabels` | boolean | no |  | The value to switch on or off to force the output to match the provided labels from users. If the value is `True`, the `find matches` transform forces the output to match the provided labels. The results override the normal conflation results. If the value is `False`, the `find matches` transform does not ensure all the labels provided are respected, and the results rely on the trained model.<br>Note that setting this value to true may increase the conflation execution time. |

### FindMatchesTaskRunProperties

- Kind: structure
- Specifies configuration properties for a Find Matches task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job ID for the Find Matches task run. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name assigned to the job for the Find Matches task run. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job run ID for the Find Matches task run. |

### FormTypeItem

- Kind: structure
- A summary of a form type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type. |
| `Name` | string | no | length 1..128; pattern `^[A-Z]\w*$` | The name of the form type. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the form type was last updated. This value is not returned for built-in form types. |

### FunctionType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR_FUNCTION` |  |
| `AGGREGATE_FUNCTION` |  |
| `STORED_PROCEDURE` |  |

### GetConnectionsFilter

- Kind: structure
- Filters the connection definitions that are returned by the `GetConnections` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchCriteria` | list<string> | no | length 0..10 | A criteria string that must match the criteria recorded in the connection definition for that connection definition to be returned. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of connections to return. Currently, SFTP is not supported. |
| `ConnectionSchemaVersion` | integer | no | range 1..2 | Denotes if the connection was created with schema version 1 or 2. |

### GlossaryItem

- Kind: structure
- A summary of a business glossary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary. |
| `Name` | string | no | length 1..256 | The name of the glossary. |
| `Description` | string | no | length 1..2048 | The description of the glossary. |
| `CreatedAt` | timestamp | no |  | The timestamp at which the glossary was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the glossary was last updated. |

### GlossaryTermItem

- Kind: structure
- A summary of a glossary term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term. |
| `Name` | string | no | length 1..256 | The name of the glossary term. |
| `ShortDescription` | string | no | length 1..1024 | The short description of the glossary term. |
| `CreatedAt` | timestamp | no |  | The timestamp at which the glossary term was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the glossary term was last updated. |

### GlueEncryptionException

- Kind: structure (error, client)
- An encryption operation failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message describing the problem. |

### GluePolicy

- Kind: structure
- A structure for returning a resource policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyInJson` | string | no | length 2.. | Contains the requested policy document, in JSON format. |
| `PolicyHash` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Contains the hash value associated with this policy. |
| `CreateTime` | timestamp | no |  | The date and time at which the policy was created. |
| `UpdateTime` | timestamp | no |  | The date and time at which the policy was last updated. |

### GlueRecordType

- Kind: enum

| Value | Description |
|---|---|
| `DATE` |  |
| `STRING` |  |
| `TIMESTAMP` |  |
| `INT` |  |
| `FLOAT` |  |
| `LONG` |  |
| `BIGDECIMAL` |  |
| `BYTE` |  |
| `SHORT` |  |
| `DOUBLE` |  |

### GlueResourceType

- Kind: enum

| Value | Description |
|---|---|
| `JOB` |  |
| `SESSION` |  |

### GlueSchema

- Kind: structure
- Specifies a user-defined schema when a schema cannot be determined by Glue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Columns` | list<[GlueStudioSchemaColumn](shapes-2.md#gluestudioschemacolumn)> | no |  | Specifies the column definitions that make up a Glue schema. |

### GlueStudioSchemaColumn

- Kind: structure
- Specifies a single column in a Glue schema definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column in the Glue Studio schema. |
| `Type` | string | no | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The hive type for this column in the Glue Studio schema. |
| `GlueStudioType` | string | no | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the column as defined in Glue Studio. |

### GlueTable

- Kind: structure
- The database and table in the Glue Data Catalog that is used for input or output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database name in the Glue Data Catalog. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A table name in the Glue Data Catalog. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the Glue Data Catalog. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to the Glue Data Catalog. |
| `AdditionalOptions` | map<string, string> | no | length 1..10 | Additional options for the table. Currently there are two keys supported:<br>- `pushDownPredicate`: to filter on partitions without having to list and read all the files in your dataset.<br>- `catalogPartitionPredicate`: to use server-side partition pruning using partition indexes in the Glue Data Catalog. |

### GovernanceMode

- Kind: enum

| Value | Description |
|---|---|
| `IAM_ONLY` |  |
| `LAKE_FORMATION` |  |

### GrokClassifier

- Kind: structure
- A classifier that uses `grok` patterns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `Classification` | string | yes |  | An identifier of the data format that the classifier matches, such as Twitter, JSON, Omniture logs, and so on. |
| `CreationTime` | timestamp | no |  | The time that this classifier was registered. |
| `LastUpdated` | timestamp | no |  | The time that this classifier was last updated. |
| `Version` | long | no | model default `0` | The version of this classifier. |
| `GrokPattern` | string | yes | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\t]*$` | The grok pattern applied to a data store by this classifier. For more information, see built-in patterns in [Writing Custom Classifiers](https://docs.aws.amazon.com/glue/latest/dg/custom-classifier.html). |
| `CustomPatterns` | string | no | length 0..16000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Optional custom grok patterns defined by this classifier. For more information, see custom patterns in [Writing Custom Classifiers](https://docs.aws.amazon.com/glue/latest/dg/custom-classifier.html). |

### GroupFilters

- Kind: structure
- Specifies a group of filters with a logical operator that determines how the filters are combined to evaluate routing conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | pattern `^[A-Za-z0-9_-]*$` | The name of the filter group. |
| `Filters` | list<[FilterExpression](shapes-2.md#filterexpression)> | yes |  | A list of filter expressions that define the conditions for this group. |
| `LogicalOperator` | [FilterLogicalOperator](shapes-2.md#filterlogicaloperator) | yes |  | The logical operator used to combine the filters in this group. Determines whether all filters must match (AND) or any filter can match (OR). |

### HTTPMethod

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `POST` |  |

### HudiTarget

- Kind: structure
- Specifies an Apache Hudi data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Paths` | list<string> | no |  | An array of Amazon S3 location strings for Hudi, each indicating the root folder with which the metadata files for a Hudi table resides. The Hudi folder may be located in a child folder of the root folder.<br>The crawler will scan all folders underneath a path for a Hudi folder. |
| `ConnectionName` | string | no |  | The name of the connection to use to connect to the Hudi target. If your Hudi files are stored in buckets that require VPC authorization, you can set their connection properties here. |
| `Exclusions` | list<string> | no |  | A list of glob patterns used to exclude from the crawl. For more information, see [Catalog Tables with a Crawler](https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html). |
| `MaximumTraversalDepth` | integer | no |  | The maximum depth of Amazon S3 paths that the crawler can traverse to discover the Hudi metadata folder in your Amazon S3 path. Used to limit the crawler run time. |

### HudiTargetCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `gzip` |  |
| `lzo` |  |
| `uncompressed` |  |
| `snappy` |  |

### HyperTargetCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `uncompressed` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
