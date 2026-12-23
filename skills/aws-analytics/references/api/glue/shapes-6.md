---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 6/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L54808-L54818 (shape `TransformType`, lines 54808-54818 of the model file, verbatim):

```json
    "com.amazonaws.glue#TransformType": {
      "type": "enum",
      "members": {
        "FIND_MATCHES": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "FIND_MATCHES"
          }
        }
      }
    },
```

## Options / Props

### BatchTableOptimizer

- Kind: structure
- Contains details for one of the table optimizers returned by the `BatchGetTableOptimizer` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `catalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `databaseName` | string | no | length 1.. | The name of the database in the catalog in which the table resides. |
| `tableName` | string | no | length 1.. | The name of the table. |
| `tableOptimizer` | [TableOptimizer](shapes-5.md#tableoptimizer) | no |  | A `TableOptimizer` object that contains details on the configuration and last run of a table optimizer. |

### Catalog

- Kind: structure
- The catalog object represents a logical grouping of databases in the Glue Data Catalog or a federated source. You can now create a Redshift-federated catalog or a catalog containing resource links to Redshift databases in another account or region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog. To grant access to the default catalog, this field should not be provided. |
| `Name` | string | yes | length 1..64; pattern `^(?!(.*[.\/\\]\|aws:)).*$` | The name of the catalog. Cannot be the same as the account ID. |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) assigned to the catalog resource. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description string, not more than 2048 bytes long, matching the URI address multi-line string pattern. A description of the catalog. |
| `Parameters` | map<string, string> | no |  | A map array of key-value pairs that define parameters and properties of the catalog. |
| `CreateTime` | timestamp | no |  | The time at which the catalog was created. |
| `UpdateTime` | timestamp | no |  | The time at which the catalog was last updated. |
| `TargetRedshiftCatalog` | [TargetRedshiftCatalog](shapes-6.md#targetredshiftcatalog) | no |  | A `TargetRedshiftCatalog` object that describes a target catalog for database resource linking. |
| `FederatedCatalog` | [FederatedCatalog](shapes-5.md#federatedcatalog) | no |  | A `FederatedCatalog` object that points to an entity outside the Glue Data Catalog. |
| `CatalogProperties` | [CatalogPropertiesOutput](shapes-3.md#catalogpropertiesoutput) | no |  | A `CatalogProperties` object that specifies data lake access properties and other custom properties. |
| `CreateTableDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | An array of `PrincipalPermissions` objects. Creates a set of default permissions on the table(s) for principals. Used by Amazon Web Services Lake Formation. Not used in the normal course of Glue operations. |
| `CreateDatabaseDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | An array of `PrincipalPermissions` objects. Creates a set of default permissions on the database(s) for principals. Used by Amazon Web Services Lake Formation. Not used in the normal course of Glue operations. |
| `AllowFullTableExternalDataAccess` | [AllowFullTableExternalDataAccessEnum](shapes-1.md#allowfulltableexternaldataaccessenum) | no |  | Allows third-party engines to access data in Amazon S3 locations that are registered with Lake Formation. |

### CatalogInput

- Kind: structure
- A structure that describes catalog properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description string, not more than 2048 bytes long, matching the URI address multi-line string pattern. A description of the catalog. |
| `FederatedCatalog` | [FederatedCatalog](shapes-5.md#federatedcatalog) | no |  | A `FederatedCatalog` object. A `FederatedCatalog` structure that references an entity outside the Glue Data Catalog, for example a Redshift database. |
| `Parameters` | map<string, string> | no |  | A map array of key-value pairs that define the parameters and properties of the catalog. |
| `TargetRedshiftCatalog` | [TargetRedshiftCatalog](shapes-6.md#targetredshiftcatalog) | no |  | A `TargetRedshiftCatalog` object that describes a target catalog for resource linking. |
| `CatalogProperties` | [CatalogProperties](shapes-3.md#catalogproperties) | no |  | A `CatalogProperties` object that specifies data lake access properties and other custom properties. |
| `CreateTableDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | An array of `PrincipalPermissions` objects. Creates a set of default permissions on the table(s) for principals. Used by Amazon Web Services Lake Formation. Typically should be explicitly set as an empty list. |
| `CreateDatabaseDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | An array of `PrincipalPermissions` objects. Creates a set of default permissions on the database(s) for principals. Used by Amazon Web Services Lake Formation. Typically should be explicitly set as an empty list. |
| `AllowFullTableExternalDataAccess` | [AllowFullTableExternalDataAccessEnum](shapes-1.md#allowfulltableexternaldataaccessenum) | no |  | Allows third-party engines to access data in Amazon S3 locations that are registered with Lake Formation. |
| `OverwriteChildResourcePermissionsWithDefault` | [OverwriteChildResourcePermissionsWithDefaultEnum](shapes-4.md#overwritechildresourcepermissionswithdefaultenum) | no |  | Overwrites existing Amazon Web Services Lake Formation permissions with `CatalogInput$CreateTableDefaultPermissions` and `CatalogInput$CreateDatabaseDefaultPermissions` for all child resources. |

### CatalogSchemaChangePolicy

- Kind: structure
- A policy that specifies update behavior for the crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableUpdateCatalog` | boolean | no |  | Whether to use the specified update behavior when the crawler finds a changed schema. |
| `UpdateBehavior` | [UpdateCatalogBehavior](shapes-6.md#updatecatalogbehavior) | no |  | The update behavior when the crawler finds a changed schema. |

### CodeGenConfigurationNode

- Kind: structure
- `CodeGenConfigurationNode` enumerates all valid Node types. One and only one of its member variables can be populated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AthenaConnectorSource` | [AthenaConnectorSource](shapes-2.md#athenaconnectorsource) | no |  | Specifies a connector to an Amazon Athena data source. |
| `JDBCConnectorSource` | [JDBCConnectorSource](shapes-3.md#jdbcconnectorsource) | no |  | Specifies a connector to a JDBC data source. |
| `SparkConnectorSource` | [SparkConnectorSource](shapes-5.md#sparkconnectorsource) | no |  | Specifies a connector to an Apache Spark data source. |
| `CatalogSource` | [CatalogSource](shapes-2.md#catalogsource) | no |  | Specifies a data store in the Glue Data Catalog. |
| `RedshiftSource` | [RedshiftSource](shapes-4.md#redshiftsource) | no |  | Specifies an Amazon Redshift data store. |
| `S3CatalogSource` | [S3CatalogSource](shapes-5.md#s3catalogsource) | no |  | Specifies an Amazon S3 data store in the Glue Data Catalog. |
| `S3CsvSource` | [S3CsvSource](shapes-5.md#s3csvsource) | no |  | Specifies a command-separated value (CSV) data store stored in Amazon S3. |
| `S3JsonSource` | [S3JsonSource](shapes-5.md#s3jsonsource) | no |  | Specifies a JSON data store stored in Amazon S3. |
| `S3ParquetSource` | [S3ParquetSource](shapes-5.md#s3parquetsource) | no |  | Specifies an Apache Parquet data store stored in Amazon S3. |
| `RelationalCatalogSource` | [RelationalCatalogSource](shapes-4.md#relationalcatalogsource) | no |  | Specifies a relational catalog data store in the Glue Data Catalog. |
| `DynamoDBCatalogSource` | [DynamoDBCatalogSource](shapes-2.md#dynamodbcatalogsource) | no |  | Specifies a DynamoDBC Catalog data store in the Glue Data Catalog. |
| `JDBCConnectorTarget` | [JDBCConnectorTarget](shapes-3.md#jdbcconnectortarget) | no |  | Specifies a data target that writes to Amazon S3 in Apache Parquet columnar storage. |
| `SparkConnectorTarget` | [SparkConnectorTarget](shapes-5.md#sparkconnectortarget) | no |  | Specifies a target that uses an Apache Spark connector. |
| `CatalogTarget` | [BasicCatalogTarget](shapes-1.md#basiccatalogtarget) | no |  | Specifies a target that uses a Glue Data Catalog table. |
| `RedshiftTarget` | [RedshiftTarget](shapes-6.md#redshifttarget) | no |  | Specifies a target that uses Amazon Redshift. |
| `S3CatalogTarget` | [S3CatalogTarget](shapes-6.md#s3catalogtarget) | no |  | Specifies a data target that writes to Amazon S3 using the Glue Data Catalog. |
| `S3GlueParquetTarget` | [S3GlueParquetTarget](shapes-6.md#s3glueparquettarget) | no |  | Specifies a data target that writes to Amazon S3 in Apache Parquet columnar storage. |
| `S3DirectTarget` | [S3DirectTarget](shapes-6.md#s3directtarget) | no |  | Specifies a data target that writes to Amazon S3. |
| `ApplyMapping` | [ApplyMapping](shapes-3.md#applymapping) | no |  | Specifies a transform that maps data property keys in the data source to data property keys in the data target. You can rename keys, modify the data types for keys, and choose which keys to drop from the dataset. |
| `SelectFields` | [SelectFields](shapes-5.md#selectfields) | no |  | Specifies a transform that chooses the data property keys that you want to keep. |
| `DropFields` | [DropFields](shapes-2.md#dropfields) | no |  | Specifies a transform that chooses the data property keys that you want to drop. |
| `RenameField` | [RenameField](shapes-4.md#renamefield) | no |  | Specifies a transform that renames a single data property key. |
| `Spigot` | [Spigot](shapes-5.md#spigot) | no |  | Specifies a transform that writes samples of the data to an Amazon S3 bucket. |
| `Join` | [Join](shapes-3.md#join) | no |  | Specifies a transform that joins two datasets into one dataset using a comparison phrase on the specified data property keys. You can use inner, outer, left, right, left semi, and left anti joins. |
| `SplitFields` | [SplitFields](shapes-5.md#splitfields) | no |  | Specifies a transform that splits data property keys into two `DynamicFrames`. The output is a collection of `DynamicFrames`: one with selected data property keys, and one with the remaining data property keys. |
| `SelectFromCollection` | [SelectFromCollection](shapes-5.md#selectfromcollection) | no |  | Specifies a transform that chooses one `DynamicFrame` from a collection of `DynamicFrames`. The output is the selected `DynamicFrame` |
| `FillMissingValues` | [FillMissingValues](shapes-2.md#fillmissingvalues) | no |  | Specifies a transform that locates records in the dataset that have missing values and adds a new field with a value determined by imputation. The input data set is used to train the machine learning model that determines what the missing value should be. |
| `Filter` | [Filter](shapes-2.md#filter) | no |  | Specifies a transform that splits a dataset into two, based on a filter condition. |
| `CustomCode` | [CustomCode](shapes-2.md#customcode) | no |  | Specifies a transform that uses custom code you provide to perform the data transformation. The output is a collection of DynamicFrames. |
| `SparkSQL` | [SparkSQL](shapes-5.md#sparksql) | no |  | Specifies a transform where you enter a SQL query using Spark SQL syntax to transform the data. The output is a single `DynamicFrame`. |
| `DirectKinesisSource` | [DirectKinesisSource](shapes-5.md#directkinesissource) | no |  | Specifies a direct Amazon Kinesis data source. |
| `DirectKafkaSource` | [DirectKafkaSource](shapes-5.md#directkafkasource) | no |  | Specifies an Apache Kafka data store. |
| `CatalogKinesisSource` | [CatalogKinesisSource](shapes-5.md#catalogkinesissource) | no |  | Specifies a Kinesis data source in the Glue Data Catalog. |
| `CatalogKafkaSource` | [CatalogKafkaSource](shapes-5.md#catalogkafkasource) | no |  | Specifies an Apache Kafka data store in the Data Catalog. |
| `DropNullFields` | [DropNullFields](shapes-4.md#dropnullfields) | no |  | Specifies a transform that removes columns from the dataset if all values in the column are 'null'. By default, Glue Studio will recognize null objects, but some values such as empty strings, strings that are "null", -1 integers or other placeholders such as zeros, are not automatically recognized as nulls. |
| `Merge` | [Merge](shapes-3.md#merge) | no |  | Specifies a transform that merges a `DynamicFrame` with a staging `DynamicFrame` based on the specified primary keys to identify records. Duplicate records (records with the same primary keys) are not de-duplicated. |
| `Union` | [Union](shapes-6.md#union) | no |  | Specifies a transform that combines the rows from two or more datasets into a single result. |
| `PIIDetection` | [PIIDetection](shapes-4.md#piidetection) | no |  | Specifies a transform that identifies, removes or masks PII data. |
| `Aggregate` | [Aggregate](shapes-1.md#aggregate) | no |  | Specifies a transform that groups rows by chosen fields and computes the aggregated value by specified function. |
| `DropDuplicates` | [DropDuplicates](shapes-2.md#dropduplicates) | no |  | Specifies a transform that removes rows of repeating data from a data set. |
| `GovernedCatalogTarget` | [GovernedCatalogTarget](shapes-6.md#governedcatalogtarget) | no |  | Specifies a data target that writes to a goverened catalog. |
| `GovernedCatalogSource` | [GovernedCatalogSource](shapes-5.md#governedcatalogsource) | no |  | Specifies a data source in a goverened Data Catalog. |
| `MicrosoftSQLServerCatalogSource` | [MicrosoftSQLServerCatalogSource](shapes-3.md#microsoftsqlservercatalogsource) | no |  | Specifies a Microsoft SQL server data source in the Glue Data Catalog. |
| `MySQLCatalogSource` | [MySQLCatalogSource](shapes-3.md#mysqlcatalogsource) | no |  | Specifies a MySQL data source in the Glue Data Catalog. |
| `OracleSQLCatalogSource` | [OracleSQLCatalogSource](shapes-4.md#oraclesqlcatalogsource) | no |  | Specifies an Oracle data source in the Glue Data Catalog. |
| `PostgreSQLCatalogSource` | [PostgreSQLCatalogSource](shapes-4.md#postgresqlcatalogsource) | no |  | Specifies a PostgresSQL data source in the Glue Data Catalog. |
| `MicrosoftSQLServerCatalogTarget` | [MicrosoftSQLServerCatalogTarget](shapes-3.md#microsoftsqlservercatalogtarget) | no |  | Specifies a target that uses Microsoft SQL. |
| `MySQLCatalogTarget` | [MySQLCatalogTarget](shapes-3.md#mysqlcatalogtarget) | no |  | Specifies a target that uses MySQL. |
| `OracleSQLCatalogTarget` | [OracleSQLCatalogTarget](shapes-4.md#oraclesqlcatalogtarget) | no |  | Specifies a target that uses Oracle SQL. |
| `PostgreSQLCatalogTarget` | [PostgreSQLCatalogTarget](shapes-4.md#postgresqlcatalogtarget) | no |  | Specifies a target that uses Postgres SQL. |
| `Route` | [Route](shapes-4.md#route) | no |  | Specifies a route node that directs data to different output paths based on defined filtering conditions. |
| `DynamicTransform` | [DynamicTransform](shapes-6.md#dynamictransform) | no |  | Specifies a custom visual transform created by a user. |
| `EvaluateDataQuality` | [EvaluateDataQuality](shapes-2.md#evaluatedataquality) | no |  | Specifies your data quality evaluation criteria. |
| `S3CatalogHudiSource` | [S3CatalogHudiSource](shapes-4.md#s3cataloghudisource) | no |  | Specifies a Hudi data source that is registered in the Glue Data Catalog. The data source must be stored in Amazon S3. |
| `CatalogHudiSource` | [CatalogHudiSource](shapes-2.md#cataloghudisource) | no |  | Specifies a Hudi data source that is registered in the Glue Data Catalog. |
| `S3HudiSource` | [S3HudiSource](shapes-5.md#s3hudisource) | no |  | Specifies a Hudi data source stored in Amazon S3. |
| `S3HudiCatalogTarget` | [S3HudiCatalogTarget](shapes-6.md#s3hudicatalogtarget) | no |  | Specifies a target that writes to a Hudi data source in the Glue Data Catalog. |
| `S3HudiDirectTarget` | [S3HudiDirectTarget](shapes-6.md#s3hudidirecttarget) | no |  | Specifies a target that writes to a Hudi data source in Amazon S3. |
| `DirectJDBCSource` | [DirectJDBCSource](shapes-3.md#directjdbcsource) | no |  |  |
| `S3CatalogDeltaSource` | [S3CatalogDeltaSource](shapes-4.md#s3catalogdeltasource) | no |  | Specifies a Delta Lake data source that is registered in the Glue Data Catalog. The data source must be stored in Amazon S3. |
| `CatalogDeltaSource` | [CatalogDeltaSource](shapes-2.md#catalogdeltasource) | no |  | Specifies a Delta Lake data source that is registered in the Glue Data Catalog. |
| `S3DeltaSource` | [S3DeltaSource](shapes-4.md#s3deltasource) | no |  | Specifies a Delta Lake data source stored in Amazon S3. |
| `S3DeltaCatalogTarget` | [S3DeltaCatalogTarget](shapes-6.md#s3deltacatalogtarget) | no |  | Specifies a target that writes to a Delta Lake data source in the Glue Data Catalog. |
| `S3DeltaDirectTarget` | [S3DeltaDirectTarget](shapes-6.md#s3deltadirecttarget) | no |  | Specifies a target that writes to a Delta Lake data source in Amazon S3. |
| `AmazonRedshiftSource` | [AmazonRedshiftSource](shapes-4.md#amazonredshiftsource) | no |  | Specifies a target that writes to a data source in Amazon Redshift. |
| `AmazonRedshiftTarget` | [AmazonRedshiftTarget](shapes-4.md#amazonredshifttarget) | no |  | Specifies a target that writes to a data target in Amazon Redshift. |
| `EvaluateDataQualityMultiFrame` | [EvaluateDataQualityMultiFrame](shapes-2.md#evaluatedataqualitymultiframe) | no |  | Specifies your data quality evaluation criteria. Allows multiple input data and returns a collection of Dynamic Frames. |
| `Recipe` | [Recipe](shapes-4.md#recipe) | no |  | Specifies a Glue DataBrew recipe node. |
| `SnowflakeSource` | [SnowflakeSource](shapes-5.md#snowflakesource) | no |  | Specifies a Snowflake data source. |
| `SnowflakeTarget` | [SnowflakeTarget](shapes-5.md#snowflaketarget) | no |  | Specifies a target that writes to a Snowflake data source. |
| `ConnectorDataSource` | [ConnectorDataSource](shapes-2.md#connectordatasource) | no |  | Specifies a source generated with standard connection options. |
| `ConnectorDataTarget` | [ConnectorDataTarget](shapes-1.md#connectordatatarget) | no |  | Specifies a target generated with standard connection options. |
| `S3CatalogIcebergSource` | [S3CatalogIcebergSource](shapes-4.md#s3catalogicebergsource) | no |  | Specifies an Apache Iceberg data source that is registered in the Glue Data Catalog. The Iceberg data source must be stored in Amazon S3. |
| `CatalogIcebergSource` | [CatalogIcebergSource](shapes-2.md#catalogicebergsource) | no |  | Specifies an Apache Iceberg data source that is registered in the Glue Data Catalog. |
| `S3IcebergCatalogTarget` | [S3IcebergCatalogTarget](shapes-6.md#s3icebergcatalogtarget) | no |  | Specifies an Apache Iceberg catalog target that writes data to Amazon S3 and registers the table in the Glue Data Catalog. |
| `S3IcebergDirectTarget` | [S3IcebergDirectTarget](shapes-6.md#s3icebergdirecttarget) | no |  | Defines configuration parameters for writing data to Amazon S3 as an Apache Iceberg table. |
| `S3ExcelSource` | [S3ExcelSource](shapes-5.md#s3excelsource) | no |  | Defines configuration parameters for reading Excel files from Amazon S3. |
| `S3HyperDirectTarget` | [S3HyperDirectTarget](shapes-6.md#s3hyperdirecttarget) | no |  | Defines configuration parameters for writing data to Amazon S3 using HyperDirect optimization. |
| `DynamoDBELTConnectorSource` | [DynamoDBELTConnectorSource](shapes-2.md#dynamodbeltconnectorsource) | no |  | Specifies a DynamoDB ELT connector source for extracting data from DynamoDB tables. |

### Crawler

- Kind: structure
- Specifies a crawler program that examines a data source and uses classifiers to try to determine its schema. If successful, the crawler records metadata concerning the data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler. |
| `Role` | string | no |  | The Amazon Resource Name (ARN) of an IAM role that's used to access customer resources, such as Amazon Simple Storage Service (Amazon S3) data. |
| `Targets` | [CrawlerTargets](shapes-5.md#crawlertargets) | no |  | A collection of targets to crawl. |
| `DatabaseName` | string | no |  | The name of the database in which the crawler's output is stored. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the crawler. |
| `Classifiers` | list<string> | no |  | A list of UTF-8 strings that specify the custom classifiers that are associated with the crawler. |
| `RecrawlPolicy` | [RecrawlPolicy](shapes-4.md#recrawlpolicy) | no |  | A policy that specifies whether to crawl the entire dataset again, or to crawl only folders that were added since the last crawler run. |
| `SchemaChangePolicy` | [SchemaChangePolicy](shapes-6.md#schemachangepolicy) | no |  | The policy that specifies update and delete behaviors for the crawler. |
| `LineageConfiguration` | [LineageConfiguration](shapes-3.md#lineageconfiguration) | no |  | A configuration that specifies whether data lineage is enabled for the crawler. |
| `State` | [CrawlerState](shapes-1.md#crawlerstate) | no |  | Indicates whether the crawler is running, or whether a run is pending. |
| `TablePrefix` | string | no | length 0..128 | The prefix added to the names of tables that are created. |
| `Schedule` | [Schedule](shapes-5.md#schedule) | no |  | For scheduled crawlers, the schedule when the crawler runs. |
| `CrawlElapsedTime` | long | no | model default `0` | If the crawler is running, contains the total time elapsed since the last crawl began. |
| `CreationTime` | timestamp | no |  | The time that the crawler was created. |
| `LastUpdated` | timestamp | no |  | The time that the crawler was last updated. |
| `LastCrawl` | [LastCrawlInfo](shapes-3.md#lastcrawlinfo) | no |  | The status of the last crawl, and potentially error information if an error occurred. |
| `Version` | long | no | model default `0` | The version of the crawler. |
| `Configuration` | string | no |  | Crawler configuration information. This versioned JSON string allows users to specify aspects of a crawler's behavior. For more information, see [Setting crawler configuration options](https://docs.aws.amazon.com/glue/latest/dg/crawler-configuration.html). |
| `CrawlerSecurityConfiguration` | string | no | length 0..128 | The name of the `SecurityConfiguration` structure to be used by this crawler. |
| `LakeFormationConfiguration` | [LakeFormationConfiguration](shapes-3.md#lakeformationconfiguration) | no |  | Specifies whether the crawler should use Lake Formation credentials for the crawler instead of the IAM role credentials. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the crawler's output is stored. |

### DataQualityRuleRecommendationRunDescription

- Kind: structure
- Describes the result of a data quality rule recommendation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) | no |  | The status for this run. |
| `StartedOn` | timestamp | no |  | The date and time when this run started. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The data source (Glue table) associated with the recommendation run. |
| `CreatedRulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset that was created by the recommendation run. |
| `RecommendationMode` | [RecommendationMode](shapes-4.md#recommendationmode) | no |  | The mode that Glue Data Quality uses to recommend rules.<br>The default is `BASIC`. |

### DataQualityRulesetEvaluationRun

- Kind: structure
- The details of a data quality ruleset evaluation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  |  |
| `Role` | string | no |  | An IAM role supplied to encrypt the results of the run. |
| `NumberOfWorkers` | integer | no |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | no | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `AdditionalRunOptions` | [DataQualityEvaluationRunAdditionalRunOptions](shapes-4.md#dataqualityevaluationrunadditionalrunoptions) | no |  |  |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) | no |  | The status for this run. |
| `ErrorString` | string | no |  | The error strings that are associated with the run. |
| `StartedOn` | timestamp | no |  | The date and time when this run started. |
| `LastModifiedOn` | timestamp | no |  | A timestamp. The last point in time when this run was modified. |
| `CompletedOn` | timestamp | no |  | The date and time when this run was completed. |
| `ExecutionTime` | integer | no | model default `0` | The amount of time (in seconds) that the run consumed resources. |
| `RulesetNames` | list<string> | no | length 1..10 | A list of ruleset names for the run. |
| `ResultIds` | list<string> | no | length 1..10 | A list of result IDs for the data quality results for the run. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> | no |  | A map of reference strings to additional data sources you can specify for an evaluation run. |

### DataQualityRulesetEvaluationRunDescription

- Kind: structure
- Describes the result of a data quality ruleset evaluation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) | no |  | The status for this run. |
| `StartedOn` | timestamp | no |  | The date and time when the run started. |
| `DataSource` | [DataSource](shapes-2.md#datasource) | no |  | The data source (an Glue table) associated with the run. |

### DevEndpoint

- Kind: structure
- A development endpoint where a developer can remotely debug extract, transform, and load (ETL) scripts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no |  | The name of the `DevEndpoint`. |
| `RoleArn` | string | no | pattern `^arn:aws:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role used in this `DevEndpoint`. |
| `SecurityGroupIds` | list<string> | no |  | A list of security group identifiers used in this `DevEndpoint`. |
| `SubnetId` | string | no |  | The subnet ID for this `DevEndpoint`. |
| `YarnEndpointAddress` | string | no |  | The YARN endpoint address used by this `DevEndpoint`. |
| `PrivateAddress` | string | no |  | A private IP address to access the `DevEndpoint` within a VPC if the `DevEndpoint` is created within one. The `PrivateAddress` field is present only when you create the `DevEndpoint` within your VPC. |
| `ZeppelinRemoteSparkInterpreterPort` | integer | no | model default `0` | The Apache Zeppelin port for the remote Apache Spark interpreter. |
| `PublicAddress` | string | no |  | The public IP address used by this `DevEndpoint`. The `PublicAddress` field is present only when you create a non-virtual private cloud (VPC) `DevEndpoint`. |
| `Status` | string | no |  | The current status of this `DevEndpoint`. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated to the development endpoint. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPU, 16 GB of memory, 64 GB disk), and provides 1 executor per worker. We recommend this worker type for memory-intensive jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPU, 32 GB of memory, 128 GB disk), and provides 1 executor per worker. We recommend this worker type for memory-intensive jobs.<br>Known issue: when a development endpoint is created with the `G.2X` `WorkerType` configuration, the Spark drivers for the development endpoint will run on 4 vCPU, 16 GB of memory, and a 64 GB disk. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | Glue version determines the versions of Apache Spark and Python that Glue supports. The Python version indicates the version supported for running your ETL scripts on development endpoints.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>Development endpoints that are created without specifying a Glue version default to Glue 0.9.<br>You can specify a version of Python support for development endpoints by using the `Arguments` parameter in the `CreateDevEndpoint` or `UpdateDevEndpoint` APIs. If no arguments are provided, the version defaults to Python 2. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated to the development endpoint.<br>The maximum number of workers you can define are 299 for `G.1X`, and 149 for `G.2X`. |
| `NumberOfNodes` | integer | no | model default `0` | The number of Glue Data Processing Units (DPUs) allocated to this `DevEndpoint`. |
| `AvailabilityZone` | string | no |  | The Amazon Web Services Availability Zone where this `DevEndpoint` is located. |
| `VpcId` | string | no |  | The ID of the virtual private cloud (VPC) used by this `DevEndpoint`. |
| `ExtraPythonLibsS3Path` | string | no |  | The paths to one or more Python libraries in an Amazon S3 bucket that should be loaded in your `DevEndpoint`. Multiple values must be complete paths separated by a comma.<br>Note:<br>You can only use pure Python libraries with a `DevEndpoint`. Libraries that rely on C extensions, such as the [pandas](http://pandas.pydata.org/) Python data analysis library, are not currently supported. |
| `ExtraJarsS3Path` | string | no |  | The path to one or more Java `.jar` files in an S3 bucket that should be loaded in your `DevEndpoint`.<br>Note:<br>You can only use pure Java/Scala libraries with a `DevEndpoint`. |
| `FailureReason` | string | no |  | The reason for a current failure in this `DevEndpoint`. |
| `LastUpdateStatus` | string | no |  | The status of the last update. |
| `CreatedTimestamp` | timestamp | no |  | The point in time at which this DevEndpoint was created. |
| `LastModifiedTimestamp` | timestamp | no |  | The point in time at which this `DevEndpoint` was last modified. |
| `PublicKey` | string | no |  | The public key to be used by this `DevEndpoint` for authentication. This attribute is provided for backward compatibility because the recommended attribute to use is public keys. |
| `PublicKeys` | list<string> | no | length 0..5 | A list of public keys to be used by the `DevEndpoints` for authentication. Using this attribute is preferred over a single public key because the public keys allow you to have a different private key per client.<br>Note:<br>If you previously created an endpoint with a public key, you must remove that key to be able to set a list of public keys. Call the `UpdateDevEndpoint` API operation with the public key content in the `deletePublicKeys` attribute, and the list of new keys in the `addPublicKeys` attribute. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this `DevEndpoint`. |
| `Arguments` | map<string, string> | no | length 0..100 | A map of arguments used to configure the `DevEndpoint`.<br>Valid arguments are:<br>- `"--enable-glue-datacatalog": ""`<br>You can specify a version of Python support for development endpoints by using the `Arguments` parameter in the `CreateDevEndpoint` or `UpdateDevEndpoint` APIs. If no arguments are provided, the version defaults to Python 2. |

### DirectSchemaChangePolicy

- Kind: structure
- A policy that specifies update behavior for the crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableUpdateCatalog` | boolean | no |  | Whether to use the specified update behavior when the crawler finds a changed schema. |
| `UpdateBehavior` | [UpdateCatalogBehavior](shapes-6.md#updatecatalogbehavior) | no |  | The update behavior when the crawler finds a changed schema. |
| `Table` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the table in the database that the schema change policy applies to. |
| `Database` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the database that the schema change policy applies to. |

### DynamicTransform

- Kind: structure
- Specifies the set of parameters needed to perform the dynamic transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the name of the dynamic transform. |
| `TransformName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the name of the dynamic transform as it appears in the Glue Studio visual editor. |
| `Inputs` | list<string> | yes | length 1..1 | Specifies the inputs for the dynamic transform that are required. |
| `Parameters` | list<[TransformConfigParameter](shapes-6.md#transformconfigparameter)> | no |  | Specifies the parameters of the dynamic transform. |
| `FunctionName` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the name of the function of the dynamic transform. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the path of the dynamic transform source and config files. |
| `Version` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | This field is not used and will be deprecated in future release. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the dynamic transform. |

### EvaluationMetrics

- Kind: structure
- Evaluation metrics provide an estimate of the quality of your machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformType` | [TransformType](shapes-6.md#transformtype) | yes |  | The type of machine learning transform. |
| `FindMatchesMetrics` | [FindMatchesMetrics](shapes-2.md#findmatchesmetrics) | no |  | The evaluation metrics for the find matches algorithm. |

### GovernedCatalogTarget

- Kind: structure
- Specifies a data target that writes to Amazon S3 using the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `SchemaChangePolicy` | [CatalogSchemaChangePolicy](shapes-6.md#catalogschemachangepolicy) | no |  | A policy that specifies update behavior for the governed catalog. |

### Integration

- Kind: structure
- Describes a zero-ETL integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 1..512 | The ARN for the source of the integration. |
| `TargetArn` | string | yes | length 1..512 | The ARN for the target of the integration. |
| `Description` | string | no | length 0..1000; pattern `^[\S\s]*$` | A description for the integration. |
| `IntegrationName` | string | yes | length 1..128 | A unique name for the integration. |
| `IntegrationArn` | string | yes | length 1..128 | The Amazon Resource Name (ARN) for the integration. |
| `KmsKeyId` | string | no | length 1..2048 | The ARN of a KMS key used for encrypting the channel. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key–value pairs that contains additional contextual information for encryption. This can only be provided if `KMSKeyId` is provided. |
| `Tags` | list<[Tag](shapes-6.md#tag)> | no |  | Metadata assigned to the resource consisting of a list of key-value pairs. |
| `Status` | [IntegrationStatus](shapes-3.md#integrationstatus) | yes |  | The possible statuses are:<br>- CREATING: The integration is being created.<br>- ACTIVE: The integration creation succeeds.<br>- MODIFYING: The integration is being modified.<br>- FAILED: The integration creation fails.<br>- DELETING: The integration is deleted.<br>- SYNCING: The integration is synchronizing.<br>- NEEDS_ATTENTION: The integration needs attention, such as synchronization. |
| `CreateTime` | timestamp | yes |  | The time that the integration was created, in UTC. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) | no |  | Properties associated with the integration. |
| `Errors` | list<[IntegrationError](shapes-3.md#integrationerror)> | no |  | A list of errors associated with the integration. |
| `DataFilter` | string | no | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |

### IntegrationResourceProperty

- Kind: structure
- A structure representing an integration resource property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `ResourcePropertyArn` | string | no | length 1..512 | The resource ARN created through this create API. The format is something like arn:aws:glue:\<region>:\<account_id>:integrationresourceproperty/\* |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) | no |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) | no |  | The resource properties associated with the integration target. |

### IntegrationTableProperties

- Kind: structure
- The properties of a single integration table, including the resource ARN, the table name, and the source or target table configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `TableName` | string | yes | length 1..128 | The name of the source table to be replicated. |
| `SourceTableConfig` | [SourceTableConfig](shapes-5.md#sourcetableconfig) | no |  | A structure for the source table configuration. |
| `TargetTableConfig` | [TargetTableConfig](shapes-6.md#targettableconfig) | no |  | A structure for the target table configuration. |

### RedshiftTarget

- Kind: structure
- Specifies a target that uses Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |
| `RedshiftTmpDir` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 path where temporary data can be staged when copying out of the database. |
| `TmpDirIAMRole` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The IAM role with permissions. |
| `UpsertRedshiftOptions` | [UpsertRedshiftTargetOptions](shapes-6.md#upsertredshifttargetoptions) | no |  | The set of options to configure an upsert operation when writing to a Redshift target. |

### S3CatalogTarget

- Kind: structure
- Specifies a data target that writes to Amazon S3 using the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `SchemaChangePolicy` | [CatalogSchemaChangePolicy](shapes-6.md#catalogschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 catalog target. When set to `true`, data quality checks are performed automatically during the write operation. |

### S3DeltaCatalogTarget

- Kind: structure
- Specifies a target that writes to a Delta Lake data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `AdditionalOptions` | map<string, string> | no |  | Specifies additional connection options for the connector. |
| `SchemaChangePolicy` | [CatalogSchemaChangePolicy](shapes-6.md#catalogschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Delta catalog target. When set to `true`, data quality checks are performed automatically during the write operation. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 Delta catalog target. |

### S3DeltaDirectTarget

- Kind: structure
- Specifies a target that writes to a Delta Lake data source in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 path of your Delta Lake data source to write to. |
| `Compression` | [DeltaTargetCompressionType](shapes-2.md#deltatargetcompressiontype) | yes |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `NumberTargetPartitions` | string | no |  | Specifies the number of target partitions for distributing Delta Lake dataset files across Amazon S3. |
| `Format` | [TargetFormat](shapes-6.md#targetformat) | yes |  | Specifies the data output format for the target. |
| `AdditionalOptions` | map<string, string> | no |  | Specifies additional connection options for the connector. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Delta direct target. When set to `true`, data quality checks are performed automatically during the write operation. |

### S3DirectTarget

- Kind: structure
- Specifies a data target that writes to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A single Amazon S3 path to write to. |
| `Compression` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `NumberTargetPartitions` | string | no |  | Specifies the number of target partitions when writing data directly to Amazon S3. |
| `Format` | [TargetFormat](shapes-6.md#targetformat) | yes |  | Specifies the data output format for the target. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 direct target. When set to `true`, data quality checks are performed automatically during the write operation. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 direct target. |

### S3GlueParquetTarget

- Kind: structure
- Specifies a data target that writes to Amazon S3 in Apache Parquet columnar storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A single Amazon S3 path to write to. |
| `Compression` | [ParquetCompressionType](shapes-4.md#parquetcompressiontype) | no |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `NumberTargetPartitions` | string | no |  | Specifies the number of target partitions for Parquet files when writing to Amazon S3 using Glue. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Glue Parquet target. When set to `true`, data quality checks are performed automatically during the write operation. |

### S3HudiCatalogTarget

- Kind: structure
- Specifies a target that writes to a Hudi data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `AdditionalOptions` | map<string, string> | yes |  | Specifies additional connection options for the connector. |
| `SchemaChangePolicy` | [CatalogSchemaChangePolicy](shapes-6.md#catalogschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Hudi catalog target. When set to `true`, data quality checks are performed automatically during the write operation. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 Hudi catalog target. |

### S3HudiDirectTarget

- Kind: structure
- Specifies a target that writes to a Hudi data source in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 path of your Hudi data source to write to. |
| `Compression` | [HudiTargetCompressionType](shapes-2.md#huditargetcompressiontype) | yes |  | Specifies how the data is compressed. This is generally not necessary if the data has a standard file extension. Possible values are `"gzip"` and `"bzip"`). |
| `NumberTargetPartitions` | string | no |  | Specifies the number of target partitions for distributing Hudi dataset files across Amazon S3. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies native partitioning using a sequence of keys. |
| `Format` | [TargetFormat](shapes-6.md#targetformat) | yes |  | Specifies the data output format for the target. |
| `AdditionalOptions` | map<string, string> | yes |  | Specifies additional connection options for the connector. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | A policy that specifies update behavior for the crawler. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Hudi direct target. When set to `true`, data quality checks are performed automatically during the write operation. |

### S3HyperDirectTarget

- Kind: structure
- Specifies a HyperDirect data target that writes to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The unique identifier for the HyperDirect target node. |
| `Inputs` | list<string> | yes | length 1..1 | Specifies the input source for the HyperDirect target. |
| `Format` | [TargetFormat](shapes-6.md#targetformat) | no |  | Specifies the data output format for the HyperDirect target. |
| `PartitionKeys` | list<list<string>> | no |  | Defines the partitioning strategy for the output data. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The S3 location where the output data will be written. |
| `Compression` | [HyperTargetCompressionType](shapes-2.md#hypertargetcompressiontype) | no |  | The compression type to apply to the output data. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | Defines how schema changes are handled during write operations. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Hyper direct target. When set to `true`, data quality checks are performed automatically during the write operation. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 Hyper direct target. |

### S3IcebergCatalogTarget

- Kind: structure
- Specifies an Apache Iceberg catalog target that writes data to Amazon S3 and registers the table in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Iceberg catalog target. |
| `Inputs` | list<string> | yes | length 1..1 | The input connection for the Iceberg catalog target. |
| `PartitionKeys` | list<list<string>> | no |  | A list of partition keys for the Iceberg table. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table to write to in the catalog. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `AdditionalOptions` | map<string, string> | no |  | Specifies additional connection options for the Iceberg catalog target. |
| `SchemaChangePolicy` | [CatalogSchemaChangePolicy](shapes-6.md#catalogschemachangepolicy) | no |  | The policy for handling schema changes in the catalog target. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  | Specifies whether to automatically enable data quality evaluation for the S3 Iceberg catalog target. When set to `true`, data quality checks are performed automatically during the write operation. |

### S3IcebergDirectTarget

- Kind: structure
- Specifies a target that writes to an Iceberg data source in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | Specifies the unique identifier for the Iceberg target node in your data pipeline. |
| `Inputs` | list<string> | yes | length 1..1 | Defines the single input source that provides data to this Iceberg target. |
| `PartitionKeys` | list<list<string>> | no |  | Specifies the columns used to partition the Iceberg table data in S3. |
| `Path` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Defines the S3 location where the Iceberg table data will be stored. |
| `Format` | [TargetFormat](shapes-6.md#targetformat) | yes |  | Specifies the file format used for storing Iceberg table data (e.g., Parquet, ORC). |
| `AdditionalOptions` | map<string, string> | no |  | Provides additional configuration options for customizing the Iceberg table behavior. |
| `SchemaChangePolicy` | [DirectSchemaChangePolicy](shapes-6.md#directschemachangepolicy) | no |  | Defines how schema changes are handled when writing data to the Iceberg table. |
| `AutoDataQuality` | [AutoDataQuality](shapes-1.md#autodataquality) | no |  |  |
| `Compression` | [IcebergTargetCompressionType](shapes-3.md#icebergtargetcompressiontype) | yes |  | Specifies the compression codec used for Iceberg table files in S3. |
| `NumberTargetPartitions` | string | no |  | Sets the number of target partitions for distributing Iceberg table files across S3. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the S3 Iceberg direct target. |

### SchemaChangePolicy

- Kind: structure
- A policy that specifies update and deletion behaviors for the crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateBehavior` | [UpdateBehavior](shapes-6.md#updatebehavior) | no |  | The update behavior when the crawler finds a changed schema. |
| `DeleteBehavior` | [DeleteBehavior](shapes-2.md#deletebehavior) | no |  | The deletion behavior when the crawler finds a deleted object. |

### StatisticAnnotation

- Kind: structure
- A Statistic Annotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `StatisticRecordedOn` | timestamp | no |  | The timestamp when the annotated statistic was recorded. |
| `InclusionAnnotation` | [TimestampedInclusionAnnotation](shapes-6.md#timestampedinclusionannotation) | no |  | The inclusion annotation applied to the statistic. |

### StatisticSummary

- Kind: structure
- Summary information about a statistic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |
| `RunIdentifier` | [RunIdentifier](shapes-4.md#runidentifier) | no |  | The Run Identifier |
| `StatisticName` | string | no | length 1..255; pattern `^[A-Z][A-Za-z\.]+$` | The name of the statistic. |
| `DoubleValue` | double | no | model default `0` | The value of the statistic. |
| `DistributionValue` | [DistributionData](shapes-2.md#distributiondata) | no |  | The distribution value for the statistic. |
| `EvaluationLevel` | [StatisticEvaluationLevel](shapes-5.md#statisticevaluationlevel) | no |  | The evaluation level of the statistic. Possible values: `Dataset`, `Column`, `Multicolumn`. |
| `ColumnsReferenced` | list<string> | no |  | The list of columns referenced by the statistic. |
| `ReferencedDatasets` | list<string> | no |  | The list of datasets referenced by the statistic. |
| `StatisticProperties` | map<string, string> | no | sensitive | A `StatisticPropertiesMap`, which contains a `NameString` and `DescriptionString` |
| `RecordedOn` | timestamp | no |  | The timestamp when the statistic was recorded. |
| `InclusionAnnotation` | [TimestampedInclusionAnnotation](shapes-6.md#timestampedinclusionannotation) | no |  | The inclusion annotation for the statistic. |

### StatusDetails

- Kind: structure
- A structure containing information about an asynchronous change to a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestedChange` | [Table](shapes-6.md#table) | no |  | A `Table` object representing the requested changes. |
| `ViewValidations` | list<[ViewValidation](shapes-6.md#viewvalidation)> | no |  | A list of `ViewValidation` objects that contain information for an analytical engine to validate a view. |

### SupportedDialect

- Kind: structure
- A structure specifying the dialect and dialect version used by the query engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dialect` | [ViewDialect](shapes-6.md#viewdialect) | no |  | The dialect of the query engine. |
| `DialectVersion` | string | no | length 1..255 | The version of the dialect of the query engine. For example, 3.0.0. |

### Table

- Kind: structure
- Represents a collection of related data organized in columns and rows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The table name. For Hive compatibility, this must be entirely lowercase. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table metadata resides. For Hive compatibility, this must be all lowercase. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the table. |
| `Owner` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The owner of the table. |
| `CreateTime` | timestamp | no |  | The time when the table definition was created in the Data Catalog. |
| `UpdateTime` | timestamp | no |  | The last time that the table was updated. |
| `LastAccessTime` | timestamp | no |  | The last time that the table was accessed. This is usually taken from HDFS, and might not be reliable. |
| `LastAnalyzedTime` | timestamp | no |  | The last time that column statistics were computed for this table. |
| `Retention` | integer | no | range 0..; model default `0` | The retention time for this table. |
| `StorageDescriptor` | [StorageDescriptor](shapes-5.md#storagedescriptor) | no |  | A storage descriptor containing information about the physical storage of this table. |
| `PartitionKeys` | list<[Column](shapes-1.md#column)> | no |  | A list of columns by which the table is partitioned. Only primitive types are supported as partition keys.<br>When you create a table used by Amazon Athena, and you do not specify any `partitionKeys`, you must at least set the value of `partitionKeys` to an empty list. For example:<br>`"PartitionKeys": []` |
| `ViewOriginalText` | string | no | length 0..409600 | Included for Apache Hive compatibility. Not used in the normal course of Glue operations. If the table is a `VIRTUAL_VIEW`, certain Athena configuration encoded in base64. |
| `ViewExpandedText` | string | no | length 0..409600 | Included for Apache Hive compatibility. Not used in the normal course of Glue operations. |
| `TableType` | string | no | length 0..255 | The type of this table. Glue will create tables with the `EXTERNAL_TABLE` type. Other services, such as Athena, may create tables with additional table types.<br>Glue related table types:<br>EXTERNAL_TABLE<br>Hive compatible attribute - indicates a non-Hive managed table.<br>GOVERNED<br>Used by Lake Formation. The Glue Data Catalog understands `GOVERNED`. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define properties associated with the table. |
| `CreatedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The person or entity who created the table. |
| `IsRegisteredWithLakeFormation` | boolean | no | model default `false` | Indicates whether the table has been registered with Lake Formation. |
| `TargetTable` | [TableIdentifier](shapes-5.md#tableidentifier) | no |  | A `TableIdentifier` structure that describes a target table for resource linking. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the table resides. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the table version. |
| `FederatedTable` | [FederatedTable](shapes-2.md#federatedtable) | no |  | A `FederatedTable` structure that references an entity outside the Glue Data Catalog. |
| `ViewDefinition` | [ViewDefinition](shapes-6.md#viewdefinition) | no |  | A structure that contains all the information that defines the view, including the dialect or dialects for the view, and the query. |
| `IsMultiDialectView` | boolean | no |  | Specifies whether the view supports the SQL dialects of one or more different query engines and can therefore be read by those engines. |
| `IsMaterializedView` | boolean | no |  | Indicates a table is a `MaterializedView`. |
| `IcebergTableMetadata` | [IcebergTableMetadata](shapes-3.md#icebergtablemetadata) | no |  | The latest Apache Iceberg table metadata for the table, including format version, schemas, partition specifications, and sort orders. This field is populated for Iceberg tables and reflects the current state of the table's Iceberg metadata. |
| `Status` | [TableStatus](shapes-6.md#tablestatus) | no |  | Indicates the the state of an asynchronous change to a table. |
| `RLSProperties` | [RLSProperties](shapes-4.md#rlsproperties) | no |  | A `RLSProperties` structure that describes the default row-level security policy of the table. |

### TableInput

- Kind: structure
- A structure used to define a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The table name. For Hive compatibility, this is folded to lowercase when it is stored. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the table. |
| `Owner` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The table owner. Included for Apache Hive compatibility. Not used in the normal course of Glue operations. |
| `LastAccessTime` | timestamp | no |  | The last time that the table was accessed. |
| `LastAnalyzedTime` | timestamp | no |  | The last time that column statistics were computed for this table. |
| `Retention` | integer | no | range 0..; model default `0` | The retention time for this table. |
| `StorageDescriptor` | [StorageDescriptor](shapes-5.md#storagedescriptor) | no |  | A storage descriptor containing information about the physical storage of this table. |
| `PartitionKeys` | list<[Column](shapes-1.md#column)> | no |  | A list of columns by which the table is partitioned. Only primitive types are supported as partition keys.<br>When you create a table used by Amazon Athena, and you do not specify any `partitionKeys`, you must at least set the value of `partitionKeys` to an empty list. For example:<br>`"PartitionKeys": []` |
| `ViewOriginalText` | string | no | length 0..409600 | Included for Apache Hive compatibility. Not used in the normal course of Glue operations. If the table is a `VIRTUAL_VIEW`, certain Athena configuration encoded in base64. |
| `ViewExpandedText` | string | no | length 0..409600 | Included for Apache Hive compatibility. Not used in the normal course of Glue operations. |
| `TableType` | string | no | length 0..255 | The type of this table. Glue will create tables with the `EXTERNAL_TABLE` type. Other services, such as Athena, may create tables with additional table types.<br>Glue related table types:<br>EXTERNAL_TABLE<br>Hive compatible attribute - indicates a non-Hive managed table.<br>GOVERNED<br>Used by Lake Formation. The Glue Data Catalog understands `GOVERNED`. |
| `Parameters` | map<string, string> | no |  | These key-value pairs define properties associated with the table. |
| `TargetTable` | [TableIdentifier](shapes-5.md#tableidentifier) | no |  | A `TableIdentifier` structure that describes a target table for resource linking. |
| `FederatedTable` | [FederatedTable](shapes-2.md#federatedtable) | no |  | A `FederatedTable` structure that references an entity outside the Glue Data Catalog. Specify this field to create a federated table, which points to a table in an external metastore instead of describing data managed in the Glue Data Catalog. |
| `ViewDefinition` | [ViewDefinitionInput](shapes-6.md#viewdefinitioninput) | no |  | A structure that contains all the information that defines the view, including the dialect or dialects for the view, and the query. |

### TableResourceShareType

- Kind: enum

| Value | Description |
|---|---|
| `FEDERATED` |  |
| `ALL` |  |

### TableStatus

- Kind: structure
- A structure containing information about the state of an asynchronous change to a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ARN of the user who requested the asynchronous change. |
| `UpdatedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ARN of the user to last manually alter the asynchronous change (requesting cancellation, etc). |
| `RequestTime` | timestamp | no |  | An ISO 8601 formatted date string indicating the time that the change was initiated. |
| `UpdateTime` | timestamp | no |  | An ISO 8601 formatted date string indicating the time that the state was last updated. |
| `Action` | [ResourceAction](shapes-4.md#resourceaction) | no |  | Indicates which action was called on the table, currently only `CREATE` or `UPDATE`. |
| `State` | [ResourceState](shapes-4.md#resourcestate) | no |  | A generic status for the change in progress, such as QUEUED, IN_PROGRESS, SUCCESS, or FAILED. |
| `Error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | An error that will only appear when the state is "FAILED". This is a parent level exception message, there may be different `Error`s for each dialect. |
| `Details` | [StatusDetails](shapes-6.md#statusdetails) | no |  | A `StatusDetails` object with information about the requested change. |

### TableVersion

- Kind: structure
- Specifies a version of a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Table` | [Table](shapes-6.md#table) | no |  | The table in question. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID value that identifies this table version. A `VersionId` is a string representation of an integer. Each version is incremented by 1. |

### TableVersionError

- Kind: structure
- An error record for table-version operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table in question. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID value of the version in question. A `VersionID` is a string representation of an integer. Each version is incremented by 1. |
| `ErrorDetail` | [ErrorDetail](shapes-2.md#errordetail) | no |  | The details about the error. |

### Tag

- Kind: structure
- The `Tag` object represents a label that you can assign to an Amazon Web Services resource. Each tag consists of a key and an optional value, both of which you define.<br>For more information about tags, and controlling access to resources in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) and [Specifying Glue Resource ARNs](https://docs.aws.amazon.com/glue/latest/dg/glue-specifying-resource-arns.html) in the developer guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..128 | The tag key. The key is required when you create a tag on an object. The key is case-sensitive, and must not contain the prefix aws. |
| `value` | string | no | length 0..256 | The tag value. The value is optional when you create a tag on an object. The value is case-sensitive, and must not contain the prefix aws. |

### TargetFormat

- Kind: enum

| Value | Description |
|---|---|
| `json` |  |
| `csv` |  |
| `avro` |  |
| `orc` |  |
| `parquet` |  |
| `hudi` |  |
| `delta` |  |
| `iceberg` |  |
| `hyper` |  |
| `xml` |  |

### TargetProcessingProperties

- Kind: structure
- The resource properties associated with the integration target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | length 1..128 | The IAM role to access the Glue database. |
| `KmsArn` | string | no | length 1..2048 | The ARN of the KMS key used for encryption. |
| `ConnectionName` | string | no | length 1..128 | The Glue network connection to configure the Glue job running in the customer VPC. |
| `EventBusArn` | string | no | length 1..2048 | The ARN of an Eventbridge event bus to receive the integration status notification. |

### TargetRedshiftCatalog

- Kind: structure
- A structure that describes a target catalog for resource linking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogArn` | string | yes |  | The Amazon Resource Name (ARN) of the catalog resource. |

### TargetResourceNotFound

- Kind: structure (error, client, HTTP 404)
- The target resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### TargetTableConfig

- Kind: structure
- Properties used by the target leg to partition the data on the target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnnestSpec` | [UnnestSpec](shapes-6.md#unnestspec) | no |  | Specifies how nested objects are flattened to top-level elements. Valid values are: "TOPLEVEL", "FULL", or "NOUNNEST". |
| `PartitionSpec` | list<[IntegrationPartition](shapes-3.md#integrationpartition)> | no |  | Determines the file layout on the target. |
| `TargetTableName` | string | no | length 1..128 | The optional name of a target table. |
| `IntegrationArn` | string | no | length 1..128 | The ARN of the integration that owns this target table configuration. |

### TaskRun

- Kind: structure
- The sampling parameters that are associated with the machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the transform. |
| `TaskRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for this task run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) | no |  | The current status of the requested task run. |
| `LogGroupName` | string | no |  | The names of the log group for secure logging, associated with this task run. |
| `Properties` | [TaskRunProperties](shapes-6.md#taskrunproperties) | no |  | Specifies configuration properties associated with this task run. |
| `ErrorString` | string | no |  | The list of error strings associated with this task run. |
| `StartedOn` | timestamp | no |  | The date and time that this task run started. |
| `LastModifiedOn` | timestamp | no |  | The last point in time that the requested task run was updated. |
| `CompletedOn` | timestamp | no |  | The last point in time that the requested task run was completed. |
| `ExecutionTime` | integer | no | model default `0` | The amount of time (in seconds) that the task run consumed resources. |

### TaskRunFilterCriteria

- Kind: structure
- The criteria that are used to filter the task runs for the machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskRunType` | [TaskType](shapes-6.md#tasktype) | no |  | The type of task run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) | no |  | The current status of the task run. |
| `StartedBefore` | timestamp | no |  | Filter on task runs started before this date. |
| `StartedAfter` | timestamp | no |  | Filter on task runs started after this date. |

### TaskRunProperties

- Kind: structure
- The configuration properties for the task run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskType` | [TaskType](shapes-6.md#tasktype) | no |  | The type of task run. |
| `ImportLabelsTaskRunProperties` | [ImportLabelsTaskRunProperties](shapes-3.md#importlabelstaskrunproperties) | no |  | The configuration properties for an importing labels task run. |
| `ExportLabelsTaskRunProperties` | [ExportLabelsTaskRunProperties](shapes-2.md#exportlabelstaskrunproperties) | no |  | The configuration properties for an exporting labels task run. |
| `LabelingSetGenerationTaskRunProperties` | [LabelingSetGenerationTaskRunProperties](shapes-3.md#labelingsetgenerationtaskrunproperties) | no |  | The configuration properties for a labeling set generation task run. |
| `FindMatchesTaskRunProperties` | [FindMatchesTaskRunProperties](shapes-2.md#findmatchestaskrunproperties) | no |  | The configuration properties for a find matches task run. |

### TaskRunSortColumnType

- Kind: enum

| Value | Description |
|---|---|
| `TASK_RUN_TYPE` |  |
| `STATUS` |  |
| `STARTED` |  |

### TaskRunSortCriteria

- Kind: structure
- The sorting criteria that are used to sort the list of task runs for the machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [TaskRunSortColumnType](shapes-6.md#taskrunsortcolumntype) | yes |  | The column to be used to sort the list of task runs for the machine learning transform. |
| `SortDirection` | [SortDirectionType](shapes-5.md#sortdirectiontype) | yes |  | The sort direction to be used to sort the list of task runs for the machine learning transform. |

### TaskStatusType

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

### TaskType

- Kind: enum

| Value | Description |
|---|---|
| `EVALUATION` |  |
| `LABELING_SET_GENERATION` |  |
| `IMPORT_LABELS` |  |
| `EXPORT_LABELS` |  |
| `FIND_MATCHES` |  |

### TestConnectionInput

- Kind: structure
- A structure that is used to specify testing a connection to a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | yes |  | The type of connection to test. This operation is only available for the `JDBC` or `SALESFORCE` connection types. |
| `ConnectionProperties` | map<[ConnectionPropertyKey](shapes-1.md#connectionpropertykey), string> | yes | length 0..100 | The key-value pairs that define parameters for the connection.<br>JDBC connections use the following connection properties:<br>- Required: All of (`HOST`, `PORT`, `JDBC_ENGINE`) or `JDBC_CONNECTION_URL`.<br>- Required: All of (`USERNAME`, `PASSWORD`) or `SECRET_ID`.<br>- Optional: `JDBC_ENFORCE_SSL`, `CUSTOM_JDBC_CERT`, `CUSTOM_JDBC_CERT_STRING`, `SKIP_CUSTOM_JDBC_CERT_VALIDATION`. These parameters are used to configure SSL with JDBC.<br>SALESFORCE connections require the `AuthenticationConfiguration` member to be configured. |
| `AuthenticationConfiguration` | [AuthenticationConfigurationInput](shapes-4.md#authenticationconfigurationinput) | no |  | A structure containing the authentication configuration in the TestConnection request. Required for a connection to Salesforce using OAuth authentication. |

### ThrottlingException

- Kind: structure (error, client)
- The throttling threshhold was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### TimestampFilter

- Kind: structure
- A timestamp filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordedBefore` | timestamp | no |  | The timestamp before which statistics should be included in the results. |
| `RecordedAfter` | timestamp | no |  | The timestamp after which statistics should be included in the results. |

### TimestampedInclusionAnnotation

- Kind: structure
- A timestamped inclusion annotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | [InclusionAnnotationValue](shapes-3.md#inclusionannotationvalue) | no |  | The inclusion annotation value. |
| `LastModifiedOn` | timestamp | no |  | The timestamp when the inclusion annotation was last modified. |

### TransformConfigParameter

- Kind: structure
- Specifies the parameters in the config file of the dynamic transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the name of the parameter in the config file of the dynamic transform. |
| `Type` | [ParamType](shapes-4.md#paramtype) | yes |  | Specifies the parameter type in the config file of the dynamic transform. |
| `ValidationRule` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the validation rule in the config file of the dynamic transform. |
| `ValidationMessage` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the validation message in the config file of the dynamic transform. |
| `Value` | list<string> | no |  | Specifies the value of the parameter in the config file of the dynamic transform. |
| `ListType` | [ParamType](shapes-4.md#paramtype) | no |  | Specifies the list type of the parameter in the config file of the dynamic transform. |
| `IsOptional` | boolean | no |  | Specifies whether the parameter is optional or not in the config file of the dynamic transform. |

### TransformEncryption

- Kind: structure
- The encryption-at-rest settings of the transform that apply to accessing user data. Machine learning transforms can access user data encrypted in Amazon S3 using KMS.<br>Additionally, imported labels and trained transforms can now be encrypted using a customer provided KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlUserDataEncryption` | [MLUserDataEncryption](shapes-3.md#mluserdataencryption) | no |  | An `MLUserDataEncryption` object containing the encryption mode and customer-provided KMS key ID. |
| `TaskRunSecurityConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration. |

### TransformFilterCriteria

- Kind: structure
- The criteria used to filter the machine learning transforms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique transform name that is used to filter the machine learning transforms. |
| `TransformType` | [TransformType](shapes-6.md#transformtype) | no |  | The type of machine learning transform that is used to filter the machine learning transforms. |
| `Status` | [TransformStatusType](shapes-6.md#transformstatustype) | no |  | Filters the list of machine learning transforms by the last known status of the transforms (to indicate whether a transform can be used or not). One of "NOT_READY", "READY", or "DELETING". |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | This value determines which version of Glue this machine learning transform is compatible with. Glue 1.0 is recommended for most customers. If the value is not set, the Glue compatibility defaults to Glue 0.9. For more information, see [Glue Versions](https://docs.aws.amazon.com/glue/latest/dg/release-notes.html#release-notes-versions) in the developer guide. |
| `CreatedBefore` | timestamp | no |  | The time and date before which the transforms were created. |
| `CreatedAfter` | timestamp | no |  | The time and date after which the transforms were created. |
| `LastModifiedBefore` | timestamp | no |  | Filter on transforms last modified before this date. |
| `LastModifiedAfter` | timestamp | no |  | Filter on transforms last modified after this date. |
| `Schema` | list<[SchemaColumn](shapes-5.md#schemacolumn)> | no | length 0..100 | Filters on datasets with a specific schema. The `Map<Column, Type>` object is an array of key-value pairs representing the schema this transform accepts, where `Column` is the name of a column, and `Type` is the type of the data such as an integer or string. Has an upper bound of 100 columns. |

### TransformParameters

- Kind: structure
- The algorithm-specific parameters that are associated with the machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformType` | [TransformType](shapes-6.md#transformtype) | yes |  | The type of machine learning transform.<br>For information about the types of machine learning transforms, see [Creating Machine Learning Transforms](https://docs.aws.amazon.com/glue/latest/dg/add-job-machine-learning-transform.html). |
| `FindMatchesParameters` | [FindMatchesParameters](shapes-2.md#findmatchesparameters) | no |  | The parameters for the find matches algorithm. |

### TransformSortColumnType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `TRANSFORM_TYPE` |  |
| `STATUS` |  |
| `CREATED` |  |
| `LAST_MODIFIED` |  |

### TransformSortCriteria

- Kind: structure
- The sorting criteria that are associated with the machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [TransformSortColumnType](shapes-6.md#transformsortcolumntype) | yes |  | The column to be used in the sorting criteria that are associated with the machine learning transform. |
| `SortDirection` | [SortDirectionType](shapes-5.md#sortdirectiontype) | yes |  | The sort direction to be used in the sorting criteria that are associated with the machine learning transform. |

### TransformStatusType

- Kind: enum

| Value | Description |
|---|---|
| `NOT_READY` |  |
| `READY` |  |
| `DELETING` |  |

### TransformType

- Kind: enum

| Value | Description |
|---|---|
| `FIND_MATCHES` |  |

### Trigger

- Kind: structure
- Information about a specific trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger. |
| `WorkflowName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow associated with the trigger. |
| `Id` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Reserved for future use. |
| `Type` | [TriggerType](shapes-6.md#triggertype) | no |  | The type of trigger that this is. |
| `State` | [TriggerState](shapes-6.md#triggerstate) | no |  | The current state of the trigger. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of this trigger. |
| `Schedule` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |
| `Actions` | list<[Action](shapes-4.md#action)> | no |  | The actions initiated by this trigger. |
| `Predicate` | [Predicate](shapes-4.md#predicate) | no |  | The predicate of this trigger, which defines when it will fire. |
| `EventBatchingCondition` | [EventBatchingCondition](shapes-2.md#eventbatchingcondition) | no |  | Batch condition that must be met (specified number of events received or batch time window expired) before EventBridge event trigger fires. |

### TriggerNodeDetails

- Kind: structure
- The details of a Trigger node present in the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Trigger` | [Trigger](shapes-6.md#trigger) | no |  | The information of the trigger represented by the trigger node. |

### TriggerState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `ACTIVATING` |  |
| `ACTIVATED` |  |
| `DEACTIVATING` |  |
| `DEACTIVATED` |  |
| `DELETING` |  |
| `UPDATING` |  |

### TriggerType

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `CONDITIONAL` |  |
| `ON_DEMAND` |  |
| `EVENT` |  |

### TriggerUpdate

- Kind: structure
- A structure used to provide information used to update a trigger. This object updates the previous trigger definition by overwriting it completely.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Reserved for future use. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of this trigger. |
| `Schedule` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |
| `Actions` | list<[Action](shapes-4.md#action)> | no |  | The actions initiated by this trigger. |
| `Predicate` | [Predicate](shapes-4.md#predicate) | no |  | The predicate of this trigger, which defines when it will fire. |
| `EventBatchingCondition` | [EventBatchingCondition](shapes-2.md#eventbatchingcondition) | no |  | Batch condition that must be met (specified number of events received or batch time window expired) before EventBridge event trigger fires. |

### UnfilteredPartition

- Kind: structure
- A partition that contains unfiltered metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Partition` | [Partition](shapes-5.md#partition) | no |  | The partition object. |
| `AuthorizedColumns` | list<string> | no |  | The list of columns the user has permissions to access. |
| `IsRegisteredWithLakeFormation` | boolean | no | model default `false` | A Boolean value indicating that the partition location is registered with Lake Formation. |

### Union

- Kind: structure
- Specifies a transform that combines the rows from two or more datasets into a single result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 2..2 | The node ID inputs to the transform. |
| `UnionType` | [UnionType](shapes-6.md#uniontype) | yes |  | Indicates the type of Union transform.<br>Specify `ALL` to join all rows from data sources to the resulting DynamicFrame. The resulting union does not remove duplicate rows.<br>Specify `DISTINCT` to remove duplicate rows in the resulting DynamicFrame. |

### UnionType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `DISTINCT` |  |

### UnnestSpec

- Kind: enum

| Value | Description |
|---|---|
| `TOPLEVEL` |  |
| `FULL` |  |
| `NOUNNEST` |  |

### UpdateBehavior

- Kind: enum

| Value | Description |
|---|---|
| `LOG` |  |
| `UPDATE_IN_DATABASE` |  |

### UpdateCatalogBehavior

- Kind: enum

| Value | Description |
|---|---|
| `UPDATE_IN_DATABASE` |  |
| `LOG` |  |

### UpdateCsvClassifierRequest

- Kind: structure
- Specifies a custom CSV classifier to be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `Delimiter` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what separates each column entry in the row. |
| `QuoteSymbol` | string | no | length 1..1; pattern `^[^\r\n]$` | A custom symbol to denote what combines content into a single column value. It must be different from the column delimiter. |
| `ContainsHeader` | [CsvHeaderOption](shapes-1.md#csvheaderoption) | no |  | Indicates whether the CSV file contains a header. |
| `Header` | list<string> | no |  | A list of strings representing column names. |
| `DisableValueTrimming` | boolean | no |  | Specifies not to trim values before identifying the type of column values. The default value is true. |
| `AllowSingleColumn` | boolean | no |  | Enables the processing of files that contain only one column. |
| `CustomDatatypeConfigured` | boolean | no |  | Specifies the configuration of custom datatypes. |
| `CustomDatatypes` | list<string> | no |  | Specifies a list of supported custom datatypes. |
| `Serde` | [CsvSerdeOption](shapes-1.md#csvserdeoption) | no |  | Sets the SerDe for processing CSV in the classifier, which will be applied in the Data Catalog. Valid values are `OpenCSVSerDe`, `LazySimpleSerDe`, and `None`. You can specify the `None` value when you want the crawler to do the detection. |

### UpdateGrokClassifierRequest

- Kind: structure
- Specifies a grok classifier to update when passed to `UpdateClassifier`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `GrokClassifier`. |
| `Classification` | string | no |  | An identifier of the data format that the classifier matches, such as Twitter, JSON, Omniture logs, Amazon CloudWatch Logs, and so on. |
| `GrokPattern` | string | no | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\t]*$` | The grok pattern used by this classifier. |
| `CustomPatterns` | string | no | length 0..16000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Optional custom grok patterns used by this classifier. |

### UpdateIcebergInput

- Kind: structure
- Input parameters specific to updating Apache Iceberg tables in Glue Data Catalog, containing the update operations to be applied to an existing Iceberg table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateIcebergTableInput` | [UpdateIcebergTableInput](shapes-6.md#updateicebergtableinput) | yes |  | The specific update operations to be applied to the Iceberg table, containing a list of updates that define the new state of the table including schema, partitions, and properties. |

### UpdateIcebergTableInput

- Kind: structure
- Contains the update operations to be applied to an existing Iceberg table inGlue Data Catalog, defining the new state of the table metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Updates` | list<[IcebergTableUpdate](shapes-3.md#icebergtableupdate)> | yes |  | The list of table update operations that specify the changes to be made to the Iceberg table, including schema modifications, partition specifications, and table properties. |

### UpdateJsonClassifierRequest

- Kind: structure
- Specifies a JSON classifier to be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `JsonPath` | string | no |  | A `JsonPath` string defining the JSON data for the classifier to classify. Glue supports a subset of JsonPath, as described in [Writing JsonPath Custom Classifiers](https://docs.aws.amazon.com/glue/latest/dg/custom-classifier.html#custom-classifier-json). |

### UpdateOpenTableFormatInput

- Kind: structure
- Input parameters for updating open table format tables in GlueData Catalog, serving as a wrapper for format-specific update operations such as Apache Iceberg.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateIcebergInput` | [UpdateIcebergInput](shapes-6.md#updateiceberginput) | no |  | Apache Iceberg-specific update parameters that define the table modifications to be applied, including schema changes, partition specifications, and table properties. |

### UpdateXMLClassifierRequest

- Kind: structure
- Specifies an XML classifier to be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `Classification` | string | no |  | An identifier of the data format that the classifier matches. |
| `RowTag` | string | no |  | The XML tag designating the element that contains each record in an XML document being parsed. This cannot identify a self-closing element (closed by `/>`). An empty row element that contains only attributes can be parsed as long as it ends with a closing tag (for example, `<row item_a="A" item_b="B"></row>` is okay, but `<row item_a="A" item_b="B" />` is not). |

### UpgradeConsent

- Kind: enum

| Value | Description |
|---|---|
| `APPROVE` |  |
| `DECLINE` |  |

### UpsertRedshiftTargetOptions

- Kind: structure
- The options to configure an upsert operation when writing to a Redshift target .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableLocation` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The physical location of the Redshift table. |
| `ConnectionName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the connection to use to write to Redshift. |
| `UpsertKeys` | list<string> | no |  | The keys used to determine whether to perform an update or insert. |

### UsageProfileDefinition

- Kind: structure
- Describes an Glue usage profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the usage profile. |
| `CreatedOn` | timestamp | no |  | The date and time when the usage profile was created. |
| `LastModifiedOn` | timestamp | no |  | The date and time when the usage profile was last modified. |

### UserDefinedFunction

- Kind: structure
- Represents the equivalent of a Hive user-defined function (`UDF`) definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database that contains the function. |
| `ClassName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Java class that contains the function code. |
| `OwnerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The owner of the function. |
| `FunctionType` | [FunctionType](shapes-2.md#functiontype) | no |  | The type of the function. |
| `OwnerType` | [PrincipalType](shapes-4.md#principaltype) | no |  | The owner type. |
| `CreateTime` | timestamp | no |  | The time at which the function was created. |
| `ResourceUris` | list<[ResourceUri](shapes-4.md#resourceuri)> | no | length 0..1000 | The resource URIs for the function. |
| `ArtifactLocation` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location that contains the function's artifacts. This location must be registered with Lake Formation. Glue returns this field only for functions whose `GovernanceMode` is `LAKE_FORMATION`. |
| `GovernanceMode` | [GovernanceMode](shapes-2.md#governancemode) | no |  | How access to the function is governed. `IAM_ONLY` means access is controlled by IAM permissions only. `LAKE_FORMATION` means Lake Formation permissions (`EXECUTE`, `DESCRIBE`, `ALTER`, and `DROP`) also control who can run, describe, update, and delete the function. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the function resides. |

### UserDefinedFunctionInput

- Kind: structure
- A structure used to create or update a user-defined function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function. |
| `ClassName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Java class that contains the function code. |
| `OwnerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The owner of the function. |
| `FunctionType` | [FunctionType](shapes-2.md#functiontype) | no |  | The type of the function. |
| `OwnerType` | [PrincipalType](shapes-4.md#principaltype) | no |  | The owner type. |
| `ResourceUris` | list<[ResourceUri](shapes-4.md#resourceuri)> | no | length 0..1000 | The resource URIs for the function. |
| `ArtifactLocation` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location that contains the function's artifacts. Required when `GovernanceMode` is `LAKE_FORMATION`. You must register the location with Lake Formation, and every resource URI must be under this location. |
| `GovernanceMode` | [GovernanceMode](shapes-2.md#governancemode) | no |  | How access to the function is governed. Specify `LAKE_FORMATION` to manage access to the function with Lake Formation permissions. If you don't specify a value, the default is `IAM_ONLY`. You can't change the governance mode after the function is created.<br>When `GovernanceMode` is `LAKE_FORMATION`:<br>- You must be a data lake administrator or have all permissions on the Data Catalog with the grant option.<br>- You must have the `DATA_LOCATION_ACCESS` permission on the `ArtifactLocation`, unless you're a data lake administrator.<br>- You must specify from 1 to 10 resource URIs, each under the `ArtifactLocation`.<br>- You can't rename the function. |

### ValidationException

- Kind: structure (error, client)
- A value could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### VersionMismatchException

- Kind: structure (error, client)
- There was a version conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ViewDefinition

- Kind: structure
- A structure containing details for representations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsProtected` | boolean | no |  | You can set this flag as true to instruct the engine not to push user-provided operations into the logical plan of the view during query planning. However, setting this flag does not guarantee that the engine will comply. Refer to the engine's documentation to understand the guarantees provided, if any. |
| `IsManaged` | boolean | no |  | Specifies whether the materialized view is managed by Glue. |
| `Definer` | string | no | length 20..2048 | The definer of a view in SQL. |
| `ViewVersionId` | long | no | range -1..; model default `0` | The ID value that identifies this view's version. For materialized views, the version ID is the Apache Iceberg table's snapshot ID. |
| `ViewVersionToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The version ID of the Apache Iceberg table. |
| `RefreshSeconds` | long | no |  | Auto refresh interval in seconds for the materialized view. If not specified, the view will not automatically refresh. |
| `LastRefreshType` | [LastRefreshType](shapes-3.md#lastrefreshtype) | no |  | Sets the method used for the most recent refresh. |
| `SubObjects` | list<string> | no | length 0..10 | A list of table Amazon Resource Names (ARNs). |
| `SubObjectVersionIds` | list<long> | no | length 0..250 | List of the Apache Iceberg table versions referenced by the materialized view. |
| `SubObjectsStatistics` | list<[SubObjectStatistics](shapes-5.md#subobjectstatistics)> | no | length 0..250 | Statistics captured for each sub-object referenced by the materialized view as of its most recent refresh, such as the source type, Glue version ID, and the partition, file, and byte counts. Each entry describes one sub-object, identified by its source type. |
| `Representations` | list<[ViewRepresentation](shapes-6.md#viewrepresentation)> | no | length 1..1000 | A list of representations. |
| `SparkPipelineInfo` | map<string, string> | no | length 0..50 | A map of key-value pairs containing Spark Declarative Pipelines (SDP) information for the materialized view. |

### ViewDefinitionInput

- Kind: structure
- A structure containing details for creating or updating an Glue view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsProtected` | boolean | no |  | You can set this flag as true to instruct the engine not to push user-provided operations into the logical plan of the view during query planning. However, setting this flag does not guarantee that the engine will comply. Refer to the engine's documentation to understand the guarantees provided, if any. |
| `IsManaged` | boolean | no |  | Specifies whether the materialized view is managed by Glue. |
| `Definer` | string | no | length 20..2048 | The definer of a view in SQL. |
| `Representations` | list<[ViewRepresentationInput](shapes-6.md#viewrepresentationinput)> | no | length 1..10 | A list of structures that contains the dialect of the view, and the query that defines the view. |
| `ViewVersionId` | long | no | range -1..; model default `0` | The ID value that identifies this view's version. For materialized views, the version ID is the Apache Iceberg table's snapshot ID. |
| `ViewVersionToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The version ID of the Apache Iceberg table. |
| `RefreshSeconds` | long | no |  | Auto refresh interval in seconds for the materialized view. If not specified, the view will not automatically refresh. |
| `LastRefreshType` | [LastRefreshType](shapes-3.md#lastrefreshtype) | no |  | The type of the materialized view's last refresh. Valid values: `Full`, `Incremental`. |
| `SubObjects` | list<string> | no | length 0..10 | A list of base table ARNs that make up the view. |
| `SubObjectVersionIds` | list<long> | no | length 0..250 | List of the Apache Iceberg table versions referenced by the materialized view. |
| `SubObjectsStatistics` | list<[SubObjectStatistics](shapes-5.md#subobjectstatistics)> | no | length 0..250 | Statistics for each sub-object referenced by the materialized view, such as the source type, Glue version ID, and the partition, file, and byte counts. Each entry describes one sub-object, identified by its source type. |
| `SparkPipelineInfo` | map<string, string> | no | length 0..50 | A map of key-value pairs containing Spark Declarative Pipelines (SDP) information for the materialized view. |

### ViewDialect

- Kind: enum

| Value | Description |
|---|---|
| `REDSHIFT` |  |
| `ATHENA` |  |
| `SPARK` |  |

### ViewRepresentation

- Kind: structure
- A structure that contains the dialect of the view, and the query that defines the view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dialect` | [ViewDialect](shapes-6.md#viewdialect) | no |  | The dialect of the query engine. |
| `DialectVersion` | string | no | length 1..255 | The version of the dialect of the query engine. For example, 3.0.0. |
| `ViewOriginalText` | string | no | length 0..409600 | The `SELECT` query provided by the customer during `CREATE VIEW DDL`. This SQL is not used during a query on a view (`ViewExpandedText` is used instead). `ViewOriginalText` is used for cases like `SHOW CREATE VIEW` where users want to see the original DDL command that created the view. |
| `ViewExpandedText` | string | no | length 0..409600 | The expanded SQL for the view. This SQL is used by engines while processing a query on a view. Engines may perform operations during view creation to transform `ViewOriginalText` to `ViewExpandedText`. For example:<br>- Fully qualified identifiers: `SELECT * from table1 -> SELECT * from db1.table1` |
| `ValidationConnection` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to be used to validate the specific representation of the view. |
| `IsStale` | boolean | no |  | Dialects marked as stale are no longer valid and must be updated before they can be queried in their respective query engines. |

### ViewRepresentationInput

- Kind: structure
- A structure containing details of a representation to update or create a Lake Formation view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dialect` | [ViewDialect](shapes-6.md#viewdialect) | no |  | A parameter that specifies the engine type of a specific representation. |
| `DialectVersion` | string | no | length 1..255 | A parameter that specifies the version of the engine of a specific representation. |
| `ViewOriginalText` | string | no | length 0..409600 | A string that represents the original SQL query that describes the view. |
| `ValidationConnection` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to be used to validate the specific representation of the view. |
| `ViewExpandedText` | string | no | length 0..409600 | A string that represents the SQL query that describes the view with expanded resource ARNs |

### ViewUpdateAction

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `REPLACE` |  |
| `ADD_OR_REPLACE` |  |
| `DROP` |  |

### ViewValidation

- Kind: structure
- A structure that contains information for an analytical engine to validate a view, prior to persisting the view metadata. Used in the case of direct `UpdateTable` or `CreateTable` API calls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dialect` | [ViewDialect](shapes-6.md#viewdialect) | no |  | The dialect of the query engine. |
| `DialectVersion` | string | no | length 1..255 | The version of the dialect of the query engine. For example, 3.0.0. |
| `ViewValidationText` | string | no | length 0..409600 | The `SELECT` query that defines the view, as provided by the customer. |
| `UpdateTime` | timestamp | no |  | The time of the last update. |
| `State` | [ResourceState](shapes-4.md#resourcestate) | no |  | The state of the validation. |
| `Error` | [ErrorDetail](shapes-2.md#errordetail) | no |  | An error associated with the validation. |

### WorkerType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `G.1X` |  |
| `G.2X` |  |
| `G.4X` |  |
| `G.8X` |  |
| `G.025X` |  |
| `Z.2X` |  |
| `G.12X` |  |
| `G.16X` |  |
| `R.1X` |  |
| `R.2X` |  |
| `R.4X` |  |
| `R.8X` |  |
| `G.1X.GRAVITON` |  |
| `G.2X.GRAVITON` |  |
| `G.4X.GRAVITON` |  |
| `G.8X.GRAVITON` |  |
| `G.12X.GRAVITON` |  |
| `G.16X.GRAVITON` |  |
| `R.1X.GRAVITON` |  |
| `R.2X.GRAVITON` |  |
| `R.4X.GRAVITON` |  |
| `R.8X.GRAVITON` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `DynamicTransform`: the model description of `Version` says "This field is not used and will be deprecated in future release." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
