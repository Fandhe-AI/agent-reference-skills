---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 3/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L33707-L33717 (shape `IcebergStructTypeEnum`, lines 33707-33717 of the model file, verbatim):

```json
    "com.amazonaws.glue#IcebergStructTypeEnum": {
      "type": "enum",
      "members": {
        "STRUCT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "struct"
          }
        }
      }
    },
```

## Options / Props

### ApplyMapping

- Kind: structure
- Specifies a transform that maps data property keys in the data source to data property keys in the data target. You can rename keys, modify the data types for keys, and choose which keys to drop from the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Mapping` | list<[Mapping](shapes-3.md#mapping)> | yes |  | Specifies the mapping of data property keys in the data source to data property keys in the data target. |

### Blueprint

- Kind: structure
- The details of a blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `Description` | string | no | length 1..512 | The description of the blueprint. |
| `CreatedOn` | timestamp | no |  | The date and time the blueprint was registered. |
| `LastModifiedOn` | timestamp | no |  | The date and time the blueprint was last modified. |
| `ParameterSpec` | string | no | length 1..131072 | A JSON string that indicates the list of parameter specifications for the blueprint. |
| `BlueprintLocation` | string | no |  | Specifies the path in Amazon S3 where the blueprint is published. |
| `BlueprintServiceLocation` | string | no |  | Specifies a path in Amazon S3 where the blueprint is copied when you call `CreateBlueprint/UpdateBlueprint` to register the blueprint in Glue. |
| `Status` | [BlueprintStatus](shapes-1.md#blueprintstatus) | no |  | The status of the blueprint registration.<br>- Creating — The blueprint registration is in progress.<br>- Active — The blueprint has been successfully registered.<br>- Updating — An update to the blueprint registration is in progress.<br>- Failed — The blueprint registration failed. |
| `ErrorMessage` | string | no |  | An error message. |
| `LastActiveDefinition` | [LastActiveDefinition](shapes-3.md#lastactivedefinition) | no |  | When there are multiple versions of a blueprint and the latest version has some errors, this attribute indicates the last successful blueprint definition that is available with the service. |

### CatalogProperties

- Kind: structure
- A structure that specifies data lake access properties and other custom properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakeAccessProperties` | [DataLakeAccessProperties](shapes-1.md#datalakeaccessproperties) | no |  | A `DataLakeAccessProperties` object that specifies properties to configure data lake access for your catalog resource in the Glue Data Catalog. |
| `IcebergOptimizationProperties` | [IcebergOptimizationProperties](shapes-3.md#icebergoptimizationproperties) | no |  | A structure that specifies Iceberg table optimization properties for the catalog. This includes configuration for compaction, retention, and orphan file deletion operations that can be applied to Iceberg tables in this catalog. |
| `CustomProperties` | map<string, string> | no |  | Additional key-value properties for the catalog, such as column statistics optimizations. |

### CatalogPropertiesOutput

- Kind: structure
- Property attributes that include configuration properties for the catalog resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakeAccessProperties` | [DataLakeAccessPropertiesOutput](shapes-1.md#datalakeaccesspropertiesoutput) | no |  | A `DataLakeAccessProperties` object with input properties to configure data lake access for your catalog resource in the Glue Data Catalog. |
| `IcebergOptimizationProperties` | [IcebergOptimizationPropertiesOutput](shapes-3.md#icebergoptimizationpropertiesoutput) | no |  | An `IcebergOptimizationPropertiesOutput` object that specifies Iceberg table optimization settings for the catalog, including configurations for compaction, retention, and orphan file deletion operations. |
| `CustomProperties` | map<string, string> | no |  | Additional key-value properties for the catalog, such as column statistics optimizations. |

### CompactionConfiguration

- Kind: structure
- The configuration for a compaction optimizer. This configuration defines how data files in your table will be compacted to improve query performance and reduce storage costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergConfiguration` | [IcebergCompactionConfiguration](shapes-3.md#icebergcompactionconfiguration) | no |  | The configuration for an Iceberg compaction optimizer. |

### CompactionMetrics

- Kind: structure
- A structure that contains compaction metrics for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IcebergMetrics` | [IcebergCompactionMetrics](shapes-3.md#icebergcompactionmetrics) | no |  | A structure containing the Iceberg compaction metrics for the optimizer run. |

### Condition

- Kind: structure
- Defines a condition under which a trigger fires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalOperator` | [LogicalOperator](shapes-3.md#logicaloperator) | no |  | A logical operator. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job whose `JobRuns` this condition applies to, and on which this trigger waits. |
| `State` | [JobRunState](shapes-3.md#jobrunstate) | no |  | The condition state. Currently, the only job states that a trigger can listen for are `SUCCEEDED`, `STOPPED`, `FAILED`, and `TIMEOUT`. The only crawler states that a trigger can listen for are `SUCCEEDED`, `FAILED`, and `CANCELLED`. |
| `CrawlerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler to which this condition applies. |
| `CrawlState` | [CrawlState](shapes-1.md#crawlstate) | no |  | The state of the crawler to which this condition applies. |

### CreateIcebergTableInput

- Kind: structure
- The configuration parameters required to create a new Iceberg table in the Glue Data Catalog, including table properties and metadata specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | yes | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The S3 location where the Iceberg table data will be stored. |
| `Schema` | [IcebergSchema](shapes-3.md#icebergschema) | yes |  | The schema definition that specifies the structure, field types, and metadata for the Iceberg table. |
| `PartitionSpec` | [IcebergPartitionSpec](shapes-3.md#icebergpartitionspec) | no |  | The partitioning specification that defines how the Iceberg table data will be organized and partitioned for optimal query performance. |
| `WriteOrder` | [IcebergSortOrder](shapes-3.md#icebergsortorder) | no |  | The sort order specification that defines how data should be ordered within each partition to optimize query performance. |
| `Properties` | map<string, string> | no |  | Key-value pairs of additional table properties and configuration settings for the Iceberg table. |

### DataQualityObservation

- Kind: structure
- Describes the observation generated after evaluating the rules and analyzers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; sensitive | A description of the data quality observation. |
| `MetricBasedObservation` | [MetricBasedObservation](shapes-3.md#metricbasedobservation) | no |  | An object of type `MetricBasedObservation` representing the observation that is based on evaluated data quality metrics. |

### DataQualityResult

- Kind: structure
- Describes a data quality result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID for the data quality result. |
| `Score` | double | no | range 0.0..1.0 | An aggregate data quality score. Represents the ratio of rules that passed to the total number of rules. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The table associated with the data quality result, if any. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset associated with the data quality result. |
| `EvaluationContext` | string | no |  | In the context of a job in Glue Studio, each node in the canvas is typically assigned some sort of name and data quality nodes will have names. In the case of multiple nodes, the `evaluationContext` can differentiate the nodes. |
| `StartedOn` | timestamp | no |  | The date and time when this data quality run started. |
| `CompletedOn` | timestamp | no |  | The date and time when this data quality run completed. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job name associated with the data quality result, if any. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job run ID associated with the data quality result, if any. |
| `RulesetEvaluationRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run ID for the ruleset evaluation for this data quality result. |
| `RuleResults` | list<[DataQualityRuleResult](shapes-2.md#dataqualityruleresult)> | no | length 0..2000 | A list of `DataQualityRuleResult` objects representing the results for each rule. |
| `AnalyzerResults` | list<[DataQualityAnalyzerResult](shapes-2.md#dataqualityanalyzerresult)> | no | length 0..2000 | A list of `DataQualityAnalyzerResult` objects representing the results for each analyzer. |
| `Observations` | list<[DataQualityObservation](shapes-3.md#dataqualityobservation)> | no | length 0..50 | A list of `DataQualityObservation` objects representing the anomaly detection observations generated after evaluating the rules and analyzers. |
| `AggregatedMetrics` | [DataQualityAggregatedMetrics](shapes-1.md#dataqualityaggregatedmetrics) | no |  | A summary of `DataQualityAggregatedMetrics` objects showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results. |

### DataQualityResultV2Item

- Kind: structure
- Describes a data quality result returned by `BatchGetDataQualityResultV2`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) | no |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The table associated with the data quality result, if any. |
| `Dimensions` | map<string, string> | no | length 1..10 | A map of platform-specific identifiers, such as cluster, application, workgroup, or project IDs, that identify where the data quality evaluation ran. |
| `Tags` | map<string, string> | no | length 1..5 | A map of tags associated with the data quality result. |
| `ExecutionStartedOn` | timestamp | no |  | The date and time when this data quality run started. |
| `ExecutionCompletedOn` | timestamp | no |  | The date and time when this data quality run completed. |
| `ResultPublishedOn` | timestamp | no |  | The date and time when this data quality result was published. |
| `Score` | double | no | range 0.0..1.0 | An aggregate data quality score. Represents the ratio of rules that passed to the total number of rules. |
| `RuleResults` | list<[DataQualityRuleResult](shapes-2.md#dataqualityruleresult)> | no | length 0..2000 | A list of `DataQualityRuleResult` objects representing the results for each rule. |
| `AnalyzerResults` | list<[DataQualityAnalyzerResult](shapes-2.md#dataqualityanalyzerresult)> | no | length 0..2000 | A list of `DataQualityAnalyzerResult` objects representing the results for each analyzer. |
| `Observations` | list<[DataQualityObservation](shapes-3.md#dataqualityobservation)> | no | length 0..50 | A list of `DataQualityObservation` objects representing the anomaly detection observations generated after evaluating the rules and analyzers. |
| `EvaluationContext` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The evaluation context for the data quality result. This value identifies a specific data quality result, or a series of related results, within a run. |
| `Descriptors` | map<string, string> | no | length 0..10 | A map of user-provided descriptors that add contextual metadata and configuration to the data quality result, such as database name, table name, team, or environment. |
| `AggregatedMetrics` | [DataQualityAggregatedMetrics](shapes-1.md#dataqualityaggregatedmetrics) | no |  | A summary of `DataQualityAggregatedMetrics` objects showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset associated with the data quality result. |

### DatapointInclusionAnnotation

- Kind: structure
- An Inclusion Annotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the data quality profile the statistic belongs to. |
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `InclusionAnnotation` | [InclusionAnnotationValue](shapes-3.md#inclusionannotationvalue) | no |  | The inclusion annotation value to apply to the statistic. |

### DirectJDBCSource

- Kind: structure
- Specifies the direct JDBC source connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the JDBC source connection. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database of the JDBC source connection. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The table of the JDBC source connection. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The connection name of the JDBC source. |
| `ConnectionType` | [JDBCConnectionType](shapes-3.md#jdbcconnectiontype) | yes |  | The connection type of the JDBC source. |
| `RedshiftTmpDir` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The temp directory of the JDBC Redshift source. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the direct JDBC source. |

### IcebergCompactionConfiguration

- Kind: structure
- The configuration for an Iceberg compaction optimizer. This configuration defines parameters for optimizing the layout of data files in Iceberg tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strategy` | [CompactionStrategy](shapes-1.md#compactionstrategy) | no |  | The strategy to use for compaction. Valid values are:<br>- `binpack`: Combines small files into larger files, typically targeting sizes over 100MB, while applying any pending deletes. This is the recommended compaction strategy for most use cases.<br>- `sort`: Organizes data based on specified columns which are sorted hierarchically during compaction, improving query performance for filtered operations. This strategy is recommended when your queries frequently filter on specific columns. To use this strategy, you must first define a sort order in your Iceberg table properties using the `sort_order` table property.<br>- `z-order`: Optimizes data organization by blending multiple attributes into a single scalar value that can be used for sorting, allowing efficient querying across multiple dimensions. This strategy is recommended when you need to query data across multiple dimensions simultaneously. To use this strategy, you must first define a sort order in your Iceberg table properties using the `sort_order` table property.<br>If an input is not provided, the default value 'binpack' will be used. |
| `minInputFiles` | integer | no |  | The minimum number of data files that must be present in a partition before compaction will actually compact files. This parameter helps control when compaction is triggered, preventing unnecessary compaction operations on partitions with few files. If an input is not provided, the default value 100 will be used. |
| `deleteFileThreshold` | integer | no |  | The minimum number of deletes that must be present in a data file to make it eligible for compaction. This parameter helps optimize compaction by focusing on files that contain a significant number of delete operations, which can improve query performance by removing deleted records. If an input is not provided, the default value 1 will be used. |

### IcebergCompactionMetrics

- Kind: structure
- Compaction metrics for Iceberg for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfBytesCompacted` | long | no | model default `0` | The number of bytes removed by the compaction job run. |
| `NumberOfFilesCompacted` | long | no | model default `0` | The number of files removed by the compaction job run. |
| `DpuHours` | double | no | model default `0` | The number of DPU hours consumed by the job. |
| `NumberOfDpus` | integer | no | model default `0` | The number of DPUs consumed by the job, rounded up to the nearest whole number. |
| `JobDurationInHour` | double | no | model default `0` | The duration of the job in hours. |

### IcebergEncryptedKey

- Kind: structure
- Encryption key structure used for Iceberg table encryption. Contains the key ID, encrypted key metadata, optional reference to the encrypting key, and additional properties for the table's encryption scheme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Unique identifier of the encryption key used for Iceberg table encryption. This ID is used to reference the key in table metadata and track which key was used to encrypt specific data. |
| `EncryptedKeyMetadata` | string | yes | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Encrypted key and metadata, base64 encoded. The format of encrypted key metadata is determined by the table's encryption scheme and can be a wrapped format specific to the table's KMS provider. |
| `EncryptedById` | string | no | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Optional ID of the key used to encrypt or wrap the key metadata in Iceberg table encryption. This field references another encryption key that was used to encrypt the current key's metadata. |
| `Properties` | map<string, string> | no |  | A string to string map of additional metadata used by the table's encryption scheme. These properties provide additional context and configuration for the encryption key implementation. |

### IcebergInput

- Kind: structure
- A structure that defines an Apache Iceberg metadata table to create in the catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataOperation` | [MetadataOperation](shapes-3.md#metadataoperation) | yes |  | A required metadata operation. Can only be set to `CREATE`. |
| `Version` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The table version for the Iceberg table. Defaults to 2. |
| `CreateIcebergTableInput` | [CreateIcebergTableInput](shapes-3.md#createicebergtableinput) | no |  | The configuration parameters required to create a new Iceberg table in the Glue Data Catalog, including table properties and metadata specifications. |

### IcebergNullOrder

- Kind: enum

| Value | Description |
|---|---|
| `nulls-first` |  |
| `nulls-last` |  |

### IcebergOptimizationProperties

- Kind: structure
- A structure that specifies Iceberg table optimization properties for the catalog, including configurations for compaction, retention, and orphan file deletion operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that will be assumed to perform Iceberg table optimization operations. |
| `Compaction` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg table compaction operations, which optimize the layout of data files to improve query performance. |
| `Retention` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg table retention operations, which manage the lifecycle of table snapshots to control storage costs. |
| `OrphanFileDeletion` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg orphan file deletion operations, which identify and remove files that are no longer referenced by the table metadata. |

### IcebergOptimizationPropertiesOutput

- Kind: structure
- A structure that contains the output properties of Iceberg table optimization configuration for your catalog resource in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that is used to perform Iceberg table optimization operations. |
| `Compaction` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg table compaction operations, which optimize the layout of data files to improve query performance. |
| `Retention` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg table retention operations, which manage the lifecycle of table snapshots to control storage costs. |
| `OrphanFileDeletion` | map<string, string> | no |  | A map of key-value pairs that specify configuration parameters for Iceberg orphan file deletion operations, which identify and remove files that are no longer referenced by the table metadata. |
| `LastUpdatedTime` | timestamp | no |  | The timestamp when the Iceberg optimization properties were last updated. |

### IcebergOrphanFileDeletionConfiguration

- Kind: structure
- The configuration for an Iceberg orphan file deletion optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `orphanFileRetentionPeriodInDays` | integer | no |  | The number of days that orphan files should be retained before file deletion. If an input is not provided, the default value 3 will be used. |
| `location` | string | no |  | Specifies a directory in which to look for files (defaults to the table's location). You may choose a sub-directory rather than the top-level table location. |
| `runRateInHours` | integer | no |  | The interval in hours between orphan file deletion job runs. This parameter controls how frequently the orphan file deletion optimizer will run to clean up orphan files. The value must be between 3 and 168 hours (7 days). If an input is not provided, the default value 24 will be used. |

### IcebergOrphanFileDeletionMetrics

- Kind: structure
- Orphan file deletion metrics for Iceberg for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfOrphanFilesDeleted` | long | no | model default `0` | The number of orphan files deleted by the orphan file deletion job run. |
| `DpuHours` | double | no | model default `0` | The number of DPU hours consumed by the job. |
| `NumberOfDpus` | integer | no | model default `0` | The number of DPUs consumed by the job, rounded up to the nearest whole number. |
| `JobDurationInHour` | double | no | model default `0` | The duration of the job in hours. |

### IcebergPartitionField

- Kind: structure
- Defines a single partition field within an Iceberg partition specification, including the source field, transformation function, partition name, and unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceId` | integer | yes | model default `0` | The identifier of the source field from the table schema that this partition field is based on. |
| `Transform` | string | yes |  | The transformation function applied to the source field to create the partition, such as identity, bucket, truncate, year, month, day, or hour. |
| `Name` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition field as it will appear in the partitioned table structure. |
| `FieldId` | integer | no | model default `0` | The unique identifier assigned to this partition field within the Iceberg table's partition specification. |

### IcebergPartitionSpec

- Kind: structure
- Defines the partitioning specification for an Iceberg table, determining how table data will be organized and partitioned for optimal query performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Fields` | list<[IcebergPartitionField](shapes-3.md#icebergpartitionfield)> | yes |  | The list of partition fields that define how the table data should be partitioned, including source fields and their transformations. |
| `SpecId` | integer | no | model default `0` | The unique identifier for this partition specification within the Iceberg table's metadata history. |

### IcebergRetentionConfiguration

- Kind: structure
- The configuration for an Iceberg snapshot retention optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotRetentionPeriodInDays` | integer | no |  | The number of days to retain the Iceberg snapshots. If an input is not provided, the corresponding Iceberg table configuration field will be used or if not present, the default value 5 will be used. |
| `numberOfSnapshotsToRetain` | integer | no |  | The number of Iceberg snapshots to retain within the retention period. If an input is not provided, the corresponding Iceberg table configuration field will be used or if not present, the default value 1 will be used. |
| `cleanExpiredFiles` | boolean | no |  | If set to false, snapshots are only deleted from table metadata, and the underlying data and metadata files are not deleted. |
| `runRateInHours` | integer | no |  | The interval in hours between retention job runs. This parameter controls how frequently the retention optimizer will run to clean up expired snapshots. The value must be between 3 and 168 hours (7 days). If an input is not provided, the default value 24 will be used. |

### IcebergRetentionMetrics

- Kind: structure
- Snapshot retention metrics for Iceberg for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfDataFilesDeleted` | long | no | model default `0` | The number of data files deleted by the retention job run. |
| `NumberOfManifestFilesDeleted` | long | no | model default `0` | The number of manifest files deleted by the retention job run. |
| `NumberOfManifestListsDeleted` | long | no | model default `0` | The number of manifest lists deleted by the retention job run. |
| `DpuHours` | double | no | model default `0` | The number of DPU hours consumed by the job. |
| `NumberOfDpus` | integer | no | model default `0` | The number of DPUs consumed by the job, rounded up to the nearest whole number. |
| `JobDurationInHour` | double | no | model default `0` | The duration of the job in hours. |

### IcebergSchema

- Kind: structure
- Defines the schema structure for an Iceberg table, including field definitions, data types, and schema metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | integer | no | model default `0` | The unique identifier for this schema version within the Iceberg table's schema evolution history. |
| `IdentifierFieldIds` | list<integer> | no |  | The list of field identifiers that uniquely identify records in the table, used for row-level operations and deduplication. |
| `Type` | [IcebergStructTypeEnum](shapes-3.md#icebergstructtypeenum) | no |  | The root type of the schema structure, typically "struct" for Iceberg table schemas. |
| `Fields` | list<[IcebergStructField](shapes-3.md#icebergstructfield)> | yes |  | The list of field definitions that make up the table schema, including field names, types, and metadata. |

### IcebergSortDirection

- Kind: enum

| Value | Description |
|---|---|
| `asc` |  |
| `desc` |  |

### IcebergSortField

- Kind: structure
- Defines a single field within an Iceberg sort order specification, including the source field, transformation, sort direction, and null value ordering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceId` | integer | yes | model default `0` | The identifier of the source field from the table schema that this sort field is based on. |
| `Transform` | string | yes |  | The transformation function applied to the source field before sorting, such as identity, bucket, or truncate. |
| `Direction` | [IcebergSortDirection](shapes-3.md#icebergsortdirection) | yes |  | The sort direction for this field, either ascending or descending. |
| `NullOrder` | [IcebergNullOrder](shapes-3.md#icebergnullorder) | yes |  | The ordering behavior for null values in this field, specifying whether nulls should appear first or last in the sort order. |

### IcebergSortOrder

- Kind: structure
- Defines the sort order specification for an Iceberg table, determining how data should be ordered within partitions to optimize query performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrderId` | integer | yes | model default `0` | The unique identifier for this sort order specification within the Iceberg table's metadata. |
| `Fields` | list<[IcebergSortField](shapes-3.md#icebergsortfield)> | yes |  | The list of fields and their sort directions that define the ordering criteria for the Iceberg table data. |

### IcebergStructField

- Kind: structure
- Defines a single field within an Iceberg table schema, including its identifier, name, data type, nullability, and documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | integer | yes | model default `0` | The unique identifier assigned to this field within the Iceberg table schema, used for schema evolution and field tracking. |
| `Name` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the field as it appears in the table schema and query operations. |
| `Type` | document | yes |  | The data type definition for this field, specifying the structure and format of the data it contains. |
| `Required` | boolean | yes | model default `false` | Indicates whether this field is required (non-nullable) or optional (nullable) in the table schema. |
| `Doc` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Optional documentation or description text that provides additional context about the purpose and usage of this field. |
| `InitialDefault` | document | no |  | Default value used to populate the field's value for all records that were written before the field was added to the schema. This enables backward compatibility when adding new fields to existing Iceberg tables. |
| `WriteDefault` | document | no |  | Default value used to populate the field's value for any records written after the field was added to the schema, if the writer does not supply the field's value. This can be changed through schema evolution. |

### IcebergStructTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `struct` |  |

### IcebergTableMetadata

- Kind: structure
- The Apache Iceberg table metadata, including format version, table identifier, schemas, partition specifications, sort orders, and table properties. This structure captures the current state of an Iceberg table's metadata as managed by the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormatVersion` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Apache Iceberg table format version, such as `1` or `2`. Determines the set of features and on-disk layout supported by the table. |
| `TableUuid` | string | no | length 0..100; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier (UUID) for the Iceberg table, assigned when the table is created and used to track the table across metadata updates. |
| `Location` | string | no | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The base S3 location where the Iceberg table's data and metadata files are stored. |
| `Properties` | map<string, string> | no |  | A map of key-value pairs that define table-level properties and configuration settings for the Iceberg table. |
| `Schemas` | list<[IcebergSchema](shapes-3.md#icebergschema)> | no |  | The list of schemas that have been associated with the Iceberg table over its history, supporting schema evolution. |
| `CurrentSchemaId` | integer | no | model default `0` | The identifier of the schema that is currently active for the Iceberg table. Matches an entry in `Schemas`. |
| `LastColumnId` | integer | no | model default `0` | The highest column identifier that has been assigned in the Iceberg table's schema, used to ensure unique IDs as new columns are added. |
| `PartitionSpecs` | list<[IcebergPartitionSpec](shapes-3.md#icebergpartitionspec)> | no |  | The list of partition specifications that have been associated with the Iceberg table over its history, supporting partition evolution. |
| `DefaultSpecId` | integer | no | model default `0` | The identifier of the partition specification that is currently used by default when writing new data to the Iceberg table. |
| `LastPartitionId` | integer | no | model default `0` | The highest partition field identifier that has been assigned across the table's partition specifications. |
| `SortOrders` | list<[IcebergSortOrder](shapes-3.md#icebergsortorder)> | no |  | The list of sort order specifications that have been associated with the Iceberg table over its history. |
| `DefaultSortOrderId` | integer | no | model default `0` | The identifier of the sort order that is currently used by default when writing new data to the Iceberg table. |

### IcebergTableUpdate

- Kind: structure
- Defines a complete set of updates to be applied to an Iceberg table, including schema changes, partitioning modifications, sort order adjustments, location updates, and property changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Schema` | [IcebergSchema](shapes-3.md#icebergschema) | yes |  | The updated schema definition for the Iceberg table, specifying any changes to field structure, data types, or schema metadata. |
| `PartitionSpec` | [IcebergPartitionSpec](shapes-3.md#icebergpartitionspec) | no |  | The updated partitioning specification that defines how the table data should be reorganized and partitioned. |
| `SortOrder` | [IcebergSortOrder](shapes-3.md#icebergsortorder) | no |  | The updated sort order specification that defines how data should be ordered within partitions for optimal query performance. |
| `Location` | string | yes | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The updated S3 location where the Iceberg table data will be stored. |
| `Properties` | map<string, string> | no |  | Updated key-value pairs of table properties and configuration settings for the Iceberg table. |
| `Action` | [IcebergUpdateAction](shapes-3.md#icebergupdateaction) | no |  | The type of update action to be performed on the Iceberg table. Defines the specific operation such as adding schema, setting current schema, adding partition spec, or managing encryption keys. |
| `EncryptionKey` | [IcebergEncryptedKey](shapes-3.md#icebergencryptedkey) | no |  | Encryption key information associated with an Iceberg table update operation. Used when adding or removing encryption keys from the table metadata during table evolution. |
| `KeyId` | string | no | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Identifier of the encryption key involved in an Iceberg table update operation. References the specific key being added to or removed from the table's encryption configuration. |

### IcebergTarget

- Kind: structure
- Specifies an Apache Iceberg data source where Iceberg tables are stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Paths` | list<string> | no |  | One or more Amazon S3 paths that contains Iceberg metadata folders as `s3://bucket/prefix`. |
| `ConnectionName` | string | no |  | The name of the connection to use to connect to the Iceberg target. |
| `Exclusions` | list<string> | no |  | A list of glob patterns used to exclude from the crawl. For more information, see [Catalog Tables with a Crawler](https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html). |
| `MaximumTraversalDepth` | integer | no |  | The maximum depth of Amazon S3 paths that the crawler can traverse to discover the Iceberg metadata folder in your Amazon S3 path. Used to limit the crawler run time. |

### IcebergTargetCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `gzip` |  |
| `lzo` |  |
| `uncompressed` |  |
| `snappy` |  |

### IcebergUpdateAction

- Kind: enum

| Value | Description |
|---|---|
| `add-schema` |  |
| `set-current-schema` |  |
| `add-spec` |  |
| `set-default-spec` |  |
| `add-sort-order` |  |
| `set-default-sort-order` |  |
| `set-location` |  |
| `set-properties` |  |
| `remove-properties` |  |
| `add-encryption-key` |  |
| `remove-encryption-key` |  |

### IdempotentParameterMismatchException

- Kind: structure (error, client)
- The same unique identifier was associated with two different records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IllegalBlueprintStateException

- Kind: structure (error, client)
- The blueprint is in an invalid state to perform a requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IllegalSessionStateException

- Kind: structure (error, client)
- The session is in an invalid state to perform a requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IllegalWorkflowStateException

- Kind: structure (error, client)
- The workflow is in an invalid state to perform a requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ImportLabelsTaskRunProperties

- Kind: structure
- Specifies configuration properties for an importing labels task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputS3Path` | string | no |  | The Amazon Simple Storage Service (Amazon S3) path from where you will import the labels. |
| `Replace` | boolean | no | model default `false` | Indicates whether to overwrite your existing labels. |

### InboundIntegration

- Kind: structure
- A structure for an integration that writes data into a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 1..512 | The ARN of the source resource for the integration. |
| `TargetArn` | string | yes | length 1..512 | The ARN of the target resource for the integration. |
| `IntegrationArn` | string | yes | length 1..128 | The ARN of the zero-ETL integration. |
| `Status` | [IntegrationStatus](shapes-3.md#integrationstatus) | yes |  | The possible statuses are:<br>- CREATING: The integration is being created.<br>- ACTIVE: The integration creation succeeds.<br>- MODIFYING: The integration is being modified.<br>- FAILED: The integration creation fails.<br>- DELETING: The integration is deleted.<br>- SYNCING: The integration is synchronizing.<br>- NEEDS_ATTENTION: The integration needs attention, such as synchronization. |
| `CreateTime` | timestamp | yes |  | The time that the integration was created, in UTC. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) | no |  | Properties associated with the integration. |
| `Errors` | list<[IntegrationError](shapes-3.md#integrationerror)> | no |  | A list of errors associated with the integration. |

### InclusionAnnotationValue

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### IntegrationConfig

- Kind: structure
- Properties associated with the integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RefreshInterval` | string | no | length 1..128 | Specifies the frequency at which CDC (Change Data Capture) pulls or incremental loads should occur. This parameter provides flexibility to align the refresh rate with your specific data update patterns, system load considerations, and performance optimization goals. Time increment can be set from 15 minutes to 8640 minutes (six days). |
| `SourceProperties` | map<string, string> | no |  | A collection of key-value pairs that specify additional properties for the integration source. These properties provide configuration options that can be used to customize the behavior of the ODB source during data integration operations. |
| `ContinuousSync` | boolean | no |  | Enables continuous synchronization for on-demand data extractions from SaaS applications to Amazon Web Services data services like Amazon Redshift and Amazon S3. |
| `TargetNamespace` | string | no | length 1..255; pattern `^[a-z0-9]([a-z0-9_]*[a-z0-9])?$` | An optional custom namespace for the integration's target. Supply this parameter only when the target is an Amazon S3 Tables table bucket; it is not accepted for other target types. The integration replicates data into the namespace you specify, reusing it if it already exists. If you omit this parameter, the target namespace defaults to `zetl_` followed by the integration ID, with hyphens converted to underscores.<br>The value is immutable after the integration is created; `ModifyIntegration` rejects changes to it. It must be a valid Amazon S3 Tables namespace name: 1 to 255 characters using lowercase letters, numbers, and underscores, with no leading or trailing underscore and no reserved `aws` prefix. |

### IntegrationConflictOperationFault

- Kind: structure (error, client, HTTP 409)
- The requested operation conflicts with another operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IntegrationError

- Kind: structure
- An error associated with a zero-ETL integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..128 | The code associated with this error. |
| `ErrorMessage` | string | no | length 1..2048 | A message describing the error. |

### IntegrationFilter

- Kind: structure
- A filter that can be used when invoking a `DescribeIntegrations` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The name of the filter. |
| `Values` | list<string> | no |  | A list of filter values. |

### IntegrationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified integration could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IntegrationPartition

- Kind: structure
- A structure that describes how data is partitioned on the target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no | length 1..128 | The field name used to partition data on the target. Avoid using columns that have unique values for each row (for example, `LastModifiedTimestamp`, `SystemModTimeStamp`) as the partition column. These columns are not suitable for partitioning because they create a large number of small partitions, which can lead to performance issues. |
| `FunctionSpec` | string | no | length 1..128 | Specifies the function used to partition data on the target. The accepted values for this parameter are:<br>- `identity` - Uses source values directly without transformation<br>- `year` - Extracts the year from timestamp values (e.g., 2023)<br>- `month` - Extracts the month from timestamp values (e.g., 2023-01)<br>- `day` - Extracts the day from timestamp values (e.g., 2023-01-15)<br>- `hour` - Extracts the hour from timestamp values (e.g., 2023-01-15-14) |
| `ConversionSpec` | string | no | length 1..128 | Specifies the timestamp format of the source data. Valid values are:<br>- `epoch_sec` - Unix epoch timestamp in seconds<br>- `epoch_milli` - Unix epoch timestamp in milliseconds<br>- `iso` - ISO 8601 formatted timestamp<br>Note:<br>Only specify `ConversionSpec` when using timestamp-based partition functions (year, month, day, or hour). Glue Zero-ETL uses this parameter to correctly transform source data into timestamp format before partitioning.<br>Do not use high-cardinality columns with the `identity` partition function. High-cardinality columns include:<br>- Primary keys<br>- Timestamp fields (such as `LastModifiedTimestamp`, `CreatedDate`)<br>- System-generated timestamps<br>Using high-cardinality columns with identity partitioning creates many small partitions, which can significantly degrade ingestion performance. |

### IntegrationQuotaExceededFault

- Kind: structure (error, client, HTTP 402)
- The data processed through your integration exceeded your quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IntegrationResourcePropertyFilter

- Kind: structure
- A filter for integration resource properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The name of the filter. Supported filter keys are `SourceArn` and `TargetArn`. |
| `Values` | list<string> | no |  | A list of filter values. |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `MODIFYING` |  |
| `FAILED` |  |
| `DELETING` |  |
| `SYNCING` |  |
| `NEEDS_ATTENTION` |  |

### IntegrationTablePropertiesFilter

- Kind: structure
- A key-value filter used to narrow the list of integration table properties returned by ListIntegrationTableProperties. Specify a filter key and one or more values to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The name of the filter. Supported filter keys are `SourceArn`, `TargetArn`, `SourceTableName`, and `TargetTableName`. |
| `Values` | list<string> | no |  | A list of filter values. |

### IntegrationType

- Kind: enum

| Value | Description |
|---|---|
| `REST` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### InternalServiceException

- Kind: structure (error, server)
- An internal service error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### InvalidInputException

- Kind: structure (error, client)
- The input provided was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |
| `FromFederationSource` | boolean | no |  | Indicates whether or not the exception relates to a federated source. |

### InvalidIntegrationStateFault

- Kind: structure (error, client, HTTP 400)
- The integration is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### InvalidStateException

- Kind: structure (error, client)
- An error that indicates your data is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ItemError

- Kind: structure
- An error that occurred when retrieving an iterable form item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemIdentifier` | string | no | length 1..1087 | The identifier of the item that caused the error. |
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### IterableFormEntry

- Kind: structure
- An iterable form available on an asset, identified by its form type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormTypeId` | string | no | length 1..256 | The form type identifier of the iterable form (for example, `columns`), used to retrieve its items via `ListIterableForms` or `BatchGetIterableForms`. |

### IterableFormItem

- Kind: structure
- A full iterable form item with its forms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemId` | string | no |  | The unique identifier of the item. |
| `ItemName` | string | no |  | The name of the item. |
| `GlossaryTerms` | list<string> | no |  | The identifiers of the glossary terms associated with the item. |
| `Forms` | map<string, [AssetFormEntry](shapes-1.md#assetformentry)> | no |  | The forms on the item, keyed by form name. |
| `Attachments` | map<string, [AssetFormEntry](shapes-1.md#assetformentry)> | no |  | Additional attachments on the item for more context, keyed by attachment name. |

### IterableFormListItem

- Kind: structure
- A summary of an item in an iterable form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemId` | string | no |  | The unique identifier of the item. |
| `ItemName` | string | no |  | The name of the item. |
| `Description` | string | no |  | The description of the item. |
| `GlossaryTerms` | list<string> | no |  | The identifiers of the glossary terms associated with the item. |

### JDBCConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `sqlserver` |  |
| `mysql` |  |
| `oracle` |  |
| `postgresql` |  |
| `redshift` |  |

### JDBCConnectorOptions

- Kind: structure
- Additional connection options for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterPredicate` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Extra condition clause to filter data from source. For example:<br>`BillingCity='Mountain View'`<br>When using a query instead of a table name, you should validate that the query works with the specified `filterPredicate`. |
| `PartitionColumn` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of an integer column that is used for partitioning. This option works only when it's included with `lowerBound`, `upperBound`, and `numPartitions`. This option works the same way as in the Spark SQL JDBC reader. |
| `LowerBound` | long | no | range 0.. | The minimum value of `partitionColumn` that is used to decide partition stride. |
| `UpperBound` | long | no | range 0.. | The maximum value of `partitionColumn` that is used to decide partition stride. |
| `NumPartitions` | long | no | range 0.. | The number of partitions. This value, along with `lowerBound` (inclusive) and `upperBound` (exclusive), form partition strides for generated `WHERE` clause expressions that are used to split the `partitionColumn`. |
| `JobBookmarkKeys` | list<string> | no |  | The name of the job bookmark keys on which to sort. |
| `JobBookmarkKeysSortOrder` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies an ascending or descending sort order. |
| `DataTypeMapping` | map<[JDBCDataType](shapes-3.md#jdbcdatatype), [GlueRecordType](shapes-2.md#gluerecordtype)> | no |  | Custom data type mapping that builds a mapping from a JDBC data type to an Glue data type. For example, the option `"dataTypeMapping":{"FLOAT":"STRING"}` maps data fields of JDBC type `FLOAT` into the Java `String` type by calling the `ResultSet.getString()` method of the driver, and uses it to build the Glue record. The `ResultSet` object is implemented by each driver, so the behavior is specific to the driver you use. Refer to the documentation for your JDBC driver to understand how the driver performs the conversions. |

### JDBCConnectorSource

- Kind: structure
- Specifies a connector to a JDBC data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection that is associated with the connector. |
| `ConnectorName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of a connector that assists with accessing the data store in Glue Studio. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of connection, such as marketplace.jdbc or custom.jdbc, designating a connection to a JDBC data store. |
| `AdditionalOptions` | [JDBCConnectorOptions](shapes-3.md#jdbcconnectoroptions) | no |  | Additional connection options for the connector. |
| `ConnectionTable` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the data source. |
| `Query` | string | no | pattern `^([\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\s])*$` | The table or SQL query to get the data from. You can specify either `ConnectionTable` or `query`, but not both. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the custom JDBC source. |

### JDBCConnectorTarget

- Kind: structure
- Specifies a data target that writes to Amazon S3 in Apache Parquet columnar storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection that is associated with the connector. |
| `ConnectionTable` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the data target. |
| `ConnectorName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of a connector that will be used. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of connection, such as marketplace.jdbc or custom.jdbc, designating a connection to a JDBC data target. |
| `AdditionalOptions` | map<string, string> | no |  | Additional connection options for the connector. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the JDBC target. |

### JDBCDataType

- Kind: enum

| Value | Description |
|---|---|
| `ARRAY` |  |
| `BIGINT` |  |
| `BINARY` |  |
| `BIT` |  |
| `BLOB` |  |
| `BOOLEAN` |  |
| `CHAR` |  |
| `CLOB` |  |
| `DATALINK` |  |
| `DATE` |  |
| `DECIMAL` |  |
| `DISTINCT` |  |
| `DOUBLE` |  |
| `FLOAT` |  |
| `INTEGER` |  |
| `JAVA_OBJECT` |  |
| `LONGNVARCHAR` |  |
| `LONGVARBINARY` |  |
| `LONGVARCHAR` |  |
| `NCHAR` |  |
| `NCLOB` |  |
| `NULL` |  |
| `NUMERIC` |  |
| `NVARCHAR` |  |
| `OTHER` |  |
| `REAL` |  |
| `REF` |  |
| `REF_CURSOR` |  |
| `ROWID` |  |
| `SMALLINT` |  |
| `SQLXML` |  |
| `STRUCT` |  |
| `TIME` |  |
| `TIME_WITH_TIMEZONE` |  |
| `TIMESTAMP` |  |
| `TIMESTAMP_WITH_TIMEZONE` |  |
| `TINYINT` |  |
| `VARBINARY` |  |
| `VARCHAR` |  |

### JdbcMetadataEntry

- Kind: enum

| Value | Description |
|---|---|
| `COMMENTS` |  |
| `RAWTYPES` |  |

### JdbcTarget

- Kind: structure
- Specifies a JDBC data store to crawl.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no |  | The name of the connection to use to connect to the JDBC target. |
| `Path` | string | no |  | The path of the JDBC target. |
| `Exclusions` | list<string> | no |  | A list of glob patterns used to exclude from the crawl. For more information, see [Catalog Tables with a Crawler](https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html). |
| `EnableAdditionalMetadata` | list<[JdbcMetadataEntry](shapes-3.md#jdbcmetadataentry)> | no |  | Specify a value of `RAWTYPES` or `COMMENTS` to enable additional metadata in table responses. `RAWTYPES` provides the native-level datatype. `COMMENTS` provides comments associated with a column or table in the database.<br>If you do not need additional metadata, keep the field empty. |

### JobBookmarkEntry

- Kind: structure
- Defines a point that a job can resume processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no |  | The name of the job in question. |
| `Version` | integer | no | model default `0` | The version of the job. |
| `Run` | integer | no | model default `0` | The run ID number. |
| `Attempt` | integer | no | model default `0` | The attempt ID number. |
| `PreviousRunId` | string | no |  | The unique run identifier associated with the previous job run. |
| `RunId` | string | no |  | The run ID number. |
| `JobBookmark` | string | no |  | The bookmark itself. |

### JobBookmarksEncryption

- Kind: structure
- Specifies how job bookmark data should be encrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobBookmarksEncryptionMode` | [JobBookmarksEncryptionMode](shapes-3.md#jobbookmarksencryptionmode) | no |  | The encryption mode to use for job bookmarks data. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data. |

### JobBookmarksEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `CSE-KMS` |  |

### JobCommand

- Kind: structure
- Specifies code that runs when a job is run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the job command. For an Apache Spark ETL job, this must be `glueetl`. For a Python shell job, it must be `pythonshell`. For an Apache Spark streaming ETL job, this must be `gluestreaming`. For a Ray job, this must be `glueray`. |
| `ScriptLocation` | string | no | length 0..400000 | Specifies the Amazon Simple Storage Service (Amazon S3) path to a script that runs a job. |
| `PythonVersion` | string | no | pattern `^([2-3]\|3[.]9)$` | The Python version being used to run a Python shell job. Allowed values are 2 or 3. |
| `Runtime` | string | no | length 0..64; pattern `.*` | In Ray jobs, Runtime is used to specify the versions of Ray, Python and additional libraries available in your environment. This field is not used in other job types. For supported runtime environment values, see [Supported Ray runtime environments](https://docs.aws.amazon.com/glue/latest/dg/ray-jobs-section.html) in the Glue Developer Guide. |

### JobMode

- Kind: enum

| Value | Description |
|---|---|
| `SCRIPT` |  |
| `VISUAL` |  |
| `NOTEBOOK` |  |

### JobRunState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMEOUT` |  |
| `ERROR` |  |
| `WAITING` |  |
| `EXPIRED` |  |

### Join

- Kind: structure
- Specifies a transform that joins two datasets into one dataset using a comparison phrase on the specified data property keys. You can use inner, outer, left, right, left semi, and left anti joins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 2..2 | The data inputs identified by their node names. |
| `JoinType` | [JoinType](shapes-3.md#jointype) | yes |  | Specifies the type of join to be performed on the datasets. |
| `Columns` | list<[JoinColumn](shapes-3.md#joincolumn)> | yes | length 2..2 | A list of the two columns to be joined. |

### JoinColumn

- Kind: structure
- Specifies a column to be joined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The column to be joined. |
| `Keys` | list<list<string>> | yes |  | The key of the column to be joined. |

### JoinType

- Kind: enum

| Value | Description |
|---|---|
| `equijoin` |  |
| `left` |  |
| `right` |  |
| `outer` |  |
| `leftsemi` |  |
| `leftanti` |  |

### JsonClassifier

- Kind: structure
- A classifier for `JSON` content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `CreationTime` | timestamp | no |  | The time that this classifier was registered. |
| `LastUpdated` | timestamp | no |  | The time that this classifier was last updated. |
| `Version` | long | no | model default `0` | The version of this classifier. |
| `JsonPath` | string | yes |  | A `JsonPath` string defining the JSON data for the classifier to classify. Glue supports a subset of JsonPath, as described in [Writing JsonPath Custom Classifiers](https://docs.aws.amazon.com/glue/latest/dg/custom-classifier.html#custom-classifier-json). |

### KMSKeyNotAccessibleFault

- Kind: structure (error, client, HTTP 400)
- The KMS key specified is not accessible.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### KafkaStreamingSourceOptions

- Kind: structure
- Additional options for streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BootstrapServers` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A list of bootstrap server URLs, for example, as `b-1.vpc-test-2.o4q88o.c6.kafka.us-east-1.amazonaws.com:9094`. This option must be specified in the API call or defined in the table metadata in the Data Catalog. |
| `SecurityProtocol` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The protocol used to communicate with brokers. The possible values are `"SSL"` or `"PLAINTEXT"`. |
| `ConnectionName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection. |
| `TopicName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The topic name as specified in Apache Kafka. You must specify at least one of `"topicName"`, `"assign"` or `"subscribePattern"`. |
| `Assign` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The specific `TopicPartitions` to consume. You must specify at least one of `"topicName"`, `"assign"` or `"subscribePattern"`. |
| `SubscribePattern` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A Java regex string that identifies the topic list to subscribe to. You must specify at least one of `"topicName"`, `"assign"` or `"subscribePattern"`. |
| `Classification` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | An optional classification. |
| `Delimiter` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the delimiter character. |
| `StartingOffsets` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The starting position in the Kafka topic to read data from. The possible values are `"earliest"` or `"latest"`. The default value is `"latest"`. |
| `EndingOffsets` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The end point when a batch query is ended. Possible values are either `"latest"` or a JSON string that specifies an ending offset for each `TopicPartition`. |
| `PollTimeoutMs` | long | no | range 0.. | The timeout in milliseconds to poll data from Kafka in Spark job executors. The default value is `512`. |
| `NumRetries` | integer | no | range 0.. | The number of times to retry before failing to fetch Kafka offsets. The default value is `3`. |
| `RetryIntervalMs` | long | no | range 0.. | The time in milliseconds to wait before retrying to fetch Kafka offsets. The default value is `10`. |
| `MaxOffsetsPerTrigger` | long | no | range 0.. | The rate limit on the maximum number of offsets that are processed per trigger interval. The specified total number of offsets is proportionally split across `topicPartitions` of different volumes. The default value is null, which means that the consumer reads all offsets until the known latest offset. |
| `MinPartitions` | integer | no | range 0.. | The desired minimum number of partitions to read from Kafka. The default value is null, which means that the number of spark partitions is equal to the number of Kafka partitions. |
| `IncludeHeaders` | boolean | no |  | Whether to include the Kafka headers. When the option is set to "true", the data output will contain an additional column named "glue_streaming_kafka_headers" with type `Array[Struct(key: String, value: String)]`. The default value is "false". This option is available in Glue version 3.0 or later only. |
| `AddRecordTimestamp` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | When this option is set to 'true', the data output will contain an additional column named "\_\_src_timestamp" that indicates the time when the corresponding record received by the topic. The default value is 'false'. This option is supported in Glue version 4.0 or later. |
| `EmitConsumerLagMetrics` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | When this option is set to 'true', for each batch, it will emit the metrics for the duration between the oldest record received by the topic and the time it arrives in Glue to CloudWatch. The metric's name is "glue.driver.streaming.maxConsumerLagInMs". The default value is 'false'. This option is supported in Glue version 4.0 or later. |
| `StartingTimestamp` | timestamp | no |  | The timestamp of the record in the Kafka topic to start reading data from. The possible values are a timestamp string in UTC format of the pattern `yyyy-mm-ddTHH:MM:SSZ` (where Z represents a UTC timezone offset with a +/-. For example: "2023-04-04T08:00:00+08:00").<br>Only one of `StartingTimestamp` or `StartingOffsets` must be set. |

### KeySchemaElement

- Kind: structure
- A partition key pair consisting of a name and a type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a partition key. |
| `Type` | string | yes | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of a partition key. |

### LabelingSetGenerationTaskRunProperties

- Kind: structure
- Specifies configuration properties for a labeling set generation task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputS3Path` | string | no |  | The Amazon Simple Storage Service (Amazon S3) path where you will generate the labeling set. |

### LakeFormationConfiguration

- Kind: structure
- Specifies Lake Formation configuration settings for the crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UseLakeFormationCredentials` | boolean | no |  | Specifies whether to use Lake Formation credentials for the crawler instead of the IAM role credentials. |
| `AccountId` | string | no | length 0..12 | Required for cross account crawls. For same account crawls as the target data, this can be left as null. |

### Language

- Kind: enum

| Value | Description |
|---|---|
| `PYTHON` |  |
| `SCALA` |  |

### LastActiveDefinition

- Kind: structure
- When there are multiple versions of a blueprint and the latest version has some errors, this attribute indicates the last successful blueprint definition that is available with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..512 | The description of the blueprint. |
| `LastModifiedOn` | timestamp | no |  | The date and time the blueprint was last modified. |
| `ParameterSpec` | string | no | length 1..131072 | A JSON string specifying the parameters for the blueprint. |
| `BlueprintLocation` | string | no |  | Specifies a path in Amazon S3 where the blueprint is published by the Glue developer. |
| `BlueprintServiceLocation` | string | no |  | Specifies a path in Amazon S3 where the blueprint is copied when you create or update the blueprint. |

### LastCrawlInfo

- Kind: structure
- Status and error information about the most recent crawl.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [LastCrawlStatus](shapes-3.md#lastcrawlstatus) | no |  | Status of the last crawl. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | If an error occurred, the error information about the last crawl. |
| `LogGroup` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The log group for the last crawl. |
| `LogStream` | string | no | length 1..512; pattern `^[^:*]*$` | The log stream for the last crawl. |
| `MessagePrefix` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The prefix for a message about this crawl. |
| `StartTime` | timestamp | no |  | The time at which the crawl started. |

### LastCrawlStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `CANCELLED` |  |
| `FAILED` |  |

### LastRefreshType

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `INCREMENTAL` |  |

### LineageConfiguration

- Kind: structure
- Specifies data lineage configuration settings for the crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerLineageSettings` | [CrawlerLineageSettings](shapes-1.md#crawlerlineagesettings) | no |  | Specifies whether data lineage is enabled for the crawler. Valid values are:<br>- ENABLE: enables data lineage for the crawler<br>- DISABLE: disables data lineage for the crawler |

### LineageExport

- Kind: structure
- The export setting for lineage events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether lineage events are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |

### LineageForm

- Kind: structure
- The details of a metadata form on a lineage node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no |  | The name of the metadata form type. |
| `Content` | string | no |  | The content of the metadata form, as a JSON string. |

### LineageNodeReference

- Kind: structure
- A reference to a lineage node, returned in the upstream and downstream node lists. Use its ID with `GetLineageNode` to retrieve the full node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..36 | The ID of the referenced lineage node. |

### LineageTarget

- Kind: structure
- Specifies a lineage source from which the crawler synchronizes lineage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | yes |  | The name of the connection to use to connect to the lineage source. |

### Location

- Kind: structure
- The location of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Jdbc` | list<[CodeGenNodeArg](shapes-1.md#codegennodearg)> | no | length 0..50 | A JDBC location. |
| `S3` | list<[CodeGenNodeArg](shapes-1.md#codegennodearg)> | no | length 0..50 | An Amazon Simple Storage Service (Amazon S3) location. |
| `DynamoDB` | list<[CodeGenNodeArg](shapes-1.md#codegennodearg)> | no | length 0..50 | An Amazon DynamoDB table location. |

### Logical

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `ANY` |  |

### LogicalOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### LongColumnStatisticsData

- Kind: structure
- Defines column statistics supported for integer data columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumValue` | long | no | model default `0` | The lowest value in the column. |
| `MaximumValue` | long | no | model default `0` | The highest value in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |
| `NumberOfDistinctValues` | long | yes | range 0..; model default `0` | The number of distinct values in a column. |

### MLTransformNotReadyException

- Kind: structure (error, client)
- The machine learning transform is not ready to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### MLUserDataEncryption

- Kind: structure
- The encryption-at-rest settings of the transform that apply to accessing user data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlUserDataEncryptionMode` | [MLUserDataEncryptionModeString](shapes-3.md#mluserdataencryptionmodestring) | yes |  | The encryption mode applied to user data. Valid values are:<br>- DISABLED: encryption is disabled<br>- SSEKMS: use of server-side encryption with Key Management Service (SSE-KMS) for user data stored in Amazon S3. |
| `KmsKeyId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID for the customer-provided KMS key. |

### MLUserDataEncryptionModeString

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SSE-KMS` |  |

### ManagedCrawlerDetails

- Kind: structure
- Details of a crawler that Glue creates and manages to synchronize a federated catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerArn` | string | no |  | The ARN of the managed crawler. |
| `Status` | [CrawlerProvisioningStatus](shapes-1.md#crawlerprovisioningstatus) | yes |  | The provisioning status of the managed crawler: `PROVISIONING`, `PROVISIONED`, or `FAILED`. |
| `Error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | The error that occurred when provisioning the managed crawler failed. |

### Mapping

- Kind: structure
- Specifies the mapping of data property keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ToKey` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | After the apply mapping, what the name of the column should be. Can be the same as `FromPath`. |
| `FromPath` | list<string> | no |  | The table or column to be modified. |
| `FromType` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of the data to be modified. |
| `ToType` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The data type that the data is to be modified to. |
| `Dropped` | boolean | no |  | If true, then the column is removed. |
| `Children` | list<[Mapping](shapes-3.md#mapping)> | no |  | Only applicable to nested data structures. If you want to change the parent structure, but also one of its children, you can fill out this data strucutre. It is also `Mapping`, but its `FromPath` will be the parent's `FromPath` plus the `FromPath` from this structure.<br>For the children part, suppose you have the structure:<br>`{ "FromPath": "OuterStructure", "ToKey": "OuterStructure", "ToType": "Struct", "Dropped": false, "Chidlren": [{ "FromPath": "inner", "ToKey": "inner", "ToType": "Double", "Dropped": false, }] }`<br>You can specify a `Mapping` that looks like:<br>`{ "FromPath": "OuterStructure", "ToKey": "OuterStructure", "ToType": "Struct", "Dropped": false, "Chidlren": [{ "FromPath": "inner", "ToKey": "inner", "ToType": "Double", "Dropped": false, }] }` |

### MappingEntry

- Kind: structure
- Defines a mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTable` | string | no |  | The name of the source table. |
| `SourcePath` | string | no |  | The source path. |
| `SourceType` | string | no |  | The source type. |
| `TargetTable` | string | no |  | The target table. |
| `TargetPath` | string | no |  | The target path. |
| `TargetType` | string | no |  | The target type. |

### MaterializedViewRefreshState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### MaterializedViewRefreshTaskNotRunningException

- Kind: structure (error, client)
- Exception thrown when stopping a task that is not in running state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### MaterializedViewRefreshTaskRun

- Kind: structure
- The object that shows the details of the materialized view refresh task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerId` | string | no | length 0..12 | The Amazon Web Services account ID. |
| `MaterializedViewRefreshTaskRunId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the materialized view refresh task run. |
| `DatabaseName` | string | no |  | The database where the table resides. |
| `TableName` | string | no |  | The name of the materialized view. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the account ID is used by default. |
| `Role` | string | no |  | The IAM role that the service assumes to run the materialized view refresh task. |
| `Status` | [MaterializedViewRefreshState](shapes-3.md#materializedviewrefreshstate) | no |  | The status of the task run. |
| `CreationTime` | timestamp | no |  | The time that this task was created. |
| `LastUpdated` | timestamp | no |  | The last point in time when this task was modified. |
| `StartTime` | timestamp | no |  | The start time of the task. |
| `EndTime` | timestamp | no |  | The end time of the task. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error message for the job. |
| `DPUSeconds` | double | no | range 0.0..; model default `0` | The calculated DPU usage in seconds for all autoscaled workers. |
| `RefreshType` | [MaterializedViewRefreshType](shapes-3.md#materializedviewrefreshtype) | no |  | The type of the refresh task run. Either FULL or INCREMENTAL. |
| `ProcessedBytes` | long | no | range 0.. | The number of bytes the refresh task run has scanned to refresh the materialized view. |

### MaterializedViewRefreshTaskRunningException

- Kind: structure (error, client)
- Exception thrown when a task is already in running state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### MaterializedViewRefreshTaskStoppingException

- Kind: structure (error, client)
- Exception thrown when a task is already in stopping state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### MaterializedViewRefreshType

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `INCREMENTAL` |  |

### Merge

- Kind: structure
- Specifies a transform that merges a `DynamicFrame` with a staging `DynamicFrame` based on the specified primary keys to identify records. Duplicate records (records with the same primary keys) are not de-duplicated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 2..2 | The data inputs identified by their node names. |
| `Source` | string | yes | pattern `^[A-Za-z0-9_-]*$` | The source `DynamicFrame` that will be merged with a staging `DynamicFrame`. |
| `PrimaryKeys` | list<list<string>> | yes |  | The list of primary key fields to match records from the source and staging dynamic frames. |

### MetadataKeyValuePair

- Kind: structure
- A structure containing a key value pair for metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataKey` | string | no | length 1..128; pattern `^[a-zA-Z0-9+-=._./@]+$` | A metadata key. |
| `MetadataValue` | string | no | length 1..256; pattern `^[a-zA-Z0-9+-=._./@]+$` | A metadata key’s corresponding value. |

### MetadataOperation

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |

### MetricBasedObservation

- Kind: structure
- Describes the metric based observation generated based on evaluated data quality metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality metric used for generating the observation. |
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `MetricValues` | [DataQualityMetricValues](shapes-2.md#dataqualitymetricvalues) | no |  | An object of type `DataQualityMetricValues` representing the analysis of the data quality metric value. |
| `NewRules` | list<string> | no |  | A list of new data quality rules generated as part of the observation based on the data quality metric value. |

### MicrosoftSQLServerCatalogSource

- Kind: structure
- Specifies a Microsoft SQL server data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |

### MicrosoftSQLServerCatalogTarget

- Kind: structure
- Specifies a target that uses Microsoft SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |

### MongoDBTarget

- Kind: structure
- Specifies an Amazon DocumentDB or MongoDB data store to crawl.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no |  | The name of the connection to use to connect to the Amazon DocumentDB or MongoDB target. |
| `Path` | string | no |  | The path of the Amazon DocumentDB or MongoDB target (database/collection). |
| `ScanAll` | boolean | no |  | Indicates whether to scan all the records, or to sample rows from the table. Scanning all the records can take a long time when the table is not a high throughput table.<br>A value of `true` means to scan all records, while a value of `false` means to sample the records. If no value is specified, the value defaults to `true`. |

### MySQLCatalogSource

- Kind: structure
- Specifies a MySQL data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |

### MySQLCatalogTarget

- Kind: structure
- Specifies a target that uses MySQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
