---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 5/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L48170-L48180 (shape `SchemaDiffType`, lines 48170-48180 of the model file, verbatim):

```json
    "com.amazonaws.glue#SchemaDiffType": {
      "type": "enum",
      "members": {
        "SYNTAX_DIFF": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SYNTAX_DIFF"
          }
        }
      }
    },
```

## Options / Props

### AssetsExportResult

- Kind: structure
- The export setting and current export state for asset metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether asset metadata is exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |
| `S3TablesExportState` | [S3TablesExportState](shapes-5.md#s3tablesexportstate) | no |  | The current state of the asset metadata export to S3 Tables. |

### AssetsSyncConfiguration

- Kind: structure
- Configuration for synchronizing assets from the external data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SyncStatus](shapes-5.md#syncstatus) | yes |  | Whether assets synchronization is `ENABLED` or `DISABLED`. |
| `RefreshIntervalMinutes` | integer | no | range 1440..10080 | How often assets are synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days). |
| `ManagedCrawlerDetails` | [ManagedCrawlerDetails](shapes-3.md#managedcrawlerdetails) | no |  | Details of the managed crawler that performs assets synchronization. |

### BatchGetTableOptimizerEntry

- Kind: structure
- Represents a table optimizer to retrieve in the `BatchGetTableOptimizer` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `catalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `databaseName` | string | no | length 1.. | The name of the database in the catalog in which the table resides. |
| `tableName` | string | no | length 1.. | The name of the table. |
| `type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | no |  | The type of table optimizer. |

### BatchGetTableOptimizerError

- Kind: structure
- Contains details on one of the errors in the error list returned by the `BatchGetTableOptimizer` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | An `ErrorDetail` object containing code and message details about the error. |
| `catalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `databaseName` | string | no | length 1.. | The name of the database in the catalog in which the table resides. |
| `tableName` | string | no | length 1.. | The name of the table. |
| `type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | no |  | The type of table optimizer. |

### BatchUpdatePartitionRequestEntry

- Kind: structure
- A structure that contains the values and structure used to update a partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionValueList` | list<string> | yes | length 0..100 | A list of values defining the partitions. |
| `PartitionInput` | [PartitionInput](shapes-5.md#partitioninput) | yes |  | The structure used to update a partition. |

### CatalogKafkaSource

- Kind: structure
- Specifies an Apache Kafka data store in the Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `WindowSize` | integer | no | range 0.. | The amount of time to spend processing each micro batch. |
| `DetectSchema` | boolean | no |  | Whether to automatically determine the schema from the incoming data. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `StreamingOptions` | [KafkaStreamingSourceOptions](shapes-3.md#kafkastreamingsourceoptions) | no |  | Specifies the streaming options. |
| `DataPreviewOptions` | [StreamingDataPreviewOptions](shapes-5.md#streamingdatapreviewoptions) | no |  | Specifies options related to data preview for viewing a sample of your data. |

### CatalogKinesisSource

- Kind: structure
- Specifies a Kinesis data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `WindowSize` | integer | no | range 0.. | The amount of time to spend processing each micro batch. |
| `DetectSchema` | boolean | no |  | Whether to automatically determine the schema from the incoming data. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `StreamingOptions` | [KinesisStreamingSourceOptions](shapes-5.md#kinesisstreamingsourceoptions) | no |  | Additional options for the Kinesis streaming data source. |
| `DataPreviewOptions` | [StreamingDataPreviewOptions](shapes-5.md#streamingdatapreviewoptions) | no |  | Additional options for data preview. |

### ColumnStatistics

- Kind: structure
- Represents the generated column-level statistics for a table or partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of column which statistics belong to. |
| `ColumnType` | string | yes | length 0..20000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the column. |
| `AnalyzedTime` | timestamp | yes |  | The timestamp of when column statistics were generated. |
| `StatisticsData` | [ColumnStatisticsData](shapes-5.md#columnstatisticsdata) | yes |  | A `ColumnStatisticData` object that contains the statistics data values. |

### ColumnStatisticsData

- Kind: structure
- Contains the individual types of column statistics data. Only one data object should be set and indicated by the `Type` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ColumnStatisticsType](shapes-1.md#columnstatisticstype) | yes |  | The type of column statistics data. |
| `BooleanColumnStatisticsData` | [BooleanColumnStatisticsData](shapes-1.md#booleancolumnstatisticsdata) | no |  | Boolean column statistics data. |
| `DateColumnStatisticsData` | [DateColumnStatisticsData](shapes-2.md#datecolumnstatisticsdata) | no |  | Date column statistics data. |
| `DecimalColumnStatisticsData` | [DecimalColumnStatisticsData](shapes-2.md#decimalcolumnstatisticsdata) | no |  | Decimal column statistics data. UnscaledValues within are Base64-encoded binary objects storing big-endian, two's complement representations of the decimal's unscaled value. |
| `DoubleColumnStatisticsData` | [DoubleColumnStatisticsData](shapes-2.md#doublecolumnstatisticsdata) | no |  | Double column statistics data. |
| `LongColumnStatisticsData` | [LongColumnStatisticsData](shapes-3.md#longcolumnstatisticsdata) | no |  | Long column statistics data. |
| `StringColumnStatisticsData` | [StringColumnStatisticsData](shapes-5.md#stringcolumnstatisticsdata) | no |  | String column statistics data. |
| `BinaryColumnStatisticsData` | [BinaryColumnStatisticsData](shapes-1.md#binarycolumnstatisticsdata) | no |  | Binary column statistics data. |

### ColumnStatisticsError

- Kind: structure
- Encapsulates a `ColumnStatistics` object that failed and the reason for failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnStatistics` | [ColumnStatistics](shapes-5.md#columnstatistics) | no |  | The `ColumnStatistics` of the column. |
| `Error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | An error message with the reason for the failure of an operation. |

### ColumnStatisticsTaskSettings

- Kind: structure
- The settings for a column statistics task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | The name of the database where the table resides. |
| `TableName` | string | no |  | The name of the table for which to generate column statistics. |
| `Schedule` | [Schedule](shapes-5.md#schedule) | no |  | A schedule for running the column statistics, specified in CRON syntax. |
| `ColumnNameList` | list<string> | no |  | A list of column names for which to run statistics. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. |
| `Role` | string | no |  | The role used for running the column statistics. |
| `SampleSize` | double | no | range 0..100; model default `0` | The percentage of data to sample. |
| `SecurityConfiguration` | string | no | length 0..128 | Name of the security configuration that is used to encrypt CloudWatch logs. |
| `ScheduleType` | [ScheduleType](shapes-5.md#scheduletype) | no |  | The type of schedule for a column statistics task. Possible values may be `CRON` or `AUTO`. |
| `SettingSource` | [SettingSource](shapes-5.md#settingsource) | no |  | The source of setting the column statistics task. Possible values may be `CATALOG` or `TABLE`. |
| `LastExecutionAttempt` | [ExecutionAttempt](shapes-2.md#executionattempt) | no |  | The last `ExecutionAttempt` for the column statistics task run. |

### CrawlerTargets

- Kind: structure
- Specifies data stores to crawl.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Targets` | list<[S3Target](shapes-5.md#s3target)> | no |  | Specifies Amazon Simple Storage Service (Amazon S3) targets. |
| `JdbcTargets` | list<[JdbcTarget](shapes-3.md#jdbctarget)> | no |  | Specifies JDBC targets. |
| `MongoDBTargets` | list<[MongoDBTarget](shapes-3.md#mongodbtarget)> | no |  | Specifies Amazon DocumentDB or MongoDB targets. |
| `DynamoDBTargets` | list<[DynamoDBTarget](shapes-2.md#dynamodbtarget)> | no |  | Specifies Amazon DynamoDB targets. |
| `CatalogTargets` | list<[CatalogTarget](shapes-1.md#catalogtarget)> | no |  | Specifies Glue Data Catalog targets. |
| `DeltaTargets` | list<[DeltaTarget](shapes-2.md#deltatarget)> | no |  | Specifies Delta data store targets. |
| `IcebergTargets` | list<[IcebergTarget](shapes-3.md#icebergtarget)> | no |  | Specifies Apache Iceberg data store targets. |
| `HudiTargets` | list<[HudiTarget](shapes-2.md#huditarget)> | no |  | Specifies Apache Hudi data store targets. |
| `LineageTargets` | list<[LineageTarget](shapes-3.md#lineagetarget)> | no |  | Specifies lineage targets. |

### DataQualityExportResult

- Kind: structure
- The export setting and current export state for data quality results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether data quality results are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |
| `S3TablesExportState` | [S3TablesExportState](shapes-5.md#s3tablesexportstate) | no |  | The current state of the data quality results export to S3 Tables. Data quality results are exported as they are produced, so this export has no `ENABLING` state. |

### DirectKafkaSource

- Kind: structure
- Specifies an Apache Kafka data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `StreamingOptions` | [KafkaStreamingSourceOptions](shapes-3.md#kafkastreamingsourceoptions) | no |  | Specifies the streaming options. |
| `WindowSize` | integer | no | range 0.. | The amount of time to spend processing each micro batch. |
| `DetectSchema` | boolean | no |  | Whether to automatically determine the schema from the incoming data. |
| `DataPreviewOptions` | [StreamingDataPreviewOptions](shapes-5.md#streamingdatapreviewoptions) | no |  | Specifies options related to data preview for viewing a sample of your data. |

### DirectKinesisSource

- Kind: structure
- Specifies a direct Amazon Kinesis data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `WindowSize` | integer | no | range 0.. | The amount of time to spend processing each micro batch. |
| `DetectSchema` | boolean | no |  | Whether to automatically determine the schema from the incoming data. |
| `StreamingOptions` | [KinesisStreamingSourceOptions](shapes-5.md#kinesisstreamingsourceoptions) | no |  | Additional options for the Kinesis streaming data source. |
| `DataPreviewOptions` | [StreamingDataPreviewOptions](shapes-5.md#streamingdatapreviewoptions) | no |  | Additional options for data preview. |

### EntityConfiguration

- Kind: structure
- Configuration that defines how to interact with a specific data entity through the REST API, including its access patterns and schema definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceConfiguration` | [SourceConfiguration](shapes-5.md#sourceconfiguration) | no |  | The source configuration that defines how to make requests to access this entity's data through the REST API. |
| `Schema` | map<string, [FieldDefinition](shapes-2.md#fielddefinition)> | no |  | The schema definition for this entity, including field names, types, and other metadata that describes the structure of the data. |

### FederatedCatalog

- Kind: structure
- A catalog that points to an entity outside the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | length 1..512; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the federated catalog. |
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to an external data source, for example a Redshift-federated catalog. |
| `ConnectionType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of connection used to access the federated catalog, specifying the protocol or method for connection to the external data source. |
| `SyncConfiguration` | [SyncConfiguration](shapes-5.md#syncconfiguration) | no |  | Configuration for synchronizing assets and lineage from the external data source into the federated catalog. |

### GovernedCatalogSource

- Kind: structure
- Specifies the data store in the governed Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database table to read from. |
| `PartitionPredicate` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Partitions satisfying this predicate are deleted. Files within the retention period in these partitions are not deleted. Set to `""` – empty by default. |
| `AdditionalOptions` | [S3SourceAdditionalOptions](shapes-5.md#s3sourceadditionaloptions) | no |  | Specifies additional connection options. |

### KinesisStreamingSourceOptions

- Kind: structure
- Additional options for the Amazon Kinesis streaming data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointUrl` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The URL of the Kinesis endpoint. |
| `StreamName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the Kinesis data stream. |
| `Classification` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | An optional classification. |
| `Delimiter` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the delimiter character. |
| `StartingPosition` | [StartingPosition](shapes-5.md#startingposition) | no |  | The starting position in the Kinesis data stream to read data from. The possible values are `"latest"`, `"trim_horizon"`, `"earliest"`, or a timestamp string in UTC format in the pattern `yyyy-mm-ddTHH:MM:SSZ` (where `Z` represents a UTC timezone offset with a +/-. For example: "2023-04-04T08:00:00-04:00"). The default value is `"latest"`.<br>Note: Using a value that is a timestamp string in UTC format for "startingPosition" is supported only for Glue version 4.0 or later. |
| `MaxFetchTimeInMs` | long | no | range 0.. | The maximum time spent for the job executor to read records for the current batch from the Kinesis data stream, specified in milliseconds (ms). Multiple `GetRecords` API calls may be made within this time. The default value is `1000`. |
| `MaxFetchRecordsPerShard` | long | no | range 0.. | The maximum number of records to fetch per shard in the Kinesis data stream per microbatch. Note: The client can exceed this limit if the streaming job has already read extra records from Kinesis (in the same get-records call). If `MaxFetchRecordsPerShard` needs to be strict then it needs to be a multiple of `MaxRecordPerRead`. The default value is `100000`. |
| `MaxRecordPerRead` | long | no | range 0.. | The maximum number of records to fetch from the Kinesis data stream in each getRecords operation. The default value is `10000`. |
| `AddIdleTimeBetweenReads` | boolean | no |  | Adds a time delay between two consecutive getRecords operations. The default value is `"False"`. This option is only configurable for Glue version 2.0 and above. |
| `IdleTimeBetweenReadsInMs` | long | no | range 0.. | The minimum time delay between two consecutive getRecords operations, specified in ms. The default value is `1000`. This option is only configurable for Glue version 2.0 and above. |
| `DescribeShardInterval` | long | no | range 0.. | The minimum time interval between two ListShards API calls for your script to consider resharding. The default value is `1s`. |
| `NumRetries` | integer | no | range 0.. | The maximum number of retries for Kinesis Data Streams API requests. The default value is `3`. |
| `RetryIntervalMs` | long | no | range 0.. | The cool-off time period (specified in ms) before retrying the Kinesis Data Streams API call. The default value is `1000`. |
| `MaxRetryIntervalMs` | long | no | range 0.. | The maximum cool-off time period (specified in ms) between two retries of a Kinesis Data Streams API call. The default value is `10000`. |
| `AvoidEmptyBatches` | boolean | no |  | Avoids creating an empty microbatch job by checking for unread data in the Kinesis data stream before the batch is started. The default value is `"False"`. |
| `StreamArn` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Resource Name (ARN) of the Kinesis data stream. |
| `RoleArn` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Resource Name (ARN) of the role to assume using AWS Security Token Service (AWS STS). This role must have permissions for describe or read record operations for the Kinesis data stream. You must use this parameter when accessing a data stream in a different account. Used in conjunction with `"awsSTSSessionName"`. |
| `RoleSessionName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | An identifier for the session assuming the role using AWS STS. You must use this parameter when accessing a data stream in a different account. Used in conjunction with `"awsSTSRoleARN"`. |
| `AddRecordTimestamp` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | When this option is set to 'true', the data output will contain an additional column named "\_\_src_timestamp" that indicates the time when the corresponding record received by the stream. The default value is 'false'. This option is supported in Glue version 4.0 or later. |
| `EmitConsumerLagMetrics` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | When this option is set to 'true', for each batch, it will emit the metrics for the duration between the oldest record received by the stream and the time it arrives in Glue to CloudWatch. The metric's name is "glue.driver.streaming.maxConsumerLagInMs". The default value is 'false'. This option is supported in Glue version 4.0 or later. |
| `StartingTimestamp` | timestamp | no |  | The timestamp of the record in the Kinesis data stream to start reading data from. The possible values are a timestamp string in UTC format of the pattern `yyyy-mm-ddTHH:MM:SSZ` (where Z represents a UTC timezone offset with a +/-. For example: "2023-04-04T08:00:00+08:00"). |
| `FanoutConsumerARN` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon Resource Name (ARN) of the Kinesis Data Streams enhanced fan-out consumer. When specified, enables enhanced fan-out for dedicated throughput and lower latency data consumption. |

### LineageExportResult

- Kind: structure
- The export setting and current export state for lineage events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesExport` | [ExportSetting](shapes-2.md#exportsetting) | no |  | Whether lineage events are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`. |
| `S3TablesExportState` | [S3TablesExportState](shapes-5.md#s3tablesexportstate) | no |  | The current state of the lineage events export to S3 Tables. |

### LineageSyncConfiguration

- Kind: structure
- Configuration for synchronizing lineage from the external data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SyncStatus](shapes-5.md#syncstatus) | yes |  | Whether lineage synchronization is `ENABLED` or `DISABLED`. |
| `RefreshIntervalMinutes` | integer | no | range 1440..10080 | How often lineage is synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days). |
| `ManagedCrawlerDetails` | [ManagedCrawlerDetails](shapes-3.md#managedcrawlerdetails) | no |  | Details of the managed crawler that performs lineage synchronization. |

### Partition

- Kind: structure
- Represents a slice of table data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The values of the partition. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which to create the partition. |
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database table in which to create the partition. |
| `CreationTime` | timestamp | no |  | The time at which the partition was created. |
| `LastAccessTime` | timestamp | no |  | The last time at which the partition was accessed. |
| `StorageDescriptor` | [StorageDescriptor](shapes-5.md#storagedescriptor) | no |  | Provides information about the physical location where the partition is stored. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define partition parameters. |
| `LastAnalyzedTime` | timestamp | no |  | The last time at which column statistics were computed for this partition. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the partition resides. |

### PartitionInput

- Kind: structure
- The structure used to create and update a partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The values of the partition. Although this parameter is not required by the SDK, you must specify this parameter for a valid input.<br>The values for the keys for the new partition must be passed as an array of String objects that must be ordered in the same order as the partition keys appearing in the Amazon S3 prefix. Otherwise Glue will add the values to the wrong keys. |
| `LastAccessTime` | timestamp | no |  | The last time at which the partition was accessed. |
| `StorageDescriptor` | [StorageDescriptor](shapes-5.md#storagedescriptor) | no |  | Provides information about the physical location where the partition is stored. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define partition parameters. |
| `LastAnalyzedTime` | timestamp | no |  | The last time at which column statistics were computed for this partition. |

### RestConfiguration

- Kind: structure
- Configuration that defines HTTP request and response handling, validation endpoints, and entity configurations for REST API interactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalSourceConfiguration` | [SourceConfiguration](shapes-5.md#sourceconfiguration) | no |  | Global configuration settings that apply to all REST API requests for this connection type, including common request methods, paths, and parameters. |
| `ValidationEndpointConfiguration` | [SourceConfiguration](shapes-5.md#sourceconfiguration) | no |  | Configuration for the endpoint used to validate connection credentials and test connectivity during connection creation. |
| `EntityConfigurations` | map<string, [EntityConfiguration](shapes-5.md#entityconfiguration)> | no |  | A map of entity configurations that define how to interact with different data entities available through the REST API, including their schemas and access patterns. |

### S3CatalogSource

- Kind: structure
- Specifies an Amazon S3 data store in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database table to read from. |
| `PartitionPredicate` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Partitions satisfying this predicate are deleted. Files within the retention period in these partitions are not deleted. Set to `""` – empty by default. |
| `AdditionalOptions` | [S3SourceAdditionalOptions](shapes-5.md#s3sourceadditionaloptions) | no |  | Specifies additional connection options. |

### S3CsvSource

- Kind: structure
- Specifies a command-separated value (CSV) data store stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Paths` | list<string> | yes |  | A list of the Amazon S3 paths to read from. |
| `CompressionType` | [CompressionType](shapes-1.md#compressiontype) | no |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `Exclusions` | list<string> | no |  | A string containing a JSON list of Unix-style glob patterns to exclude. For example, "[\"\*\*.pdf\"]" excludes all PDF files. |
| `GroupSize` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The target group size in bytes. The default is computed based on the input data size and the size of your cluster. When there are fewer than 50,000 input files, `"groupFiles"` must be set to `"inPartition"` for this to take effect. |
| `GroupFiles` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Grouping files is turned on by default when the input contains more than 50,000 files. To turn on grouping with fewer than 50,000 files, set this parameter to "inPartition". To disable grouping when there are more than 50,000 files, set this parameter to `"none"`. |
| `Recurse` | boolean | no |  | If set to true, recursively reads files in all subdirectories under the specified paths. |
| `MaxBand` | integer | no | range 0.. | This option controls the duration in milliseconds after which the s3 listing is likely to be consistent. Files with modification timestamps falling within the last maxBand milliseconds are tracked specially when using JobBookmarks to account for Amazon S3 eventual consistency. Most users don't need to set this option. The default is 900000 milliseconds, or 15 minutes. |
| `MaxFilesInBand` | integer | no | range 0.. | This option specifies the maximum number of files to save from the last maxBand seconds. If this number is exceeded, extra files are skipped and only processed in the next job run. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Specifies additional connection options. |
| `Separator` | [Separator](shapes-5.md#separator) | yes |  | Specifies the delimiter character. The default is a comma: ",", but any other character can be specified. |
| `Escaper` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies a character to use for escaping. This option is used only when reading CSV files. The default value is `none`. If enabled, the character which immediately follows is used as-is, except for a small set of well-known escapes (`\n`, `\r`, `\t`, and `\0`). |
| `QuoteChar` | [QuoteChar](shapes-4.md#quotechar) | yes |  | Specifies the character to use for quoting. The default is a double quote: `'"'`. Set this to `-1` to turn off quoting entirely. |
| `Multiline` | boolean | no |  | A Boolean value that specifies whether a single record can span multiple lines. This can occur when a field contains a quoted new-line character. You must set this option to True if any record spans multiple lines. The default value is `False`, which allows for more aggressive file-splitting during parsing. |
| `WithHeader` | boolean | no |  | A Boolean value that specifies whether to treat the first line as a header. The default value is `False`. |
| `WriteHeader` | boolean | no |  | A Boolean value that specifies whether to write the header to output. The default value is `True`. |
| `SkipFirst` | boolean | no |  | A Boolean value that specifies whether to skip the first data line. The default value is `False`. |
| `OptimizePerformance` | boolean | no | model default `false` | A Boolean value that specifies whether to use the advanced SIMD CSV reader along with Apache Arrow based columnar memory formats. Only available in Glue version 3.0. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 CSV source. |

### S3ExcelSource

- Kind: structure
- Specifies an S3 Excel data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the S3 Excel data source. |
| `Paths` | list<string> | yes |  | The S3 paths where the Excel files are located. |
| `CompressionType` | [ParquetCompressionType](shapes-4.md#parquetcompressiontype) | no |  | The compression format used for the Excel files. |
| `Exclusions` | list<string> | no |  | Patterns to exclude specific files or paths from processing. |
| `GroupSize` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Defines the size of file groups for batch processing. |
| `GroupFiles` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies how files should be grouped for processing. |
| `Recurse` | boolean | no |  | Indicates whether to recursively process subdirectories. |
| `MaxBand` | integer | no | range 0.. | The maximum number of processing bands to use. |
| `MaxFilesInBand` | integer | no | range 0.. | The maximum number of files to process in each band. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Additional configuration options for S3 direct source processing. |
| `NumberRows` | long | no |  | The number of rows to process from each Excel file. |
| `SkipFooter` | integer | no | range 0.. | The number of rows to skip at the end of each Excel file. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | The Glue schemas to apply to the processed data. |

### S3HudiSource

- Kind: structure
- Specifies a Hudi data source stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Hudi source. |
| `Paths` | list<string> | yes |  | A list of the Amazon S3 paths to read from. |
| `AdditionalHudiOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Specifies additional options for the connector. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Hudi source. |

### S3JsonSource

- Kind: structure
- Specifies a JSON data store stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Paths` | list<string> | yes |  | A list of the Amazon S3 paths to read from. |
| `CompressionType` | [CompressionType](shapes-1.md#compressiontype) | no |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `Exclusions` | list<string> | no |  | A string containing a JSON list of Unix-style glob patterns to exclude. For example, "[\"\*\*.pdf\"]" excludes all PDF files. |
| `GroupSize` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The target group size in bytes. The default is computed based on the input data size and the size of your cluster. When there are fewer than 50,000 input files, `"groupFiles"` must be set to `"inPartition"` for this to take effect. |
| `GroupFiles` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Grouping files is turned on by default when the input contains more than 50,000 files. To turn on grouping with fewer than 50,000 files, set this parameter to "inPartition". To disable grouping when there are more than 50,000 files, set this parameter to `"none"`. |
| `Recurse` | boolean | no |  | If set to true, recursively reads files in all subdirectories under the specified paths. |
| `MaxBand` | integer | no | range 0.. | This option controls the duration in milliseconds after which the s3 listing is likely to be consistent. Files with modification timestamps falling within the last maxBand milliseconds are tracked specially when using JobBookmarks to account for Amazon S3 eventual consistency. Most users don't need to set this option. The default is 900000 milliseconds, or 15 minutes. |
| `MaxFilesInBand` | integer | no | range 0.. | This option specifies the maximum number of files to save from the last maxBand seconds. If this number is exceeded, extra files are skipped and only processed in the next job run. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Specifies additional connection options. |
| `JsonPath` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A JsonPath string defining the JSON data. |
| `Multiline` | boolean | no |  | A Boolean value that specifies whether a single record can span multiple lines. This can occur when a field contains a quoted new-line character. You must set this option to True if any record spans multiple lines. The default value is `False`, which allows for more aggressive file-splitting during parsing. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 JSON source. |

### S3ParquetSource

- Kind: structure
- Specifies an Apache Parquet data store stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data store. |
| `Paths` | list<string> | yes |  | A list of the Amazon S3 paths to read from. |
| `CompressionType` | [ParquetCompressionType](shapes-4.md#parquetcompressiontype) | no |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `Exclusions` | list<string> | no |  | A string containing a JSON list of Unix-style glob patterns to exclude. For example, "[\"\*\*.pdf\"]" excludes all PDF files. |
| `GroupSize` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The target group size in bytes. The default is computed based on the input data size and the size of your cluster. When there are fewer than 50,000 input files, `"groupFiles"` must be set to `"inPartition"` for this to take effect. |
| `GroupFiles` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Grouping files is turned on by default when the input contains more than 50,000 files. To turn on grouping with fewer than 50,000 files, set this parameter to "inPartition". To disable grouping when there are more than 50,000 files, set this parameter to `"none"`. |
| `Recurse` | boolean | no |  | If set to true, recursively reads files in all subdirectories under the specified paths. |
| `MaxBand` | integer | no | range 0.. | This option controls the duration in milliseconds after which the s3 listing is likely to be consistent. Files with modification timestamps falling within the last maxBand milliseconds are tracked specially when using JobBookmarks to account for Amazon S3 eventual consistency. Most users don't need to set this option. The default is 900000 milliseconds, or 15 minutes. |
| `MaxFilesInBand` | integer | no | range 0.. | This option specifies the maximum number of files to save from the last maxBand seconds. If this number is exceeded, extra files are skipped and only processed in the next job run. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Specifies additional connection options. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 Parquet source. |

### S3SourceAdditionalOptions

- Kind: structure
- Specifies additional connection options for the Amazon S3 data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundedSize` | long | no |  | Sets the upper limit for the target size of the dataset in bytes that will be processed. |
| `BoundedFiles` | long | no |  | Sets the upper limit for the target number of files that will be processed. |

### S3TablesConfiguration

- Kind: structure
- The S3 Tables configuration for a data catalog export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfiguration` | [ExportEncryptionConfiguration](shapes-2.md#exportencryptionconfiguration) | no |  | The encryption configuration for the table bucket that holds the exported catalog metadata. It applies only when Glue creates the table bucket. |

### S3TablesConfigurationResult

- Kind: structure
- The S3 Tables configuration for a data catalog export, including the table bucket that holds the exported catalog metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketArn` | string | no |  | The ARN of the S3 table bucket that holds the exported catalog metadata. |
| `EncryptionConfiguration` | [ExportEncryptionConfiguration](shapes-2.md#exportencryptionconfiguration) | no |  | The encryption configuration for the table bucket that holds the exported catalog metadata. |

### S3TablesExportState

- Kind: structure
- The state of an export to S3 Tables. Glue sets this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ExportStatus](shapes-2.md#exportstatus) | no |  | The current status of the export. Valid values are `ENABLING`, `ENABLED`, `DISABLING`, `DISABLED`, and `FAILED`. |

### S3Target

- Kind: structure
- Specifies a data store in Amazon Simple Storage Service (Amazon S3).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The path to the Amazon S3 target. |
| `Exclusions` | list<string> | no |  | A list of glob patterns used to exclude from the crawl. For more information, see [Catalog Tables with a Crawler](https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html). |
| `ConnectionName` | string | no |  | The name of a connection which allows a job or crawler to access data in Amazon S3 within an Amazon Virtual Private Cloud environment (Amazon VPC). |
| `SampleSize` | integer | no |  | Sets the number of files in each leaf folder to be crawled when crawling sample files in a dataset. If not set, all the files are crawled. A valid value is an integer between 1 and 249. |
| `EventQueueArn` | string | no |  | A valid Amazon SQS ARN. For example, `arn:aws:sqs:region:account:sqs`. |
| `DlqEventQueueArn` | string | no |  | A valid Amazon dead-letter SQS ARN. For example, `arn:aws:sqs:region:account:deadLetterQueue`. |

### Schedule

- Kind: structure
- A scheduling object using a `cron` statement to schedule an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |
| `State` | [ScheduleState](shapes-5.md#schedulestate) | no |  | The state of the schedule. |

### ScheduleState

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `NOT_SCHEDULED` |  |
| `TRANSITIONING` |  |

### ScheduleType

- Kind: enum

| Value | Description |
|---|---|
| `CRON` |  |
| `AUTO` |  |

### SchedulerNotRunningException

- Kind: structure (error, client)
- The specified scheduler is not running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### SchedulerRunningException

- Kind: structure (error, client)
- The specified scheduler is already running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### SchedulerTransitioningException

- Kind: structure (error, client)
- The specified scheduler is transitioning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### SchemaColumn

- Kind: structure
- A key-value pair representing a column and data type that this transform can run against. The `Schema` parameter of the `MLTransform` may contain up to 100 of these structures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column. |
| `DataType` | string | no | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The type of data in the column. |

### SchemaDiffType

- Kind: enum

| Value | Description |
|---|---|
| `SYNTAX_DIFF` |  |

### SchemaId

- Kind: structure
- The unique ID of the schema in the Glue schema registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. One of `SchemaArn` or `SchemaName` has to be provided. |
| `SchemaName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. One of `SchemaArn` or `SchemaName` has to be provided. |
| `RegistryName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema registry that contains the schema. |

### SchemaListItem

- Kind: structure
- An object that contains minimal details for a schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | the name of the registry where the schema resides. |
| `SchemaName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. |
| `SchemaArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) for the schema. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description for the schema. |
| `SchemaStatus` | [SchemaStatus](shapes-5.md#schemastatus) | no |  | The status of the schema. |
| `CreatedTime` | string | no |  | The date and time that a schema was created. |
| `UpdatedTime` | string | no |  | The date and time that a schema was updated. |

### SchemaReference

- Kind: structure
- An object that references a schema stored in the Glue Schema Registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | no |  | A structure that contains schema identity fields. Either this or the `SchemaVersionId` has to be provided. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID assigned to a version of the schema. Either this or the `SchemaId` has to be provided. |
| `SchemaVersionNumber` | long | no | range 1..100000 | The version number of the schema. |

### SchemaStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING` |  |
| `DELETING` |  |

### SchemaVersionErrorItem

- Kind: structure
- An object that contains the error details for an operation on a schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionNumber` | long | no | range 1..100000 | The version number of the schema. |
| `ErrorDetails` | [ErrorDetails](shapes-2.md#errordetails) | no |  | The details of the error for the schema version. |

### SchemaVersionListItem

- Kind: structure
- An object containing the details about a schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the schema version. |
| `VersionNumber` | long | no | range 1..100000 | The version number of the schema. |
| `Status` | [SchemaVersionStatus](shapes-5.md#schemaversionstatus) | no |  | The status of the schema version. |
| `CreatedTime` | string | no |  | The date and time the schema version was created. |

### SchemaVersionNumber

- Kind: structure
- A structure containing the schema version information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LatestVersion` | boolean | no | model default `false` | The latest version available for the schema. |
| `VersionNumber` | long | no | range 1..100000 | The version number of the schema. |

### SchemaVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING` |  |
| `FAILURE` |  |
| `DELETING` |  |

### SearchAttributeFilter

- Kind: structure
- A filter that compares an attribute value using an operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | yes | length 1..128 | The attribute name to filter on. |
| `Comparator` | [SearchFilterComparator](shapes-5.md#searchfiltercomparator) | no |  | The comparison operator. Valid values are `EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUALS`, `LESS_THAN`, `LESS_THAN_OR_EQUALS`, and `NOT_EXISTS`. This field is required. |
| `Value` | [SearchFilterValue](shapes-5.md#searchfiltervalue) | no |  | The value to compare against. |

### SearchFilterClause

- Kind: union
- A filter clause that supports nested boolean logic. Exactly one of `andAllFilters`, `orAnyFilters`, `attributeFilter`, or `mapFilter` must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AndAllFilters` | list<[SearchFilterClause](shapes-5.md#searchfilterclause)> | no | length 1..10 | A list of filter clauses that must all match (logical AND). |
| `OrAnyFilters` | list<[SearchFilterClause](shapes-5.md#searchfilterclause)> | no | length 1..10 | A list of filter clauses where at least one must match (logical OR). |
| `AttributeFilter` | [SearchAttributeFilter](shapes-5.md#searchattributefilter) | no |  | A filter on a single attribute value. |
| `MapFilter` | [SearchMapFilter](shapes-5.md#searchmapfilter) | no |  | A filter on a map attribute's key-value pair. |

### SearchFilterComparator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUALS` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUALS` |  |
| `NOT_EXISTS` |  |

### SearchFilterValue

- Kind: union
- A filter value. Exactly one of `stringValue` or `longValue` must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no | length 0..256 | A string filter value. |
| `LongValue` | long | no |  | A long integer filter value. |

### SearchMapFilter

- Kind: structure
- A filter on a map attribute's key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | yes | length 1..128 | The map attribute name to filter on. |
| `Key` | string | yes | length 1..128 | The key within the map attribute to filter on. |
| `Value` | [SearchMapFilterValue](shapes-5.md#searchmapfiltervalue) | yes |  | The value to compare against. |

### SearchMapFilterValue

- Kind: union
- A map filter value. Currently supports string comparison only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no | length 0..256 | A string filter value. |

### SearchResultItem

- Kind: structure
- A single search result item representing a matched asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the matched asset. |
| `Name` | string | no | length 1..256 | The name of the matched asset. |
| `Description` | string | no | length 0..2048 | The description of the matched asset. |
| `CreatedAt` | timestamp | no |  | The timestamp at which the matched asset was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the matched asset was last updated. |
| `AssetTypeId` | string | no | length 1..256 | The identifier of the asset type for the matched asset. |

### SearchSort

- Kind: structure
- The sort criteria for search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | yes | length 1..128 | The attribute to sort by. |
| `Order` | [SearchSortOrder](shapes-5.md#searchsortorder) | no |  | The sort order. Valid values are `ASCENDING` and `DESCENDING`. |

### SearchSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SecurityConfiguration

- Kind: structure
- Specifies a security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration. |
| `CreatedTimeStamp` | timestamp | no |  | The time at which this security configuration was created. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-4.md#encryptionconfiguration) | no |  | The encryption configuration associated with this security configuration. |

### Segment

- Kind: structure
- Defines a non-overlapping region of a table's partitions, allowing multiple requests to be run in parallel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SegmentNumber` | integer | yes | range 0..; model default `0` | The zero-based index number of the segment. For example, if the total number of segments is 4, `SegmentNumber` values range from 0 through 3. |
| `TotalSegments` | integer | yes | range 1..10 | The total number of segments. |

### SelectFields

- Kind: structure
- Specifies a transform that chooses the data property keys that you want to keep.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Paths` | list<list<string>> | yes |  | A JSON path to a variable in the data structure. |

### SelectFromCollection

- Kind: structure
- Specifies a transform that chooses one `DynamicFrame` from a collection of `DynamicFrames`. The output is the selected `DynamicFrame`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Index` | integer | yes | range 0..; model default `0` | The index for the DynamicFrame to be selected. |

### Separator

- Kind: enum

| Value | Description |
|---|---|
| `comma` |  |
| `ctrla` |  |
| `pipe` |  |
| `semicolon` |  |
| `tab` |  |

### SerDeInfo

- Kind: structure
- Information about a serialization/deserialization program (SerDe) that serves as an extractor and loader.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the SerDe. |
| `SerializationLibrary` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Usually the class that implements the SerDe. An example is `org.apache.hadoop.hive.serde2.columnar.ColumnarSerDe`. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define initialization parameters for the SerDe. |

### SessionBusyException

- Kind: structure (error, client)
- The session is currently busy processing another request and cannot accept new operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..400000 | A message describing the problem. |

### SessionCommand

- Kind: structure
- The `SessionCommand` that runs the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of the SessionCommand. Can be 'glueetl' or 'gluestreaming'. |
| `PythonVersion` | string | no | pattern `^([2-3]\|3[.]9)$` | Specifies the Python version. The Python version indicates the version supported for jobs of type Spark. |

### SessionEndpoint

- Kind: structure
- Contains the Spark Connect endpoint details for an interactive session, including the URL and authentication credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | yes | length 0..2048; pattern `^sc://.*$` | The Spark Connect endpoint URL for the session. |
| `AuthToken` | string | yes | length 0..16384; sensitive | The authentication token to include in requests to the Spark Connect endpoint. |
| `AuthTokenExpirationTime` | timestamp | yes |  | The time at which the authentication token expires. |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `READY` |  |
| `FAILED` |  |
| `TIMEOUT` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### SessionType

- Kind: enum

| Value | Description |
|---|---|
| `LIVY` |  |
| `SPARK_CONNECT` |  |

### SettingSource

- Kind: enum

| Value | Description |
|---|---|
| `CATALOG` |  |
| `TABLE` |  |

### SkewedInfo

- Kind: structure
- Specifies skewed values in a table. Skewed values are those that occur with very high frequency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkewedColumnNames` | list<string> | no |  | A list of names of columns that contain skewed values. |
| `SkewedColumnValues` | list<string> | no |  | A list of values that appear so frequently as to be considered skewed. |
| `SkewedColumnValueLocationMaps` | map<string, string> | no |  | A mapping of skewed values to the columns that contain them. |

### SnowflakeNodeData

- Kind: structure
- Specifies configuration for Snowflake nodes in Glue Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no | pattern `^[A-Za-z0-9_-]*$` | Specifies how retrieved data is specified. Valid values: `"table"`, `"query"`. |
| `Connection` | [Option](shapes-4.md#option) | no |  | Specifies a Glue Data Catalog Connection to a Snowflake endpoint. |
| `Schema` | string | no |  | Specifies a Snowflake database schema for your node to use. |
| `Table` | string | no |  | Specifies a Snowflake table for your node to use. |
| `Database` | string | no |  | Specifies a Snowflake database for your node to use. |
| `TempDir` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Not currently used. |
| `IamRole` | [Option](shapes-4.md#option) | no |  | Not currently used. |
| `AdditionalOptions` | map<string, string> | no |  | Specifies additional options passed to the Snowflake connector. If options are specified elsewhere in this node, this will take precedence. |
| `SampleQuery` | string | no |  | A SQL string used to retrieve data with the `query` sourcetype. |
| `PreAction` | string | no |  | A SQL string run before the Snowflake connector performs its standard actions. |
| `PostAction` | string | no |  | A SQL string run after the Snowflake connector performs its standard actions. |
| `Action` | string | no |  | Specifies what action to take when writing to a table with preexisting data. Valid values: `append`, `merge`, `truncate`, `drop`. |
| `Upsert` | boolean | no | model default `false` | Used when Action is `append`. Specifies the resolution behavior when a row already exists. If true, preexisting rows will be updated. If false, those rows will be inserted. |
| `MergeAction` | string | no | pattern `^[A-Za-z0-9_-]*$` | Specifies a merge action. Valid values: `simple`, `custom`. If simple, merge behavior is defined by `MergeWhenMatched` and `MergeWhenNotMatched`. If custom, defined by `MergeClause`. |
| `MergeWhenMatched` | string | no | pattern `^[A-Za-z0-9_-]*$` | Specifies how to resolve records that match preexisting data when merging. Valid values: `update`, `delete`. |
| `MergeWhenNotMatched` | string | no | pattern `^[A-Za-z0-9_-]*$` | Specifies how to process records that do not match preexisting data when merging. Valid values: `insert`, `none`. |
| `MergeClause` | string | no |  | A SQL statement that specifies a custom merge behavior. |
| `StagingTable` | string | no |  | The name of a staging table used when performing `merge` or upsert `append` actions. Data is written to this table, then moved to `table` by a generated postaction. |
| `SelectedColumns` | list<[Option](shapes-4.md#option)> | no |  | Specifies the columns combined to identify a record when detecting matches for merges and upserts. A list of structures with `value`, `label` and `description` keys. Each structure describes a column. |
| `AutoPushdown` | boolean | no | model default `false` | Specifies whether automatic query pushdown is enabled. If pushdown is enabled, then when a query is run on Spark, if part of the query can be "pushed down" to the Snowflake server, it is pushed down. This improves performance of some queries. |
| `TableSchema` | list<[Option](shapes-4.md#option)> | no |  | Manually defines the target schema for the node. A list of structures with `value` , `label` and `description` keys. Each structure defines a column. |

### SnowflakeSource

- Kind: structure
- Specifies a Snowflake data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Snowflake data source. |
| `Data` | [SnowflakeNodeData](shapes-5.md#snowflakenodedata) | yes |  | Configuration for the Snowflake data source. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies user-defined schemas for your output data. |

### SnowflakeTarget

- Kind: structure
- Specifies a Snowflake target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Snowflake target. |
| `Data` | [SnowflakeNodeData](shapes-5.md#snowflakenodedata) | yes |  | Specifies the data of the Snowflake target node. |
| `Inputs` | list<string> | no | length 1..1 | The nodes that are inputs to the data target. |

### Sort

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SortCriterion

- Kind: structure
- Specifies a field to sort by and a sort order.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no | length 1..1024 | The name of the field on which to sort. |
| `Sort` | [Sort](shapes-5.md#sort) | no |  | An ascending or descending sort. |

### SortDirectionType

- Kind: enum

| Value | Description |
|---|---|
| `DESCENDING` |  |
| `ASCENDING` |  |

### SourceConfiguration

- Kind: structure
- Configuration that defines how to make requests to endpoints, including request methods, paths, parameters, and response handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestMethod` | [HTTPMethod](shapes-2.md#httpmethod) | no |  | The HTTP method to use for requests to this endpoint, such as GET, POST. |
| `RequestPath` | string | no | length 1..512; pattern `^/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;={}-]*$` | The URL path for the REST endpoint, which may include parameter placeholders that will be replaced with actual values during requests. |
| `RequestParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | no |  | Configuration for request parameters that should be included in API calls, such as query parameters, headers, or body content. |
| `ResponseConfiguration` | [ResponseConfiguration](shapes-4.md#responseconfiguration) | no |  | Configuration that defines how to parse and extract data from API responses, including success and error handling. |
| `PaginationConfiguration` | [PaginationConfiguration](shapes-4.md#paginationconfiguration) | no |  | Configuration for handling paginated responses from the REST API, supporting both cursor-based and offset-based pagination strategies. |
| `FilterConfiguration` | [FilterConfiguration](shapes-2.md#filterconfiguration) | no |  | Configuration for applying filter pushdown to REST API requests, defining how filter predicates are translated into query parameters or filter strings. |

### SourceControlAuthStrategy

- Kind: enum

| Value | Description |
|---|---|
| `PERSONAL_ACCESS_TOKEN` |  |
| `AWS_SECRETS_MANAGER` |  |

### SourceControlDetails

- Kind: structure
- The details for a source control configuration for a job, allowing synchronization of job artifacts to or from a remote repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Provider` | [SourceControlProvider](shapes-5.md#sourcecontrolprovider) | no |  | The provider for the remote repository. |
| `Repository` | string | no | length 1..512 | The name of the remote repository that contains the job artifacts. |
| `Owner` | string | no | length 1..512 | The owner of the remote repository that contains the job artifacts. |
| `Branch` | string | no | length 1..512 | An optional branch in the remote repository. |
| `Folder` | string | no | length 1..512 | An optional folder in the remote repository. |
| `LastCommitId` | string | no | length 1..512 | The last commit ID for a commit in the remote repository. |
| `AuthStrategy` | [SourceControlAuthStrategy](shapes-5.md#sourcecontrolauthstrategy) | no |  | The type of authentication, which can be an authentication token stored in Amazon Web Services Secrets Manager, or a personal access token. |
| `AuthToken` | string | no | length 1..512 | The value of an authorization token. |

### SourceControlProvider

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB` |  |
| `GITLAB` |  |
| `BITBUCKET` |  |
| `AWS_CODE_COMMIT` |  |

### SourceProcessingProperties

- Kind: structure
- The resource properties associated with the integration source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | length 1..128 | The IAM role to access the Glue connection. |

### SourceTableConfig

- Kind: structure
- Properties used by the source leg to process data from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Fields` | list<string> | no |  | A list of fields used for column-level filtering. Currently unsupported. |
| `FilterPredicate` | string | no | length 1..128 | A condition clause used for row-level filtering. Currently unsupported. |
| `PrimaryKey` | list<string> | no |  | Provide the primary key set for this table. Currently supported specifically for SAP `EntityOf` entities upon request. Contact Amazon Web Services Support to make this feature available. |
| `RecordUpdateField` | string | no | length 1..128 | Incremental pull timestamp-based field. Currently unsupported. |

### SparkConnectorSource

- Kind: structure
- Specifies a connector to an Apache Spark data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection that is associated with the connector. |
| `ConnectorName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of a connector that assists with accessing the data store in Glue Studio. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of connection, such as marketplace.spark or custom.spark, designating a connection to an Apache Spark data store. |
| `AdditionalOptions` | map<string, string> | no |  | Additional connection options for the connector. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies data schema for the custom spark source. |

### SparkConnectorTarget

- Kind: structure
- Specifies a target that uses an Apache Spark connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `ConnectionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of a connection for an Apache Spark connector. |
| `ConnectorName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of an Apache Spark connector. |
| `ConnectionType` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The type of connection, such as marketplace.spark or custom.spark, designating a connection to an Apache Spark data store. |
| `AdditionalOptions` | map<string, string> | no |  | Additional connection options for the connector. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the custom spark target. |

### SparkSQL

- Kind: structure
- Specifies a transform where you enter a SQL query using Spark SQL syntax to transform the data. The output is a single `DynamicFrame`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1.. | The data inputs identified by their node names. You can associate a table name with each input node to use in the SQL query. The name you choose must meet the Spark SQL naming restrictions. |
| `SqlQuery` | string | yes | pattern `^([\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\s])*$` | A SQL query that must use Spark SQL syntax and return a single data set. |
| `SqlAliases` | list<[SqlAlias](shapes-5.md#sqlalias)> | yes |  | A list of aliases. An alias allows you to specify what name to use in the SQL for a given input. For example, you have a datasource named "MyDataSource". If you specify `From` as MyDataSource, and `Alias` as SqlName, then in your SQL you can do:<br>`select * from SqlName`<br>and that gets data from MyDataSource. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the SparkSQL transform. |

### Spigot

- Kind: structure
- Specifies a transform that writes samples of the data to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A path in Amazon S3 where the transform will write a subset of records from the dataset to a JSON file in an Amazon S3 bucket. |
| `Topk` | integer | no | range 0..100 | Specifies a number of records to write starting from the beginning of the dataset. |
| `Prob` | double | no | range 0..1 | The probability (a decimal value with a maximum value of 1) of picking any given record. A value of 1 indicates that each row read from the dataset should be included in the sample output. |

### SplitFields

- Kind: structure
- Specifies a transform that splits data property keys into two `DynamicFrames`. The output is a collection of `DynamicFrames`: one with selected data property keys, and one with the remaining data property keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `Paths` | list<list<string>> | yes |  | A JSON path to a variable in the data structure. |

### SqlAlias

- Kind: structure
- Represents a single entry in the list of values for `SqlAliases`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | string | yes | pattern `^[A-Za-z0-9_-]*$` | A table, or a column in a table. |
| `Alias` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A temporary name given to a table, or a column in a table. |

### StartingEventBatchCondition

- Kind: structure
- The batch condition that started the workflow run. Either the number of events in the batch size arrived, in which case the BatchSize member is non-zero, or the batch window expired, in which case the BatchWindow member is non-zero.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no |  | Number of events in the batch. |
| `BatchWindow` | integer | no |  | Duration of the batch window in seconds. |

### StartingPosition

- Kind: enum

| Value | Description |
|---|---|
| `latest` |  |
| `trim_horizon` |  |
| `earliest` |  |
| `timestamp` |  |

### Statement

- Kind: structure
- The statement or request for a particular action to occur in a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | integer | no | model default `0` | The ID of the statement. |
| `Code` | string | no |  | The execution code of the statement. |
| `State` | [StatementState](shapes-5.md#statementstate) | no |  | The state while request is actioned. |
| `Output` | [StatementOutput](shapes-5.md#statementoutput) | no |  | The output in JSON. |
| `Progress` | double | no | model default `0` | The code execution progress. |
| `StartedOn` | long | no | model default `0` | The unix time and date that the job definition was started. |
| `CompletedOn` | long | no | model default `0` | The unix time and date that the job definition was completed. |

### StatementOutput

- Kind: structure
- The code execution output in JSON format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | [StatementOutputData](shapes-5.md#statementoutputdata) | no |  | The code execution output. |
| `ExecutionCount` | integer | no | model default `0` | The execution count of the output. |
| `Status` | [StatementState](shapes-5.md#statementstate) | no |  | The status of the code execution output. |
| `ErrorName` | string | no |  | The name of the error in the output. |
| `ErrorValue` | string | no |  | The error value of the output. |
| `Traceback` | list<string> | no |  | The traceback of the output. |

### StatementOutputData

- Kind: structure
- The code execution output in JSON format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextPlain` | string | no |  | The code execution output in text format. |

### StatementState

- Kind: enum

| Value | Description |
|---|---|
| `WAITING` |  |
| `RUNNING` |  |
| `AVAILABLE` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `ERROR` |  |

### StatisticEvaluationLevel

- Kind: enum

| Value | Description |
|---|---|
| `Dataset` |  |
| `Column` |  |
| `Multicolumn` |  |

### StatisticModelResult

- Kind: structure
- The statistic model result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | double | no |  | The lower bound. |
| `UpperBound` | double | no |  | The upper bound. |
| `PredictedValue` | double | no |  | The predicted value. |
| `ActualValue` | double | no |  | The actual value. |
| `Date` | timestamp | no |  | The date. |
| `InclusionAnnotation` | [InclusionAnnotationValue](shapes-3.md#inclusionannotationvalue) | no |  | The inclusion annotation. |

### Status

- Kind: enum
- The current status of an upgrade analysis. Possible values are `OBSERVING`, `WAITING_FOR_CONSENT`, `UPGRADING`, `SUCCEEDED`, `FAILED`, `TIMEOUT`, and `STOPPED`.

| Value | Description |
|---|---|
| `OBSERVING` |  |
| `WAITING_FOR_CONSENT` |  |
| `UPGRADING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMEOUT` |  |
| `STOPPED` |  |

### StorageDescriptor

- Kind: structure
- Describes the physical storage of table data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Columns` | list<[Column](shapes-1.md#column)> | no |  | A list of the `Columns` in the table. |
| `Location` | string | no | length 0..2056; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The physical location of the table. By default, this takes the form of the warehouse location, followed by the database location in the warehouse, followed by the table name. |
| `AdditionalLocations` | list<string> | no |  | A list of locations that point to the path where a Delta table is located. |
| `InputFormat` | string | no | length 0..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The input format: `SequenceFileInputFormat` (binary), or `TextInputFormat`, or a custom format. |
| `OutputFormat` | string | no | length 0..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The output format: `SequenceFileOutputFormat` (binary), or `IgnoreKeyTextOutputFormat`, or a custom format. |
| `Compressed` | boolean | no | model default `false` | `True` if the data in the table is compressed, or `False` if not. |
| `NumberOfBuckets` | integer | no | model default `0` | Must be specified if the table contains any dimension columns. |
| `SerdeInfo` | [SerDeInfo](shapes-5.md#serdeinfo) | no |  | The serialization/deserialization (SerDe) information. |
| `BucketColumns` | list<string> | no |  | A list of reducer grouping columns, clustering columns, and bucketing columns in the table. |
| `SortColumns` | list<[Order](shapes-4.md#order)> | no |  | A list specifying the sort order of each bucket in the table. |
| `Parameters` | map<string, string> | no |  | The user-supplied properties in key-value form. |
| `SkewedInfo` | [SkewedInfo](shapes-5.md#skewedinfo) | no |  | The information about values that appear frequently in a column (skewed values). |
| `StoredAsSubDirectories` | boolean | no | model default `false` | `True` if the table data is stored in subdirectories, or `False` if not. |
| `SchemaReference` | [SchemaReference](shapes-5.md#schemareference) | no |  | An object that references a schema stored in the Glue Schema Registry.<br>When creating a table, you can pass an empty list of columns for the schema, and instead use a schema reference. |

### StreamingDataPreviewOptions

- Kind: structure
- Specifies options related to data preview for viewing a sample of your data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PollingTime` | long | no | range 10.. | The polling time in milliseconds. |
| `RecordPollingLimit` | long | no | range 1.. | The limit to the number of records polled. |

### StringColumnStatisticsData

- Kind: structure
- Defines column statistics supported for character sequence data values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumLength` | long | yes | range 0..; model default `0` | The size of the longest string in the column. |
| `AverageLength` | double | yes | range 0.0..; model default `0` | The average string length in the column. |
| `NumberOfNulls` | long | yes | range 0..; model default `0` | The number of null values in the column. |
| `NumberOfDistinctValues` | long | yes | range 0..; model default `0` | The number of distinct values in a column. |

### SubObjectSourceType

- Kind: enum

| Value | Description |
|---|---|
| `HIVE_PARQUET` |  |
| `HIVE_ORC` |  |
| `HIVE_CSV` |  |
| `HIVE_JSON` |  |
| `PLAIN_PARQUET` |  |
| `ICEBERG` |  |

### SubObjectStatistics

- Kind: structure
- Statistics for one sub-object referenced by a materialized view, recorded when the materialized view was created or last fully refreshed. These values describe what that refresh selected from the sub-object, which can be a subset of the table when the materialized view's definition limits the data it reads. The fields present depend on the sub-object's format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | [SubObjectSourceType](shapes-5.md#subobjectsourcetype) | no |  | The source type of the sub-object (for example, its table format), which identifies the sub-object. |
| `GlueVersionId` | string | no |  | The Glue version ID of the sub-object that the statistics were captured for. |
| `PartitionCount` | long | no |  | The number of sub-object partitions selected for that refresh. Not present for unpartitioned sub-objects. |
| `FileCount` | long | no |  | The number of sub-object data files selected for that refresh. |
| `TotalFileBytes` | long | no |  | The total size, in bytes, of the data files counted by `FileCount`. |

### SyncConfiguration

- Kind: structure
- Configures how a federated catalog is kept in sync with its external data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role that Glue assumes to synchronize the federated catalog. |
| `AssetsSyncConfiguration` | [AssetsSyncConfiguration](shapes-5.md#assetssyncconfiguration) | no |  | Configuration for synchronizing assets, such as databases and tables. |
| `LineageSyncConfiguration` | [LineageSyncConfiguration](shapes-5.md#lineagesyncconfiguration) | no |  | Configuration for synchronizing lineage. |

### SyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SystemTableEncryptionConfiguration

- Kind: structure
- Specifies the encryption configuration for an Glue system table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | string | yes |  | The type of encryption to use for the system table. Valid values are `SSE_S3` and `SSE_KMS`. |
| `KmsKeyArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the KMS key used to encrypt the system table. This field is required when `EncryptionType` is `SSE_KMS`, and must not be specified when `EncryptionType` is `SSE_S3`. |

### TableAttributes

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `TABLE_TYPE` |  |
| `DEFAULT` |  |
| `LATEST_ICEBERG_METADATA` |  |

### TableError

- Kind: structure
- An error record for table operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. For Hive compatibility, this must be entirely lowercase. |
| `ErrorDetail` | [ErrorDetail](shapes-2.md#errordetail) | no |  | The details about the error. |

### TableIdentifier

- Kind: structure
- A structure that describes a target table for resource linking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the table resides. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database that contains the target table. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the target table. |
| `Region` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Region of the target table. |

### TableOptimizer

- Kind: structure
- Contains details about an optimizer associated with a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | no |  | The type of table optimizer. The valid values are:<br>- `compaction`: for managing compaction with a table optimizer.<br>- `retention`: for managing the retention of snapshot with a table optimizer.<br>- `orphan_file_deletion`: for managing the deletion of orphan files with a table optimizer. |
| `configuration` | [TableOptimizerConfiguration](shapes-5.md#tableoptimizerconfiguration) | no |  | A `TableOptimizerConfiguration` object that was specified when creating or updating a table optimizer. |
| `lastRun` | [TableOptimizerRun](shapes-5.md#tableoptimizerrun) | no |  | A `TableOptimizerRun` object representing the last run of the table optimizer. |
| `configurationSource` | [ConfigurationSource](shapes-1.md#configurationsource) | no |  | Specifies the source of the optimizer configuration. This indicates how the table optimizer was configured and which entity or service initiated the configuration. |

### TableOptimizerConfiguration

- Kind: structure
- Contains details on the configuration of a table optimizer. You pass this configuration when creating or updating a table optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048 | A role passed by the caller which gives the service permission to update the resources associated with the optimizer on the caller's behalf. |
| `enabled` | boolean | no |  | Whether table optimization is enabled. |
| `vpcConfiguration` | [TableOptimizerVpcConfiguration](shapes-5.md#tableoptimizervpcconfiguration) | no |  | A `TableOptimizerVpcConfiguration` object representing the VPC configuration for a table optimizer.<br>This configuration is necessary to perform optimization on tables that are in a customer VPC. |
| `compactionConfiguration` | [CompactionConfiguration](shapes-3.md#compactionconfiguration) | no |  | The configuration for a compaction optimizer. This configuration defines how data files in your table will be compacted to improve query performance and reduce storage costs. |
| `retentionConfiguration` | [RetentionConfiguration](shapes-4.md#retentionconfiguration) | no |  | The configuration for a snapshot retention optimizer. |
| `orphanFileDeletionConfiguration` | [OrphanFileDeletionConfiguration](shapes-4.md#orphanfiledeletionconfiguration) | no |  | The configuration for an orphan file deletion optimizer. |

### TableOptimizerEventType

- Kind: enum

| Value | Description |
|---|---|
| `starting` |  |
| `completed` |  |
| `failed` |  |
| `in_progress` |  |

### TableOptimizerRun

- Kind: structure
- Contains details for a table optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventType` | [TableOptimizerEventType](shapes-5.md#tableoptimizereventtype) | no |  | An event type representing the status of the table optimizer run. |
| `startTimestamp` | timestamp | no |  | Represents the epoch timestamp at which the compaction job was started within Lake Formation. |
| `endTimestamp` | timestamp | no |  | Represents the epoch timestamp at which the compaction job ended. |
| `metrics` | [RunMetrics](shapes-4.md#runmetrics) | no | deprecated: Metrics has been replaced by optimizer type specific metrics such as IcebergCompactionMetrics | A `RunMetrics` object containing metrics for the optimizer run.<br>This member is deprecated. See the individual metric members for compaction, retention, and orphan file deletion. |
| `error` | string | no |  | An error that occured during the optimizer run. |
| `compactionMetrics` | [CompactionMetrics](shapes-3.md#compactionmetrics) | no |  | A `CompactionMetrics` object containing metrics for the optimizer run. |
| `compactionStrategy` | [CompactionStrategy](shapes-1.md#compactionstrategy) | no |  | The strategy used for the compaction run. Indicates which algorithm was applied to determine how files were selected and combined during the compaction process. Valid values are:<br>- `binpack`: Combines small files into larger files, typically targeting sizes over 100MB, while applying any pending deletes. This is the recommended compaction strategy for most use cases.<br>- `sort`: Organizes data based on specified columns which are sorted hierarchically during compaction, improving query performance for filtered operations. This strategy is recommended when your queries frequently filter on specific columns. To use this strategy, you must first define a sort order in your Iceberg table properties using the `sort_order` table property.<br>- `z-order`: Optimizes data organization by blending multiple attributes into a single scalar value that can be used for sorting, allowing efficient querying across multiple dimensions. This strategy is recommended when you need to query data across multiple dimensions simultaneously. To use this strategy, you must first define a sort order in your Iceberg table properties using the `sort_order` table property. |
| `retentionMetrics` | [RetentionMetrics](shapes-4.md#retentionmetrics) | no |  | A `RetentionMetrics` object containing metrics for the optimizer run. |
| `orphanFileDeletionMetrics` | [OrphanFileDeletionMetrics](shapes-4.md#orphanfiledeletionmetrics) | no |  | An `OrphanFileDeletionMetrics` object containing metrics for the optimizer run. |

### TableOptimizerType

- Kind: enum

| Value | Description |
|---|---|
| `compaction` |  |
| `retention` |  |
| `orphan_file_deletion` |  |

### TableOptimizerVpcConfiguration

- Kind: union
- An object that describes the VPC configuration for a table optimizer.<br>This configuration is necessary to perform optimization on tables that are in a customer VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueConnectionName` | string | no | length 1.. | The name of the Glue connection used for the VPC for the table optimizer. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `TableOptimizerRun`: `metrics` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Metrics has been replaced by optimizer type specific metrics such as IcebergCompactionMetrics").

## Related

- [README](README.md)
