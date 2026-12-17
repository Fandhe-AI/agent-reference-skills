---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service data types (database-migration-service) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `database-migration-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json#L19532-L19542 (shape `SourceType`, lines 19532-19542 of the model file, verbatim):

```json
    "com.amazonaws.databasemigrationservice#SourceType": {
      "type": "enum",
      "members": {
        "replication_instance": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "replication-instance"
          }
        }
      }
    },
```

## Options / Props

### CollectorResponse

- Kind: structure
- Describes a Fleet Advisor collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectorReferencedId` | string | no |  | The reference ID of the Fleet Advisor collector. |
| `CollectorName` | string | no |  | The name of the Fleet Advisor collector . |
| `CollectorVersion` | string | no |  | The version of your Fleet Advisor collector, in semantic versioning format, for example `1.0.2` |
| `VersionStatus` | [VersionStatus](shapes-2.md#versionstatus) | no |  | Whether the collector version is up to date. |
| `Description` | string | no |  | A summary description of the Fleet Advisor collector. |
| `S3BucketName` | string | no |  | The Amazon S3 bucket that the Fleet Advisor collector uses to store inventory metadata. |
| `ServiceAccessRoleArn` | string | no |  | The IAM role that grants permissions to access the specified Amazon S3 bucket. |
| `CollectorHealthCheck` | [CollectorHealthCheck](shapes-1.md#collectorhealthcheck) | no |  |  |
| `LastDataReceived` | string | no |  | The timestamp of the last time the collector received data, in the following format: `2022-01-24T19:04:02.596113Z` |
| `RegisteredDate` | string | no |  | The timestamp when DMS registered the collector, in the following format: `2022-01-24T19:04:02.596113Z` |
| `CreatedDate` | string | no |  | The timestamp when you created the collector, in the following format: `2022-01-24T19:04:02.596113Z` |
| `ModifiedDate` | string | no |  | The timestamp when DMS last modified the collector, in the following format: `2022-01-24T19:04:02.596113Z` |
| `InventoryData` | [InventoryData](shapes-1.md#inventorydata) | no |  |  |

### DataMigration

- Kind: structure
- This object provides information about a DMS data migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationName` | string | no |  | The user-friendly name for the data migration. |
| `DataMigrationArn` | string | no |  | The Amazon Resource Name (ARN) that identifies this replication. |
| `DataMigrationCreateTime` | timestamp | no |  | The UTC time when DMS created the data migration. |
| `DataMigrationStartTime` | timestamp | no |  | The UTC time when DMS started the data migration. |
| `DataMigrationEndTime` | timestamp | no |  | The UTC time when data migration ended. |
| `ServiceAccessRoleArn` | string | no |  | The IAM role that the data migration uses to access Amazon Web Services resources. |
| `MigrationProjectArn` | string | no |  | The Amazon Resource Name (ARN) of the data migration's associated migration project. |
| `DataMigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | Specifies whether the data migration is full-load only, change data capture (CDC) only, or full-load and CDC. |
| `DataMigrationSettings` | [DataMigrationSettings](shapes-1.md#datamigrationsettings) | no |  | Specifies CloudWatch settings and selection rules for the data migration. |
| `SourceDataSettings` | list<[SourceDataSetting](shapes-2.md#sourcedatasetting)> | no |  | Specifies information about the data migration's source data provider. |
| `TargetDataSettings` | list<[TargetDataSetting](shapes-2.md#targetdatasetting)> | no |  | Specifies information about the data migration's target data provider. |
| `DataMigrationStatistics` | [DataMigrationStatistics](shapes-1.md#datamigrationstatistics) | no |  | Provides information about the data migration's run, including start and stop time, latency, and data migration progress. |
| `DataMigrationStatus` | string | no |  | The current status of the data migration. |
| `PublicIpAddresses` | list<string> | no | sensitive | The IP addresses of the endpoints for the data migration. |
| `DataMigrationCidrBlocks` | list<string> | no |  | The CIDR blocks of the endpoints for the data migration. |
| `LastFailureMessage` | string | no |  | Information about the data migration's most recent error or failure. |
| `StopReason` | string | no |  | The reason the data migration last stopped. |

### DataProvider

- Kind: structure
- Provides information that defines a data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProviderName` | string | no |  | The name of the data provider. |
| `DataProviderArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the data provider. |
| `DataProviderCreationTime` | timestamp | no |  | The time the data provider was created. |
| `Description` | string | no |  | A description of the data provider. Descriptions can have up to 31 characters. A description can contain only ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter. |
| `Engine` | string | no |  | The type of database engine for the data provider.<br>Valid values: `aurora`, `aurora-postgresql`, `db2`, `db2-zos`, `docdb`, `mariadb`, `mongodb`, `mysql`, `oracle`, `postgres`, `redshift`, `sqlserver`, and `sybase`. A value of `aurora` represents Amazon Aurora MySQL-Compatible Edition. |
| `Virtual` | boolean | no |  | Indicates whether the data provider is virtual. |
| `Settings` | [DataProviderSettings](shapes-2.md#dataprovidersettings) | no |  | The settings in JSON format for a data provider. |

### DataProviderSettings

- Kind: union
- Provides information that defines a data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftSettings` | [RedshiftDataProviderSettings](shapes-1.md#redshiftdataprovidersettings) | no |  |  |
| `PostgreSqlSettings` | [PostgreSqlDataProviderSettings](shapes-1.md#postgresqldataprovidersettings) | no |  |  |
| `MySqlSettings` | [MySqlDataProviderSettings](shapes-1.md#mysqldataprovidersettings) | no |  |  |
| `OracleSettings` | [OracleDataProviderSettings](shapes-1.md#oracledataprovidersettings) | no |  |  |
| `SybaseAseSettings` | [SybaseAseDataProviderSettings](shapes-2.md#sybaseasedataprovidersettings) | no |  |  |
| `MicrosoftSqlServerSettings` | [MicrosoftSqlServerDataProviderSettings](shapes-1.md#microsoftsqlserverdataprovidersettings) | no |  |  |
| `DocDbSettings` | [DocDbDataProviderSettings](shapes-1.md#docdbdataprovidersettings) | no |  |  |
| `MariaDbSettings` | [MariaDbDataProviderSettings](shapes-1.md#mariadbdataprovidersettings) | no |  | Provides information that defines a MariaDB data provider. |
| `IbmDb2LuwSettings` | [IbmDb2LuwDataProviderSettings](shapes-1.md#ibmdb2luwdataprovidersettings) | no |  | Provides information that defines an IBM DB2 LUW data provider. |
| `IbmDb2zOsSettings` | [IbmDb2zOsDataProviderSettings](shapes-1.md#ibmdb2zosdataprovidersettings) | no |  | Provides information that defines an IBM DB2 for z/OS data provider. |
| `MongoDbSettings` | [MongoDbDataProviderSettings](shapes-1.md#mongodbdataprovidersettings) | no |  | Provides information that defines a MongoDB data provider. |

### DatabaseResponse

- Kind: structure
- Describes a database in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | no |  | The ID of a database in a Fleet Advisor collector inventory. |
| `DatabaseName` | string | no |  | The name of a database in a Fleet Advisor collector inventory. |
| `IpAddress` | string | no |  | The IP address of a database in a Fleet Advisor collector inventory. |
| `NumberOfSchemas` | long | no |  | The number of schemas in a Fleet Advisor collector inventory database. |
| `Server` | [ServerShortInfoResponse](shapes-2.md#servershortinforesponse) | no |  | The server name of a database in a Fleet Advisor collector inventory. |
| `SoftwareDetails` | [DatabaseInstanceSoftwareDetailsResponse](shapes-1.md#databaseinstancesoftwaredetailsresponse) | no |  | The software details of a database in a Fleet Advisor collector inventory, such as database engine and version. |
| `Collectors` | list<[CollectorShortInfoResponse](shapes-1.md#collectorshortinforesponse)> | no |  | A list of collectors associated with the database. |

### Endpoint

- Kind: structure
- Describes an endpoint of a database instance in response to operations such as the following:<br>- `CreateEndpoint`<br>- `DescribeEndpoint`<br>- `ModifyEndpoint`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointIdentifier` | string | no |  | The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens. |
| `EndpointType` | [ReplicationEndpointTypeValue](shapes-2.md#replicationendpointtypevalue) | no |  | The type of endpoint. Valid values are `source` and `target`. |
| `EngineName` | string | no |  | The database engine name. Valid values, depending on the EndpointType, include `"mysql"`, `"oracle"`, `"postgres"`, `"mariadb"`, `"aurora"`, `"aurora-postgresql"`, `"redshift"`, `"redshift-serverless"`, `"s3"`, `"db2"`, `"db2-zos"`, `"azuredb"`, `"sybase"`, `"dynamodb"`, `"mongodb"`, `"kinesis"`, `"kafka"`, `"elasticsearch"`, `"documentdb"`, `"sqlserver"`, `"neptune"`, and `"babelfish"`. |
| `EngineDisplayName` | string | no |  | The expanded name for the engine name. For example, if the `EngineName` parameter is "aurora", this value would be "Amazon Aurora MySQL". |
| `Username` | string | no |  | The user name used to connect to the endpoint. |
| `ServerName` | string | no |  | The name of the server at the endpoint. |
| `Port` | integer | no |  | The port value used to access the endpoint. |
| `DatabaseName` | string | no |  | The name of the database at the endpoint. |
| `ExtraConnectionAttributes` | string | no |  | Additional connection attributes used to connect to the endpoint. |
| `Status` | string | no |  | The status of the endpoint. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the connection parameters for the endpoint.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `EndpointArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) used for SSL connection to the endpoint. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the endpoint. The default value is `none`. |
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the `iam:PassRole` action. |
| `ExternalTableDefinition` | string | no |  | The external table definition. |
| `ExternalId` | string | no |  | Value returned by a call to CreateEndpoint that can be used for cross-account validation. Use it on a subsequent call to CreateEndpoint to create the endpoint with a cross-account. |
| `IsReadOnly` | boolean | no |  | Indicates whether the endpoint is read-only. When set to `true`, this endpoint is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only endpoints through their associated zero-ETL integration. |
| `DynamoDbSettings` | [DynamoDbSettings](shapes-1.md#dynamodbsettings) | no |  | The settings for the DynamoDB target endpoint. For more information, see the `DynamoDBSettings` structure. |
| `S3Settings` | [S3Settings](shapes-2.md#s3settings) | no |  | The settings for the S3 target endpoint. For more information, see the `S3Settings` structure. |
| `DmsTransferSettings` | [DmsTransferSettings](shapes-1.md#dmstransfersettings) | no |  | The settings for the DMS Transfer type source. For more information, see the DmsTransferSettings structure. |
| `MongoDbSettings` | [MongoDbSettings](shapes-1.md#mongodbsettings) | no |  | The settings for the MongoDB source endpoint. For more information, see the `MongoDbSettings` structure. |
| `KinesisSettings` | [KinesisSettings](shapes-1.md#kinesissettings) | no |  | The settings for the Amazon Kinesis target endpoint. For more information, see the `KinesisSettings` structure. |
| `KafkaSettings` | [KafkaSettings](shapes-1.md#kafkasettings) | no |  | The settings for the Apache Kafka target endpoint. For more information, see the `KafkaSettings` structure. |
| `ElasticsearchSettings` | [ElasticsearchSettings](shapes-1.md#elasticsearchsettings) | no |  | The settings for the OpenSearch source endpoint. For more information, see the `ElasticsearchSettings` structure. |
| `NeptuneSettings` | [NeptuneSettings](shapes-1.md#neptunesettings) | no |  | The settings for the Amazon Neptune target endpoint. For more information, see the `NeptuneSettings` structure. |
| `RedshiftSettings` | [RedshiftSettings](shapes-1.md#redshiftsettings) | no |  | Settings for the Amazon Redshift endpoint. |
| `PostgreSQLSettings` | [PostgreSQLSettings](shapes-1.md#postgresqlsettings) | no |  | The settings for the PostgreSQL source and target endpoint. For more information, see the `PostgreSQLSettings` structure. |
| `MySQLSettings` | [MySQLSettings](shapes-2.md#mysqlsettings) | no |  | The settings for the MySQL source and target endpoint. For more information, see the `MySQLSettings` structure. |
| `OracleSettings` | [OracleSettings](shapes-1.md#oraclesettings) | no |  | The settings for the Oracle source and target endpoint. For more information, see the `OracleSettings` structure. |
| `SybaseSettings` | [SybaseSettings](shapes-2.md#sybasesettings) | no |  | The settings for the SAP ASE source and target endpoint. For more information, see the `SybaseSettings` structure. |
| `MicrosoftSQLServerSettings` | [MicrosoftSQLServerSettings](shapes-2.md#microsoftsqlserversettings) | no |  | The settings for the Microsoft SQL Server source and target endpoint. For more information, see the `MicrosoftSQLServerSettings` structure. |
| `IBMDb2Settings` | [IBMDb2Settings](shapes-1.md#ibmdb2settings) | no |  | The settings for the IBM Db2 LUW source endpoint. For more information, see the `IBMDb2Settings` structure. |
| `DocDbSettings` | [DocDbSettings](shapes-1.md#docdbsettings) | no |  |  |
| `RedisSettings` | [RedisSettings](shapes-2.md#redissettings) | no |  | The settings for the Redis target endpoint. For more information, see the `RedisSettings` structure. |
| `GcpMySQLSettings` | [GcpMySQLSettings](shapes-2.md#gcpmysqlsettings) | no |  | Settings in JSON format for the source GCP MySQL endpoint. |
| `TimestreamSettings` | [TimestreamSettings](shapes-2.md#timestreamsettings) | no |  | The settings for the Amazon Timestream target endpoint. For more information, see the `TimestreamSettings` structure. |
| `LakehouseSettings` | [LakehouseSettings](shapes-1.md#lakehousesettings) | no |  | Settings in JSON format for the target Lakehouse endpoint. This parameter applies to endpoints that are automatically created by DMS for a Lakehouse data warehouse as part of a zero-ETL integration. |

### Event

- Kind: structure
- Describes an identifiable significant activity that affects a replication instance or task. This object can provide the message, the available event categories, the date and source of the event, and the DMS resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of an event source. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The type of DMS resource that generates events.<br>Valid values: replication-instance \| endpoint \| replication-task |
| `Message` | string | no |  | The event message. |
| `EventCategories` | list<string> | no |  | The event categories available for the specified source type. |
| `Date` | timestamp | no |  | The date of the event. |

### GcpMySQLSettings

- Kind: structure
- Settings in JSON format for the source GCP MySQL endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AfterConnectScript` | string | no |  | Specifies a script to run immediately after DMS connects to the endpoint. The migration task continues running regardless if the SQL statement succeeds or fails.<br>For this parameter, provide the code of the script itself, not the name of a file containing the script. |
| `CleanSourceMetadataOnMismatch` | boolean | no |  | Cleans and recreates table metadata information on the replication instance when a mismatch occurs. For example, in a situation where running an alter DDL on the table could result in different information about the table cached in the replication instance. |
| `DatabaseName` | string | no |  | Database name for the endpoint. For a MySQL source or target endpoint, don't explicitly specify the database using the `DatabaseName` request parameter on either the `CreateEndpoint` or `ModifyEndpoint` API call. Specifying `DatabaseName` when you create or modify a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task. |
| `EventsPollInterval` | integer | no |  | Specifies how often to check the binary log for new changes/events when the database is idle. The default is five seconds.<br>Example: `eventsPollInterval=5;`<br>In the example, DMS checks for changes in the binary logs every five seconds. |
| `TargetDbType` | [TargetDbType](shapes-2.md#targetdbtype) | no |  | Specifies where to migrate source tables on the target, either to a single database or multiple databases.<br>Example: `targetDbType=MULTIPLE_DATABASES` |
| `MaxFileSize` | integer | no |  | Specifies the maximum size (in KB) of any .csv file used to transfer data to a MySQL-compatible database.<br>Example: `maxFileSize=512` |
| `ParallelLoadThreads` | integer | no |  | Improves performance when loading data into the MySQL-compatible target database. Specifies how many threads to use to load the data into the MySQL-compatible target database. Setting a large number of threads can have an adverse effect on database performance, because a separate connection is required for each thread. The default is one.<br>Example: `parallelLoadThreads=1` |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. |
| `ServerName` | string | no |  | The MySQL host name. |
| `ServerTimezone` | string | no |  | Specifies the time zone for the source MySQL database.<br>Example: `serverTimezone=US/Pacific;`<br>Note: Do not enclose time zones in single quotes. |
| `Username` | string | no |  | Endpoint connection user name. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret.` The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the MySQL endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the MySQL endpoint connection details. |

### MetadataModelProperties

- Kind: union
- The properties of the metadata model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementProperties` | [StatementProperties](shapes-2.md#statementproperties) | no |  | The properties of the SQL statement. |

### MicrosoftSQLServerSettings

- Kind: structure
- Provides information that defines a Microsoft SQL Server endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | Endpoint TCP port. |
| `BcpPacketSize` | integer | no |  | The maximum size of the packets (in bytes) used to transfer data using BCP. |
| `DatabaseName` | string | no |  | Database name for the endpoint. |
| `ControlTablesFileGroup` | string | no |  | Specifies a file group for the DMS internal tables. When the replication task starts, all the internal DMS control tables (awsdms\_ apply_exception, awsdms_apply, awsdms_changes) are created for the specified file group. |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `QuerySingleAlwaysOnNode` | boolean | no |  | Cleans and recreates table metadata information on the replication instance when a mismatch occurs. An example is a situation where running an alter DDL statement on a table might result in different information about the table cached in the replication instance. |
| `ReadBackupOnly` | boolean | no |  | When this attribute is set to `Y`, DMS only reads changes from transaction log backups and doesn't read from the active transaction log file during ongoing replication. Setting this parameter to `Y` enables you to control active transaction log file growth during full load and ongoing replication tasks. However, it can add some source latency to ongoing replication. |
| `SafeguardPolicy` | [SafeguardPolicy](shapes-2.md#safeguardpolicy) | no |  | Use this attribute to minimize the need to access the backup log and enable DMS to prevent truncation using one of the following two methods.<br>Start transactions in the database: This is the default method. When this method is used, DMS prevents TLOG truncation by mimicking a transaction in the database. As long as such a transaction is open, changes that appear after the transaction started aren't truncated. If you need Microsoft Replication to be enabled in your database, then you must choose this method.<br>Exclusively use sp_repldone within a single task: When this method is used, DMS reads the changes and then uses sp_repldone to mark the TLOG transactions as ready for truncation. Although this method doesn't involve any transactional activities, it can only be used when Microsoft Replication isn't running. Also, when using this method, only one DMS task can access the database at any given time. Therefore, if you need to run parallel DMS tasks against the same database, use the default method. |
| `ServerName` | string | no |  | Fully qualified domain name of the endpoint. For an Amazon RDS SQL Server instance, this is the output of [DescribeDBInstances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html), in the `[Endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_Endpoint.html).Address` field. |
| `Username` | string | no |  | Endpoint connection user name. |
| `UseBcpFullLoad` | boolean | no |  | Use this to attribute to transfer data for full-load operations using BCP. When the target table contains an identity column that does not exist in the source table, you must disable the use BCP for loading table option. |
| `UseThirdPartyBackupDevice` | boolean | no |  | When this attribute is set to `Y`, DMS processes third-party transaction log backups if they are created in native format. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the SQL Server endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the SQL Server endpoint connection details. |
| `TrimSpaceInChar` | boolean | no |  | Use the `TrimSpaceInChar` source endpoint setting to right-trim data on CHAR and NCHAR data types during migration. Setting `TrimSpaceInChar` does not left-trim data. The default value is `true`. |
| `TlogAccessMode` | [TlogAccessMode](shapes-2.md#tlogaccessmode) | no |  | Indicates the mode used to fetch CDC data. |
| `ForceLobLookup` | boolean | no |  | Forces LOB lookup on inline LOB. |
| `AuthenticationMethod` | [SqlServerAuthenticationMethod](shapes-2.md#sqlserverauthenticationmethod) | no |  | Specifies the authentication method to be used with Microsoft SQL Server. |

### MigrationProject

- Kind: structure
- Provides information that defines a migration project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectName` | string | no |  | The name of the migration project. |
| `MigrationProjectArn` | string | no |  | The ARN string that uniquely identifies the migration project. |
| `MigrationProjectCreationTime` | timestamp | no |  | The time when the migration project was created. |
| `SourceDataProviderDescriptors` | list<[DataProviderDescriptor](shapes-1.md#dataproviderdescriptor)> | no |  | Information about the source data provider, including the name or ARN, and Secrets Manager parameters. |
| `TargetDataProviderDescriptors` | list<[DataProviderDescriptor](shapes-1.md#dataproviderdescriptor)> | no |  | Information about the target data provider, including the name or ARN, and Secrets Manager parameters. |
| `InstanceProfileArn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile for your migration project. |
| `InstanceProfileName` | string | no |  | The name of the associated instance profile. |
| `TransformationRules` | string | no |  | The transformation rules for the migration project in JSON format. Transformation rules let you customize how DMS Schema Conversion converts your source database objects, including renaming, adding prefixes or suffixes, and changing data types. For the transformation rule format and examples, see [Transformation rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-transformation-rules.html).<br>Note:<br>Homogeneous data migrations do not support transformation rules. |
| `Description` | string | no |  | A user-friendly description of the migration project. |
| `SchemaConversionApplicationAttributes` | [SCApplicationAttributes](shapes-2.md#scapplicationattributes) | no |  | The schema conversion application attributes, including the Amazon S3 bucket name and Amazon S3 role ARN. |

### MySQLSettings

- Kind: structure
- Provides information that defines a MySQL endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AfterConnectScript` | string | no |  | Specifies a script to run immediately after DMS connects to the endpoint. The migration task continues running regardless if the SQL statement succeeds or fails.<br>For this parameter, provide the code of the script itself, not the name of a file containing the script. |
| `CleanSourceMetadataOnMismatch` | boolean | no |  | Cleans and recreates table metadata information on the replication instance when a mismatch occurs. For example, in a situation where running an alter DDL on the table could result in different information about the table cached in the replication instance. |
| `DatabaseName` | string | no |  | Database name for the endpoint. For a MySQL source or target endpoint, don't explicitly specify the database using the `DatabaseName` request parameter on either the `CreateEndpoint` or `ModifyEndpoint` API call. Specifying `DatabaseName` when you create or modify a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task. |
| `EventsPollInterval` | integer | no |  | Specifies how often to check the binary log for new changes/events when the database is idle. The default is five seconds.<br>Example: `eventsPollInterval=5;`<br>In the example, DMS checks for changes in the binary logs every five seconds. |
| `TargetDbType` | [TargetDbType](shapes-2.md#targetdbtype) | no |  | Specifies where to migrate source tables on the target, either to a single database or multiple databases. If you specify `SPECIFIC_DATABASE`, specify the database name using the `DatabaseName` parameter of the `Endpoint` object.<br>Example: `targetDbType=MULTIPLE_DATABASES` |
| `MaxFileSize` | integer | no |  | Specifies the maximum size (in KB) of any .csv file used to transfer data to a MySQL-compatible database.<br>Example: `maxFileSize=512` |
| `ParallelLoadThreads` | integer | no |  | Improves performance when loading data into the MySQL-compatible target database. Specifies how many threads to use to load the data into the MySQL-compatible target database. Setting a large number of threads can have an adverse effect on database performance, because a separate connection is required for each thread. The default is one.<br>Example: `parallelLoadThreads=1` |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. |
| `ServerName` | string | no |  | The host name of the endpoint database.<br>For an Amazon RDS MySQL instance, this is the output of [DescribeDBInstances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html), in the `[Endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_Endpoint.html).Address` field.<br>For an Aurora MySQL instance, this is the output of [DescribeDBClusters](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBClusters.html), in the `Endpoint` field. |
| `ServerTimezone` | string | no |  | Specifies the time zone for the source MySQL database.<br>Example: `serverTimezone=US/Pacific;`<br>Note: Do not enclose time zones in single quotes. |
| `Username` | string | no |  | Endpoint connection user name. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the MySQL endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the MySQL endpoint connection details. |
| `ExecuteTimeout` | integer | no |  | Sets the client statement timeout (in seconds) for a MySQL source endpoint. |
| `ServiceAccessRoleArn` | string | no |  | The IAM role you can use to authenticate when connecting to your endpoint. Ensure to include `iam:PassRole` and `rds-db:connect` actions in permission policy. |
| `AuthenticationMethod` | [MySQLAuthenticationMethod](shapes-1.md#mysqlauthenticationmethod) | no |  | This attribute allows you to specify the authentication method as "iam auth". |

### PremigrationAssessmentStatus

- Kind: structure
- The results returned in `describe-replications` to display the results of the premigration assessment from the replication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PremigrationAssessmentRunArn` | string | no |  | The Amazon Resource Name (ARN) of this assessment run. |
| `FailOnAssessmentFailure` | boolean | no | model default `false` | A configurable setting you can set to `true` (the defualt setting) or `false`. Use this setting to to stop the replication from starting automatically if the assessment fails. This can help you evaluate the issue that is preventing the replication from running successfully. |
| `Status` | string | no |  | This describes the assessment run status. The status can be one of the following values:<br>- `cancelling`: The assessment run was canceled.<br>- `deleting`: The assessment run was deleted.<br>- `failed`: At least one individual assessment completed with a failed status.<br>- `error-provisioning`: An internal error occurred while resources were provisioned (during the `provisioning` status).<br>- `error-executing` An internal error occurred while individual assessments ran (during the `running` status).<br>- `invalid state`: The assessment run is in an unknown state.<br>- `passed`: All individual assessments have completed and none have a failed status.<br>- `provisioning`: The resources required to run individual assessments are being provisioned.<br>- `running`: Individual assessments are being run.<br>- `starting`: The assessment run is starting, but resources are not yet being provisioned for individual assessments.<br>- `warning`: At least one individual assessment completed with a warning status. |
| `PremigrationAssessmentRunCreationDate` | timestamp | no |  | The date which the assessment run was created. |
| `AssessmentProgress` | [ReplicationTaskAssessmentRunProgress](shapes-2.md#replicationtaskassessmentrunprogress) | no |  |  |
| `LastFailureMessage` | string | no |  | The last message generated by an individual assessment failure. |
| `ResultLocationBucket` | string | no |  | The Amazon S3 bucket that Database Migration Service Serverless created to store the results of this assessment run. |
| `ResultLocationFolder` | string | no |  | The folder within an Amazon S3 bucket where you want Database Migration Service to store the results of this assessment run. |
| `ResultEncryptionMode` | string | no |  | The supported values are `SSE_KMS` and `SSE_S3`. If these values are not provided, then the files are not encrypted at rest. For more information, see [Creating Amazon Web Services KMS keys to encrypt Amazon S3 target objects](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.KMSKeys). |
| `ResultKmsKeyArn` | string | no |  | The ARN of a custom KMS encryption key that you specify when you set `ResultEncryptionMode` to `SSE_KMS`. |
| `ResultStatistic` | [ReplicationTaskAssessmentRunResultStatistic](shapes-2.md#replicationtaskassessmentrunresultstatistic) | no |  |  |

### RedisSettings

- Kind: structure
- Provides information that defines a Redis target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | yes |  | Fully qualified domain name of the endpoint. |
| `Port` | integer | yes | model default `0` | Transmission Control Protocol (TCP) port for the endpoint. |
| `SslSecurityProtocol` | [SslSecurityProtocolValue](shapes-2.md#sslsecurityprotocolvalue) | no |  | The connection to a Redis target endpoint using Transport Layer Security (TLS). Valid values include `plaintext` and `ssl-encryption`. The default is `ssl-encryption`. The `ssl-encryption` option makes an encrypted connection. Optionally, you can identify an Amazon Resource Name (ARN) for an SSL certificate authority (CA) using the `SslCaCertificateArn`setting. If an ARN isn't given for a CA, DMS uses the Amazon root CA.<br>The `plaintext` option doesn't provide Transport Layer Security (TLS) encryption for traffic between endpoint and database. |
| `AuthType` | [RedisAuthTypeValue](shapes-1.md#redisauthtypevalue) | no |  | The type of authentication to perform when connecting to a Redis target. Options include `none`, `auth-token`, and `auth-role`. The `auth-token` option requires an `AuthPassword` value to be provided. The `auth-role` option requires `AuthUserName` and `AuthPassword` values to be provided. |
| `AuthUserName` | string | no |  | The user name provided with the `auth-role` option of the `AuthType` setting for a Redis target endpoint. |
| `AuthPassword` | string | no | sensitive | The password provided with the `auth-role` and `auth-token` options of the `AuthType` setting for a Redis target endpoint. |
| `SslCaCertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the certificate authority (CA) that DMS uses to connect to your Redis target endpoint. |

### Replication

- Kind: structure
- Provides information that describes a serverless replication created by the `CreateReplication` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigIdentifier` | string | no |  | The identifier for the `ReplicationConfig` associated with the replication. |
| `ReplicationConfigArn` | string | no |  | The Amazon Resource Name for the `ReplicationConfig` associated with the replication. |
| `SourceEndpointArn` | string | no |  | The Amazon Resource Name for an existing `Endpoint` the serverless replication uses for its data source. |
| `TargetEndpointArn` | string | no |  | The Amazon Resource Name for an existing `Endpoint` the serverless replication uses for its data target. |
| `ReplicationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The type of the serverless replication. |
| `Status` | string | no |  | The current status of the serverless replication. |
| `ProvisionData` | [ProvisionData](shapes-1.md#provisiondata) | no |  | Information about provisioning resources for an DMS serverless replication. |
| `PremigrationAssessmentStatuses` | list<[PremigrationAssessmentStatus](shapes-2.md#premigrationassessmentstatus)> | no |  | The status output of premigration assessment in describe-replications. |
| `StopReason` | string | no |  | The reason the replication task was stopped. This response parameter can return one of the following values:<br>- `"Stop Reason NORMAL"`<br>- `"Stop Reason RECOVERABLE_ERROR"`<br>- `"Stop Reason FATAL_ERROR"`<br>- `"Stop Reason FULL_LOAD_ONLY_FINISHED"`<br>- `"Stop Reason STOPPED_AFTER_FULL_LOAD"` – Full load completed, with cached changes not applied<br>- `"Stop Reason STOPPED_AFTER_CACHED_EVENTS"` – Full load completed, with cached changes applied<br>- `"Stop Reason EXPRESS_LICENSE_LIMITS_REACHED"`<br>- `"Stop Reason STOPPED_AFTER_DDL_APPLY"` – User-defined stop task after DDL applied<br>- `"Stop Reason STOPPED_DUE_TO_LOW_MEMORY"`<br>- `"Stop Reason STOPPED_DUE_TO_LOW_DISK"`<br>- `"Stop Reason STOPPED_AT_SERVER_TIME"` – User-defined server time for stopping task<br>- `"Stop Reason STOPPED_AT_COMMIT_TIME"` – User-defined commit time for stopping task<br>- `"Stop Reason RECONFIGURATION_RESTART"`<br>- `"Stop Reason RECYCLE_TASK"` |
| `FailureMessages` | list<string> | no |  | Error and other information about why a serverless replication failed. |
| `ReplicationStats` | [ReplicationStats](shapes-2.md#replicationstats) | no |  | This object provides a collection of statistics about a serverless replication. |
| `StartReplicationType` | string | no |  | The type of replication to start. |
| `CdcStartTime` | timestamp | no |  | Indicates the start time for a change data capture (CDC) operation. Use either `CdcStartTime` or `CdcStartPosition` to specify when you want a CDC operation to start. Specifying both values results in an error. |
| `CdcStartPosition` | string | no |  | Indicates the start time for a change data capture (CDC) operation. Use either `CdcStartTime` or `CdcStartPosition` to specify when you want a CDC operation to start. Specifying both values results in an error. |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time. |
| `RecoveryCheckpoint` | string | no |  | Indicates the last checkpoint that occurred during a change data capture (CDC) operation. You can provide this value to the `CdcStartPosition` parameter to start a CDC operation that begins at that checkpoint. |
| `ReplicationCreateTime` | timestamp | no |  | The time the serverless replication was created. |
| `ReplicationUpdateTime` | timestamp | no |  | The time the serverless replication was updated. |
| `ReplicationLastStopTime` | timestamp | no |  | The timestamp when replication was last stopped. |
| `ReplicationDeprovisionTime` | timestamp | no |  | The timestamp when DMS will deprovision the replication. |
| `IsReadOnly` | boolean | no |  | Indicates whether the serverless replication is read-only. When set to `true`, this replication is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only replications through their associated zero-ETL integration. |

### ReplicationConfig

- Kind: structure
- This object provides configuration information about a serverless replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigIdentifier` | string | no |  | The identifier for the `ReplicationConfig` associated with the replication. |
| `ReplicationConfigArn` | string | no |  | The Amazon Resource Name (ARN) of this DMS Serverless replication configuration. |
| `SourceEndpointArn` | string | no |  | The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration. |
| `TargetEndpointArn` | string | no |  | The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration. |
| `ReplicationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The type of the replication. |
| `ComputeConfig` | [ComputeConfig](shapes-1.md#computeconfig) | no |  | Configuration parameters for provisioning an DMS serverless replication. |
| `ReplicationSettings` | string | no |  | Configuration parameters for an DMS serverless replication. |
| `SupplementalSettings` | string | no |  | Additional parameters for an DMS serverless replication. |
| `TableMappings` | string | no |  | Table mappings specified in the replication. |
| `ReplicationConfigCreateTime` | timestamp | no |  | The time the serverless replication config was created. |
| `ReplicationConfigUpdateTime` | timestamp | no |  | The time the serverless replication config was updated. |
| `IsReadOnly` | boolean | no |  | Indicates whether the replication configuration is read-only. When set to `true`, this replication configuration is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only replication configurations through their associated zero-ETL integration. |

### ReplicationEndpointTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `source` |  |
| `target` |  |

### ReplicationInstance

- Kind: structure
- Provides information that defines a replication instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceIdentifier` | string | no |  | The replication instance identifier is a required parameter. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain 1-63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `myrepinstance` |
| `ReplicationInstanceClass` | string | no | length 0..30 | The compute and memory capacity of the replication instance as defined for the specified replication instance class. It is a required parameter, although a default value is pre-selected in the DMS console.<br>For more information on the settings and capacities for the available replication instance classes, see [Selecting the right DMS replication instance for your migration](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html#CHAP_ReplicationInstance.InDepth). |
| `ReplicationInstanceStatus` | string | no |  | The status of the replication instance. The possible return values include:<br>- `"available"`<br>- `"creating"`<br>- `"deleted"`<br>- `"deleting"`<br>- `"failed"`<br>- `"modifying"`<br>- `"upgrading"`<br>- `"rebooting"`<br>- `"resetting-master-credentials"`<br>- `"storage-full"`<br>- `"incompatible-credentials"`<br>- `"incompatible-network"`<br>- `"maintenance"` |
| `AllocatedStorage` | integer | no | model default `0` | The amount of storage (in gigabytes) that is allocated for the replication instance. |
| `InstanceCreateTime` | timestamp | no |  | The time the replication instance was created. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-2.md#vpcsecuritygroupmembership)> | no |  | The VPC security group for the instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone for the instance. |
| `ReplicationSubnetGroup` | [ReplicationSubnetGroup](shapes-2.md#replicationsubnetgroup) | no |  | The subnet group for the replication instance. |
| `PreferredMaintenanceWindow` | string | no |  | The maintenance window times for the replication instance. Any pending upgrades to the replication instance are performed during this time. |
| `PendingModifiedValues` | [ReplicationPendingModifiedValues](shapes-2.md#replicationpendingmodifiedvalues) | no |  | The pending modification values. |
| `MultiAZ` | boolean | no | model default `false` | Specifies whether the replication instance is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the Multi-AZ parameter is set to `true`. |
| `EngineVersion` | string | no |  | The engine version number of the replication instance.<br>If an engine version number is not specified when a replication instance is created, the default is the latest engine version available.<br>When modifying a major engine version of an instance, also set `AllowMajorVersionUpgrade` to `true`. |
| `AutoMinorVersionUpgrade` | boolean | no | model default `false` | Boolean value indicating if minor version upgrades will be automatically applied to the instance. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the data on the replication instance.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `ReplicationInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the replication instance. |
| `ReplicationInstancePublicIpAddress` | string | no | deprecated | The public IP address of the replication instance. |
| `ReplicationInstancePrivateIpAddress` | string | no | deprecated | The private IP address of the replication instance. |
| `ReplicationInstancePublicIpAddresses` | list<string> | no |  | One or more public IP addresses for the replication instance. |
| `ReplicationInstancePrivateIpAddresses` | list<string> | no |  | One or more private IP addresses for the replication instance. |
| `ReplicationInstanceIpv6Addresses` | list<string> | no |  | One or more IPv6 addresses for the replication instance. |
| `PubliclyAccessible` | boolean | no | model default `false` | Specifies the accessibility options for the replication instance. A value of `true` represents an instance with a public IP address. A value of `false` represents an instance with a private IP address. The default value is `true`. |
| `SecondaryAvailabilityZone` | string | no |  | The Availability Zone of the standby replication instance in a Multi-AZ deployment. |
| `FreeUntil` | timestamp | no |  | The expiration date of the free replication instance that is part of the Free DMS program. |
| `DnsNameServers` | string | no |  | The DNS name servers supported for the replication instance to access your on-premise source or target database. |
| `NetworkType` | string | no |  | The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported. |
| `KerberosAuthenticationSettings` | [KerberosAuthenticationSettings](shapes-1.md#kerberosauthenticationsettings) | no |  | Specifies the settings required for kerberos authentication when replicating an instance. |

### ReplicationInstanceTaskLog

- Kind: structure
- Contains metadata for a replication instance task log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskName` | string | no |  | The name of the replication task. |
| `ReplicationTaskArn` | string | no |  | The Amazon Resource Name (ARN) of the replication task. |
| `ReplicationInstanceTaskLogSize` | long | no | model default `0` | The size, in bytes, of the replication task log. |

### ReplicationPendingModifiedValues

- Kind: structure
- Provides information about the values of pending modifications to a replication instance. This data type is an object of the [`ReplicationInstance`](https://docs.aws.amazon.com/dms/latest/APIReference/API_ReplicationInstance.html) user-defined data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceClass` | string | no | length 0..30 | The compute and memory capacity of the replication instance as defined for the specified replication instance class.<br>For more information on the settings and capacities for the available replication instance classes, see [Selecting the right DMS replication instance for your migration](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html#CHAP_ReplicationInstance.InDepth). |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) that is allocated for the replication instance. |
| `MultiAZ` | boolean | no |  | Specifies whether the replication instance is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the Multi-AZ parameter is set to `true`. |
| `EngineVersion` | string | no |  | The engine version number of the replication instance. |
| `NetworkType` | string | no |  | The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported. |

### ReplicationStats

- Kind: structure
- This object provides a collection of statistics about a serverless replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FullLoadProgressPercent` | integer | no | model default `0` | The percent complete for the full load serverless replication. |
| `ElapsedTimeMillis` | long | no | model default `0` | The elapsed time of the replication, in milliseconds. |
| `TablesLoaded` | integer | no | model default `0` | The number of tables loaded for this replication. |
| `TablesLoading` | integer | no | model default `0` | The number of tables currently loading for this replication. |
| `TablesQueued` | integer | no | model default `0` | The number of tables queued for this replication. |
| `TablesErrored` | integer | no | model default `0` | The number of errors that have occured for this replication. |
| `FreshStartDate` | timestamp | no |  | The date the replication was started either with a fresh start or a target reload. |
| `StartDate` | timestamp | no |  | The date the replication is scheduled to start. |
| `StopDate` | timestamp | no |  | The date the replication was stopped. |
| `FullLoadStartDate` | timestamp | no |  | The date the replication full load was started. |
| `FullLoadFinishDate` | timestamp | no |  | The date the replication full load was finished. |

### ReplicationSubnetGroup

- Kind: structure
- Describes a subnet group in response to a request by the `DescribeReplicationSubnetGroups` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationSubnetGroupIdentifier` | string | no |  | The identifier of the replication instance subnet group. |
| `ReplicationSubnetGroupDescription` | string | no |  | A description for the replication subnet group. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `SubnetGroupStatus` | string | no |  | The status of the subnet group. |
| `Subnets` | list<[Subnet](shapes-2.md#subnet)> | no |  | The subnets that are in the subnet group. |
| `SupportedNetworkTypes` | list<string> | no |  | The IP addressing protocol supported by the subnet group. This is used by a replication instance with values such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported. |
| `IsReadOnly` | boolean | no |  | Indicates whether the replication subnet group is read-only. When set to `true`, this subnet group is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only subnet groups through their associated zero-ETL integration. |

### ReplicationSubnetGroupDoesNotCoverEnoughAZs

- Kind: structure (error, client)
- The replication subnet group does not cover enough Availability Zones (AZs). Edit the replication subnet group and add more AZs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicationTask

- Kind: structure
- Provides information that describes a replication task created by the `CreateReplicationTask` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskIdentifier` | string | no |  | The user-assigned replication task identifier or name.<br>Constraints:<br>- Must contain 1-255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SourceEndpointArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the endpoint. |
| `TargetEndpointArn` | string | no |  | The ARN that uniquely identifies the endpoint. |
| `ReplicationInstanceArn` | string | no |  | The ARN of the replication instance. |
| `MigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The type of migration. |
| `TableMappings` | string | no |  | Table mappings specified in the task. |
| `ReplicationTaskSettings` | string | no |  | The settings for the replication task. |
| `Status` | string | no |  | The status of the replication task. This response parameter can return one of the following values:<br>- `"moving"` – The task is being moved in response to running the [`MoveReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_MoveReplicationTask.html) operation.<br>- `"creating"` – The task is being created in response to running the [`CreateReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_CreateReplicationTask.html) operation.<br>- `"deleting"` – The task is being deleted in response to running the [`DeleteReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_DeleteReplicationTask.html) operation.<br>- `"failed"` – The task failed to successfully complete the database migration in response to running the [`StartReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html) operation.<br>- `"failed-move"` – The task failed to move in response to running the [`MoveReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_MoveReplicationTask.html) operation.<br>- `"modifying"` – The task definition is being modified in response to running the [`ModifyReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_ModifyReplicationTask.html) operation.<br>- `"ready"` – The task is in a `ready` state where it can respond to other task operations, such as [`StartReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html) or [`DeleteReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_DeleteReplicationTask.html).<br>- `"running"` – The task is performing a database migration in response to running the [`StartReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html) operation.<br>- `"starting"` – The task is preparing to perform a database migration in response to running the [`StartReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html) operation.<br>- `"stopped"` – The task has stopped in response to running the [`StopReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StopReplicationTask.html) operation.<br>- `"stopping"` – The task is preparing to stop in response to running the [`StopReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StopReplicationTask.html) operation.<br>- `"testing"` – The database migration specified for this task is being tested in response to running either the [`StartReplicationTaskAssessmentRun`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTaskAssessmentRun.html) or the [`StartReplicationTaskAssessment`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTaskAssessment.html) operation.<br>Note:<br>[`StartReplicationTaskAssessmentRun`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTaskAssessmentRun.html) is an improved premigration task assessment operation. The [`StartReplicationTaskAssessment`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTaskAssessment.html) operation assesses data type compatibility only between the source and target database of a given migration task. In contrast, [`StartReplicationTaskAssessmentRun`](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTaskAssessmentRun.html) enables you to specify a variety of premigration task assessments in addition to data type compatibility. These assessments include ones for the validity of primary key definitions and likely issues with database migration performance, among others. |
| `LastFailureMessage` | string | no |  | The last error (failure) message generated for the replication task. |
| `StopReason` | string | no |  | The reason the replication task was stopped. This response parameter can return one of the following values:<br>- `"Stop Reason NORMAL"` – The task completed successfully with no additional information returned.<br>- `"Stop Reason RECOVERABLE_ERROR"`<br>- `"Stop Reason FATAL_ERROR"`<br>- `"Stop Reason FULL_LOAD_ONLY_FINISHED"` – The task completed the full load phase. DMS applied cached changes if you set `StopTaskCachedChangesApplied` to `true`.<br>- `"Stop Reason STOPPED_AFTER_FULL_LOAD"` – Full load completed, with cached changes not applied<br>- `"Stop Reason STOPPED_AFTER_CACHED_EVENTS"` – Full load completed, with cached changes applied<br>- `"Stop Reason EXPRESS_LICENSE_LIMITS_REACHED"`<br>- `"Stop Reason STOPPED_AFTER_DDL_APPLY"` – User-defined stop task after DDL applied<br>- `"Stop Reason STOPPED_DUE_TO_LOW_MEMORY"`<br>- `"Stop Reason STOPPED_DUE_TO_LOW_DISK"`<br>- `"Stop Reason STOPPED_AT_SERVER_TIME"` – User-defined server time for stopping task<br>- `"Stop Reason STOPPED_AT_COMMIT_TIME"` – User-defined commit time for stopping task<br>- `"Stop Reason RECONFIGURATION_RESTART"`<br>- `"Stop Reason RECYCLE_TASK"` |
| `ReplicationTaskCreationDate` | timestamp | no |  | The date the replication task was created. |
| `ReplicationTaskStartDate` | timestamp | no |  | The date the replication task is scheduled to start. |
| `CdcStartPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to start. Use either `CdcStartPosition` or `CdcStartTime` to specify when you want the CDC operation to start. Specifying both values results in an error.<br>The value can be in date, checkpoint, or LSN/SCN format.<br>Date Example: --cdc-start-position “2018-03-08T12:12:12”<br>Checkpoint Example: --cdc-start-position "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#\*#0#93"<br>LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373” |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time.<br>Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12”<br>Commit time example: --cdc-stop-position “commit_time:2018-02-09T12:12:12“ |
| `RecoveryCheckpoint` | string | no |  | Indicates the last checkpoint that occurred during a change data capture (CDC) operation. You can provide this value to the `CdcStartPosition` parameter to start a CDC operation that begins at that checkpoint. |
| `ReplicationTaskArn` | string | no |  | The Amazon Resource Name (ARN) of the replication task. |
| `ReplicationTaskStats` | [ReplicationTaskStats](shapes-2.md#replicationtaskstats) | no |  | The statistics for the task, including elapsed time, tables loaded, and table errors. |
| `TaskData` | string | no |  | Supplemental information that the task requires to migrate the data for certain source and target endpoints. For more information, see [Specifying Supplemental Data for Task Settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.TaskData.html) in the Database Migration Service User Guide. |
| `TargetReplicationInstanceArn` | string | no |  | The ARN of the replication instance to which this task is moved in response to running the [`MoveReplicationTask`](https://docs.aws.amazon.com/dms/latest/APIReference/API_MoveReplicationTask.html) operation. Otherwise, this response parameter isn't a member of the `ReplicationTask` object. |

### ReplicationTaskAssessmentResult

- Kind: structure
- The task assessment report in JSON format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskIdentifier` | string | no |  | The replication task identifier of the task on which the task assessment was run. |
| `ReplicationTaskArn` | string | no |  | The Amazon Resource Name (ARN) of the replication task. |
| `ReplicationTaskLastAssessmentDate` | timestamp | no |  | The date the task assessment was completed. |
| `AssessmentStatus` | string | no |  | The status of the task assessment. |
| `AssessmentResultsFile` | string | no |  | The file containing the results of the task assessment. |
| `AssessmentResults` | string | no |  | The task assessment results in JSON format.<br>The response object only contains this field if you provide DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn in the request. |
| `S3ObjectUrl` | string | no | sensitive | The URL of the S3 object containing the task assessment results.<br>The response object only contains this field if you provide DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn in the request. |

### ReplicationTaskAssessmentRun

- Kind: structure
- Provides information that describes a premigration assessment run that you have started using the `StartReplicationTaskAssessmentRun` operation.<br>Some of the information appears based on other operations that can return the `ReplicationTaskAssessmentRun` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskAssessmentRunArn` | string | no |  | Amazon Resource Name (ARN) of this assessment run. |
| `ReplicationTaskArn` | string | no |  | ARN of the migration task associated with this premigration assessment run. |
| `Status` | string | no |  | Assessment run status.<br>This status can have one of the following values:<br>- `"cancelling"` – The assessment run was canceled by the `CancelReplicationTaskAssessmentRun` operation.<br>- `"deleting"` – The assessment run was deleted by the `DeleteReplicationTaskAssessmentRun` operation.<br>- `"failed"` – At least one individual assessment completed with a `failed` status.<br>- `"error-provisioning"` – An internal error occurred while resources were provisioned (during `provisioning` status).<br>- `"error-executing"` – An internal error occurred while individual assessments ran (during `running` status).<br>- `"invalid state"` – The assessment run is in an unknown state.<br>- `"passed"` – All individual assessments have completed, and none has a `failed` status.<br>- `"provisioning"` – Resources required to run individual assessments are being provisioned.<br>- `"running"` – Individual assessments are being run.<br>- `"starting"` – The assessment run is starting, but resources are not yet being provisioned for individual assessments.<br>- `"warning"` – At least one individual assessment completed with a `warning` status or all individual assessments were skipped (completed with a `skipped` status). |
| `ReplicationTaskAssessmentRunCreationDate` | timestamp | no |  | Date on which the assessment run was created using the `StartReplicationTaskAssessmentRun` operation. |
| `AssessmentProgress` | [ReplicationTaskAssessmentRunProgress](shapes-2.md#replicationtaskassessmentrunprogress) | no |  | Indication of the completion progress for the individual assessments specified to run. |
| `LastFailureMessage` | string | no |  | Last message generated by an individual assessment failure. |
| `ServiceAccessRoleArn` | string | no |  | ARN of the service role used to start the assessment run using the `StartReplicationTaskAssessmentRun` operation. The role must allow the `iam:PassRole` action. |
| `ResultLocationBucket` | string | no |  | Amazon S3 bucket where DMS stores the results of this assessment run. |
| `ResultLocationFolder` | string | no |  | Folder in an Amazon S3 bucket where DMS stores the results of this assessment run. |
| `ResultEncryptionMode` | string | no |  | Encryption mode used to encrypt the assessment run results. |
| `ResultKmsKeyArn` | string | no |  | ARN of the KMS encryption key used to encrypt the assessment run results. |
| `AssessmentRunName` | string | no |  | Unique name of the assessment run. |
| `IsLatestTaskAssessmentRun` | boolean | no | model default `false` | Indicates that the following PreflightAssessmentRun is the latest for the ReplicationTask. The status is either true or false. |
| `ResultStatistic` | [ReplicationTaskAssessmentRunResultStatistic](shapes-2.md#replicationtaskassessmentrunresultstatistic) | no |  | Result statistics for a completed assessment run, showing aggregated statistics of IndividualAssessments for how many assessments were passed, failed, or encountered issues such as errors or warnings. |

### ReplicationTaskAssessmentRunProgress

- Kind: structure
- The progress values reported by the `AssessmentProgress` response element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndividualAssessmentCount` | integer | no | model default `0` | The number of individual assessments that are specified to run. |
| `IndividualAssessmentCompletedCount` | integer | no | model default `0` | The number of individual assessments that have completed, successfully or not. |

### ReplicationTaskAssessmentRunResultStatistic

- Kind: structure
- The object containing the result statistics for a completed assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Passed` | integer | no | model default `0` | The number of individual assessments that successfully passed all checks in the assessment run. |
| `Failed` | integer | no | model default `0` | The number of individual assessments that failed to meet the criteria defined in the assessment run. |
| `Error` | integer | no | model default `0` | The number of individual assessments that encountered a critical error and could not complete properly. |
| `Warning` | integer | no | model default `0` | Indicates that the recent completed AssessmentRun triggered a warning. |
| `Cancelled` | integer | no | model default `0` | The number of individual assessments that were cancelled during the assessment run. |
| `Skipped` | integer | no | model default `0` | The number of individual assessments that were skipped during the assessment run. |

### ReplicationTaskIndividualAssessment

- Kind: structure
- Provides information that describes an individual assessment from a premigration assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskIndividualAssessmentArn` | string | no |  | Amazon Resource Name (ARN) of this individual assessment. |
| `ReplicationTaskAssessmentRunArn` | string | no |  | ARN of the premigration assessment run that is created to run this individual assessment. |
| `IndividualAssessmentName` | string | no |  | Name of this individual assessment. |
| `Status` | string | no |  | Individual assessment status.<br>This status can have one of the following values:<br>- `"cancelled"`<br>- `"error"`<br>- `"failed"`<br>- `"passed"`<br>- `"pending"`<br>- `"skipped"`<br>- `"running"` |
| `ReplicationTaskIndividualAssessmentStartDate` | timestamp | no |  | Date when this individual assessment was started as part of running the `StartReplicationTaskAssessmentRun` operation. |

### ReplicationTaskStats

- Kind: structure
- In response to a request by the `DescribeReplicationTasks` operation, this object provides a collection of statistics about a replication task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FullLoadProgressPercent` | integer | no | model default `0` | The percent complete for the full load migration task. |
| `ElapsedTimeMillis` | long | no | model default `0` | The elapsed time of the task, in milliseconds. |
| `TablesLoaded` | integer | no | model default `0` | The number of tables loaded for this task. |
| `TablesLoading` | integer | no | model default `0` | The number of tables currently loading for this task. |
| `TablesQueued` | integer | no | model default `0` | The number of tables queued for this task. |
| `TablesErrored` | integer | no | model default `0` | The number of errors that have occurred during this task. |
| `FreshStartDate` | timestamp | no |  | The date the replication task was started either with a fresh start or a target reload. |
| `StartDate` | timestamp | no |  | The date the replication task was started either with a fresh start or a resume. For more information, see [StartReplicationTaskType](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html#DMS-StartReplicationTask-request-StartReplicationTaskType). |
| `StopDate` | timestamp | no |  | The date the replication task was stopped. |
| `FullLoadStartDate` | timestamp | no |  | The date the replication task full load was started. |
| `FullLoadFinishDate` | timestamp | no |  | The date the replication task full load was completed. |

### ResourceAlreadyExistsFault

- Kind: structure (error, client)
- The resource you are attempting to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceArn` | string | no |  |  |

### ResourceNotFoundFault

- Kind: structure (error, client)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourcePendingMaintenanceActions

- Kind: structure
- Identifies an DMS resource and any pending actions for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The Amazon Resource Name (ARN) of the DMS resource that the pending maintenance action applies to. For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN) for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Introduction.AWS.ARN.html) in the DMS documentation. |
| `PendingMaintenanceActionDetails` | list<[PendingMaintenanceAction](shapes-1.md#pendingmaintenanceaction)> | no |  | Detailed information about the pending maintenance action. |

### ResourceQuotaExceededFault

- Kind: structure (error, client)
- The quota for this resource quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3AccessDeniedFault

- Kind: structure (error, client)
- Insufficient privileges are preventing access to an Amazon S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3ResourceNotFoundFault

- Kind: structure (error, client)
- A specified Amazon S3 bucket, bucket folder, or other object can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3Settings

- Kind: structure
- Settings for exporting data to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the `iam:PassRole` action. It is a required parameter that enables DMS to write and read objects from an S3 bucket. |
| `ExternalTableDefinition` | string | no |  | Specifies how tables are defined in the S3 source files only. |
| `CsvRowDelimiter` | string | no |  | The delimiter used to separate rows in the .csv file for both source and target. The default is a carriage return (`\n`). |
| `CsvDelimiter` | string | no |  | The delimiter used to separate columns in the .csv file for both source and target. The default is a comma. |
| `BucketFolder` | string | no |  | An optional parameter to set a folder name in the S3 bucket. If provided, tables are created in the path `bucketFolder/schema_name/table_name/`. If this parameter isn't specified, then the path used is `schema_name/table_name/`. |
| `BucketName` | string | no |  | The name of the S3 bucket. |
| `CompressionType` | [CompressionTypeValue](shapes-1.md#compressiontypevalue) | no |  | An optional parameter to use GZIP to compress the target files. Set to GZIP to compress the target files. Either set this parameter to NONE (the default) or don't use it to leave the files uncompressed. This parameter applies to both .csv and .parquet file formats. |
| `EncryptionMode` | [EncryptionModeValue](shapes-1.md#encryptionmodevalue) | no |  | The type of server-side encryption that you want to use for your data. This encryption type is part of the endpoint settings or the extra connections attributes for Amazon S3. You can choose either `SSE_S3` (the default) or `SSE_KMS`.<br>Note:<br>For the `ModifyEndpoint` operation, you can change the existing value of the `EncryptionMode` parameter from `SSE_KMS` to `SSE_S3`. But you can’t change the existing value from `SSE_S3` to `SSE_KMS`.<br>To use `SSE_S3`, you need an Identity and Access Management (IAM) role with permission to allow `"arn:aws:s3:::dms-*"` to use the following actions:<br>- `s3:CreateBucket`<br>- `s3:ListBucket`<br>- `s3:DeleteBucket`<br>- `s3:GetBucketLocation`<br>- `s3:GetObject`<br>- `s3:PutObject`<br>- `s3:DeleteObject`<br>- `s3:GetObjectVersion`<br>- `s3:GetBucketPolicy`<br>- `s3:PutBucketPolicy`<br>- `s3:DeleteBucketPolicy` |
| `ServerSideEncryptionKmsKeyId` | string | no |  | If you are using `SSE_KMS` for the `EncryptionMode`, provide the KMS key ID. The key that you use needs an attached policy that enables Identity and Access Management (IAM) user permissions and allows use of the key.<br>Here is a CLI example: `aws dms create-endpoint --endpoint-identifier value --endpoint-type target --engine-name s3 --s3-settings ServiceAccessRoleArn=value,BucketFolder=value,BucketName=value,EncryptionMode=SSE_KMS,ServerSideEncryptionKmsKeyId=value` |
| `DataFormat` | [DataFormatValue](shapes-1.md#dataformatvalue) | no |  | The format of the data that you want to use for output. You can choose one of the following:<br>- `csv` : This is a row-based file format with comma-separated values (.csv).<br>- `parquet` : Apache Parquet (.parquet) is a columnar storage file format that features efficient compression and provides faster query response. |
| `EncodingType` | [EncodingTypeValue](shapes-1.md#encodingtypevalue) | no |  | The type of encoding you are using:<br>- `RLE_DICTIONARY` uses a combination of bit-packing and run-length encoding to store repeated values more efficiently. This is the default.<br>- `PLAIN` doesn't use encoding at all. Values are stored as they are.<br>- `PLAIN_DICTIONARY` builds a dictionary of the values encountered in a given column. The dictionary is stored in a dictionary page for each column chunk. |
| `DictPageSizeLimit` | integer | no |  | The maximum size of an encoded dictionary page of a column. If the dictionary page exceeds this, this column is stored using an encoding type of `PLAIN`. This parameter defaults to 1024 \* 1024 bytes (1 MiB), the maximum size of a dictionary page before it reverts to `PLAIN` encoding. This size is used for .parquet file format only. |
| `RowGroupLength` | integer | no |  | The number of rows in a row group. A smaller row group size provides faster reads. But as the number of row groups grows, the slower writes become. This parameter defaults to 10,000 rows. This number is used for .parquet file format only.<br>If you choose a value larger than the maximum, `RowGroupLength` is set to the max row group length in bytes (64 \* 1024 \* 1024). |
| `DataPageSize` | integer | no |  | The size of one data page in bytes. This parameter defaults to 1024 \* 1024 bytes (1 MiB). This number is used for .parquet file format only. |
| `ParquetVersion` | [ParquetVersionValue](shapes-1.md#parquetversionvalue) | no |  | The version of the Apache Parquet format that you want to use: `parquet_1_0` (the default) or `parquet_2_0`. |
| `EnableStatistics` | boolean | no |  | A value that enables statistics for Parquet pages and row groups. Choose `true` to enable statistics, `false` to disable. Statistics include `NULL`, `DISTINCT`, `MAX`, and `MIN` values. This parameter defaults to `true`. This value is used for .parquet file format only. |
| `IncludeOpForFullLoad` | boolean | no |  | A value that enables a full load to write INSERT operations to the comma-separated value (.csv) or .parquet output files only to indicate how the rows were added to the source database.<br>Note:<br>DMS supports the `IncludeOpForFullLoad` parameter in versions 3.1.4 and later.<br>DMS supports the use of the .parquet files with the `IncludeOpForFullLoad` parameter in versions 3.4.7 and later.<br>For full load, records can only be inserted. By default (the `false` setting), no information is recorded in these output files for a full load to indicate that the rows were inserted at the source database. If `IncludeOpForFullLoad` is set to `true` or `y`, the INSERT is recorded as an I annotation in the first field of the .csv file. This allows the format of your target records from a full load to be consistent with the target records from a CDC load.<br>Note:<br>This setting works together with the `CdcInsertsOnly` and the `CdcInsertsAndUpdates` parameters for output to .csv files only. For more information about how these settings work together, see [Indicating Source DB Operations in Migrated S3 Data](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.Configuring.InsertOps) in the Database Migration Service User Guide.. |
| `CdcInsertsOnly` | boolean | no |  | A value that enables a change data capture (CDC) load to write only INSERT operations to .csv or columnar storage (.parquet) output files. By default (the `false` setting), the first field in a .csv or .parquet record contains the letter I (INSERT), U (UPDATE), or D (DELETE). These values indicate whether the row was inserted, updated, or deleted at the source database for a CDC load to the target.<br>If `CdcInsertsOnly` is set to `true` or `y`, only INSERTs from the source database are migrated to the .csv or .parquet file. For .csv format only, how these INSERTs are recorded depends on the value of `IncludeOpForFullLoad`. If `IncludeOpForFullLoad` is set to `true`, the first field of every CDC record is set to I to indicate the INSERT operation at the source. If `IncludeOpForFullLoad` is set to `false`, every CDC record is written without a first field to indicate the INSERT operation at the source. For more information about how these settings work together, see [Indicating Source DB Operations in Migrated S3 Data](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.Configuring.InsertOps) in the Database Migration Service User Guide..<br>Note:<br>DMS supports the interaction described preceding between the `CdcInsertsOnly` and `IncludeOpForFullLoad` parameters in versions 3.1.4 and later.<br>`CdcInsertsOnly` and `CdcInsertsAndUpdates` can't both be set to `true` for the same endpoint. Set either `CdcInsertsOnly` or `CdcInsertsAndUpdates` to `true` for the same endpoint, but not both. |
| `TimestampColumnName` | string | no |  | A value that when nonblank causes DMS to add a column with timestamp information to the endpoint data for an Amazon S3 target.<br>Note:<br>DMS supports the `TimestampColumnName` parameter in versions 3.1.4 and later.<br>DMS includes an additional `STRING` column in the .csv or .parquet object files of your migrated data when you set `TimestampColumnName` to a nonblank value.<br>For a full load, each row of this timestamp column contains a timestamp for when the data was transferred from the source to the target by DMS.<br>For a change data capture (CDC) load, each row of the timestamp column contains the timestamp for the commit of that row in the source database.<br>The string format for this timestamp column value is `yyyy-MM-dd HH:mm:ss.SSSSSS`. By default, the precision of this value is in microseconds. For a CDC load, the rounding of the precision depends on the commit timestamp supported by DMS for the source database.<br>When the `AddColumnName` parameter is set to `true`, DMS also includes a name for the timestamp column that you set with `TimestampColumnName`. |
| `ParquetTimestampInMillisecond` | boolean | no |  | A value that specifies the precision of any `TIMESTAMP` column values that are written to an Amazon S3 object file in .parquet format.<br>Note:<br>DMS supports the `ParquetTimestampInMillisecond` parameter in versions 3.1.4 and later.<br>When `ParquetTimestampInMillisecond` is set to `true` or `y`, DMS writes all `TIMESTAMP` columns in a .parquet formatted file with millisecond precision. Otherwise, DMS writes them with microsecond precision.<br>Currently, Amazon Athena and Glue can handle only millisecond precision for `TIMESTAMP` values. Set this parameter to `true` for S3 endpoint object files that are .parquet formatted only if you plan to query or process the data with Athena or Glue.<br>Note:<br>DMS writes any `TIMESTAMP` column values written to an S3 file in .csv format with microsecond precision.<br>Setting `ParquetTimestampInMillisecond` has no effect on the string format of the timestamp column value that is inserted by setting the `TimestampColumnName` parameter. |
| `CdcInsertsAndUpdates` | boolean | no |  | A value that enables a change data capture (CDC) load to write INSERT and UPDATE operations to .csv or .parquet (columnar storage) output files. The default setting is `false`, but when `CdcInsertsAndUpdates` is set to `true` or `y`, only INSERTs and UPDATEs from the source database are migrated to the .csv or .parquet file.<br>Important:<br>DMS supports the use of the .parquet files in versions 3.4.7 and later.<br>How these INSERTs and UPDATEs are recorded depends on the value of the `IncludeOpForFullLoad` parameter. If `IncludeOpForFullLoad` is set to `true`, the first field of every CDC record is set to either `I` or `U` to indicate INSERT and UPDATE operations at the source. But if `IncludeOpForFullLoad` is set to `false`, CDC records are written without an indication of INSERT or UPDATE operations at the source. For more information about how these settings work together, see [Indicating Source DB Operations in Migrated S3 Data](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.Configuring.InsertOps) in the Database Migration Service User Guide..<br>Note:<br>DMS supports the use of the `CdcInsertsAndUpdates` parameter in versions 3.3.1 and later.<br>`CdcInsertsOnly` and `CdcInsertsAndUpdates` can't both be set to `true` for the same endpoint. Set either `CdcInsertsOnly` or `CdcInsertsAndUpdates` to `true` for the same endpoint, but not both. |
| `DatePartitionEnabled` | boolean | no |  | When set to `true`, this parameter partitions S3 bucket folders based on transaction commit dates. The default value is `false`. For more information about date-based folder partitioning, see [Using date-based folder partitioning](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.DatePartitioning). |
| `DatePartitionSequence` | [DatePartitionSequenceValue](shapes-1.md#datepartitionsequencevalue) | no |  | Identifies the sequence of the date format to use during folder partitioning. The default value is `YYYYMMDD`. Use this parameter when `DatePartitionedEnabled` is set to `true`. |
| `DatePartitionDelimiter` | [DatePartitionDelimiterValue](shapes-1.md#datepartitiondelimitervalue) | no |  | Specifies a date separating delimiter to use during folder partitioning. The default value is `SLASH`. Use this parameter when `DatePartitionedEnabled` is set to `true`. |
| `UseCsvNoSupValue` | boolean | no |  | This setting applies if the S3 output files during a change data capture (CDC) load are written in .csv format. If set to `true` for columns not included in the supplemental log, DMS uses the value specified by [`CsvNoSupValue`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-CsvNoSupValue). If not set or set to `false`, DMS uses the null value for these columns.<br>Note:<br>This setting is supported in DMS versions 3.4.1 and later. |
| `CsvNoSupValue` | string | no |  | This setting only applies if your Amazon S3 output files during a change data capture (CDC) load are written in .csv format. If [`UseCsvNoSupValue`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-UseCsvNoSupValue) is set to true, specify a string value that you want DMS to use for all columns not included in the supplemental log. If you do not specify a string value, DMS uses the null value for these columns regardless of the `UseCsvNoSupValue` setting.<br>Note:<br>This setting is supported in DMS versions 3.4.1 and later. |
| `PreserveTransactions` | boolean | no |  | If set to `true`, DMS saves the transaction order for a change data capture (CDC) load on the Amazon S3 target specified by [`CdcPath`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-CdcPath). For more information, see [Capturing data changes (CDC) including transaction order on the S3 target](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.EndpointSettings.CdcPath).<br>Note:<br>This setting is supported in DMS versions 3.4.2 and later. |
| `CdcPath` | string | no |  | Specifies the folder path of CDC files. For an S3 source, this setting is required if a task captures change data; otherwise, it's optional. If `CdcPath` is set, DMS reads CDC files from this path and replicates the data changes to the target endpoint. For an S3 target if you set [`PreserveTransactions`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-PreserveTransactions) to `true`, DMS verifies that you have set this parameter to a folder path on your S3 target where DMS can save the transaction order for the CDC load. DMS creates this CDC folder path in either your S3 target working directory or the S3 target location specified by [`BucketFolder`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-BucketFolder) and [`BucketName`](https://docs.aws.amazon.com/dms/latest/APIReference/API_S3Settings.html#DMS-Type-S3Settings-BucketName).<br>For example, if you specify `CdcPath` as `MyChangedData`, and you specify `BucketName` as `MyTargetBucket` but do not specify `BucketFolder`, DMS creates the CDC folder path following: `MyTargetBucket/MyChangedData`.<br>If you specify the same `CdcPath`, and you specify `BucketName` as `MyTargetBucket` and `BucketFolder` as `MyTargetData`, DMS creates the CDC folder path following: `MyTargetBucket/MyTargetData/MyChangedData`.<br>For more information on CDC including transaction order on an S3 target, see [Capturing data changes (CDC) including transaction order on the S3 target](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.EndpointSettings.CdcPath).<br>Note:<br>This setting is supported in DMS versions 3.4.2 and later. |
| `UseTaskStartTimeForFullLoadTimestamp` | boolean | no |  | When set to true, this parameter uses the task start time as the timestamp column value instead of the time data is written to target. For full load, when `useTaskStartTimeForFullLoadTimestamp` is set to `true`, each row of the timestamp column contains the task start time. For CDC loads, each row of the timestamp column contains the transaction commit time.<br>When `useTaskStartTimeForFullLoadTimestamp` is set to `false`, the full load timestamp in the timestamp column increments with the time data arrives at the target. |
| `CannedAclForObjects` | [CannedAclForObjectsValue](shapes-1.md#cannedaclforobjectsvalue) | no |  | A value that enables DMS to specify a predefined (canned) access control list for objects created in an Amazon S3 bucket as .csv or .parquet files. For more information about Amazon S3 canned ACLs, see [Canned ACL](http://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl) in the Amazon S3 Developer Guide.<br>The default value is NONE. Valid values include NONE, PRIVATE, PUBLIC_READ, PUBLIC_READ_WRITE, AUTHENTICATED_READ, AWS_EXEC_READ, BUCKET_OWNER_READ, and BUCKET_OWNER_FULL_CONTROL. |
| `AddColumnName` | boolean | no |  | An optional parameter that, when set to `true` or `y`, you can use to add column name information to the .csv output file.<br>The default value is `false`. Valid values are `true`, `false`, `y`, and `n`. |
| `CdcMaxBatchInterval` | integer | no |  | Maximum length of the interval, defined in seconds, after which to output a file to Amazon S3.<br>When `CdcMaxBatchInterval` and `CdcMinFileSize` are both specified, the file write is triggered by whichever parameter condition is met first within an DMS CloudFormation template.<br>The default value is 60 seconds. |
| `CdcMinFileSize` | integer | no |  | Minimum file size, defined in kilobytes, to reach for a file output to Amazon S3.<br>When `CdcMinFileSize` and `CdcMaxBatchInterval` are both specified, the file write is triggered by whichever parameter condition is met first within an DMS CloudFormation template.<br>The default value is 32 MB. |
| `CsvNullValue` | string | no |  | An optional parameter that specifies how DMS treats null values. While handling the null value, you can use this parameter to pass a user-defined string as null when writing to the target. For example, when target columns are nullable, you can use this option to differentiate between the empty string value and the null value. So, if you set this parameter value to the empty string ("" or ''), DMS treats the empty string as the null value instead of `NULL`.<br>The default value is `NULL`. Valid values include any valid string. |
| `IgnoreHeaderRows` | integer | no |  | When this value is set to 1, DMS ignores the first row header in a .csv file. A value of 1 turns on the feature; a value of 0 turns off the feature.<br>The default is 0. |
| `MaxFileSize` | integer | no |  | A value that specifies the maximum size (in KB) of any .csv file to be created while migrating to an S3 target during full load.<br>The default value is 1,048,576 KB (1 GB). Valid values include 1 to 1,048,576. |
| `Rfc4180` | boolean | no |  | For an S3 source, when this value is set to `true` or `y`, each leading double quotation mark has to be followed by an ending double quotation mark. This formatting complies with RFC 4180. When this value is set to `false` or `n`, string literals are copied to the target as is. In this case, a delimiter (row or column) signals the end of the field. Thus, you can't use a delimiter as part of the string, because it signals the end of the value.<br>For an S3 target, an optional parameter used to set behavior to comply with RFC 4180 for data migrated to Amazon S3 using .csv file format only. When this value is set to `true` or `y` using Amazon S3 as a target, if the data has quotation marks or newline characters in it, DMS encloses the entire column with an additional pair of double quotation marks ("). Every quotation mark within the data is repeated twice.<br>The default value is `true`. Valid values include `true`, `false`, `y`, and `n`. |
| `DatePartitionTimezone` | string | no |  | When creating an S3 target endpoint, set `DatePartitionTimezone` to convert the current UTC time into a specified time zone. The conversion occurs when a date partition folder is created and a CDC filename is generated. The time zone format is Area/Location. Use this parameter when `DatePartitionedEnabled` is set to true, as shown in the following example:<br>`s3-settings='{"DatePartitionEnabled": true, "DatePartitionSequence": "YYYYMMDDHH", "DatePartitionDelimiter": "SLASH", "DatePartitionTimezone":"Asia/Seoul", "BucketName": "dms-nattarat-test"}'` |
| `AddTrailingPaddingCharacter` | boolean | no |  | Use the S3 target endpoint setting `AddTrailingPaddingCharacter` to add padding on string data. The default value is `false`. |
| `ExpectedBucketOwner` | string | no |  | To specify a bucket owner and prevent sniping, you can use the `ExpectedBucketOwner` endpoint setting.<br>Example: `--s3-settings='{"ExpectedBucketOwner": "AWS_Account_ID"}'`<br>When you make a request to test a connection or perform a migration, S3 checks the account ID of the bucket owner against the specified parameter. |
| `GlueCatalogGeneration` | boolean | no |  | When true, allows Glue to catalog your S3 bucket. Creating an Glue catalog lets you use Athena to query your data. |

### SCApplicationAttributes

- Kind: structure
- Provides information that defines a schema conversion application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketPath` | string | no |  | The path for the Amazon S3 bucket that the application uses for exporting assessment reports. |
| `S3BucketRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### SNSInvalidTopicFault

- Kind: structure (error, client)
- The SNS topic is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSNoAuthorizationFault

- Kind: structure (error, client)
- You are not authorized for the SNS subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SafeguardPolicy

- Kind: enum

| Value | Description |
|---|---|
| `rely-on-sql-server-replication-agent` |  |
| `exclusive-automatic-truncation` |  |
| `shared-automatic-truncation` |  |

### SchemaConversionRequest

- Kind: structure
- Provides information about a schema conversion action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The schema conversion operation status. Possible values:<br>- `RECEIVED` – The operation is received but not yet queued for processing.<br>- `IN_PROGRESS` – The operation is queued or actively running.<br>- `SUCCESS` – The operation completed successfully.<br>- `FAILED` – The operation did not complete.<br>- `CANCELING` – The operation is being canceled. The operation might still succeed or fail before cancellation takes effect.<br>- `CANCELED` – The operation was canceled before completion. |
| `RequestIdentifier` | string | no |  | The identifier for the schema conversion action. |
| `MigrationProjectArn` | string | no |  | The migration project ARN. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |
| `ExportSqlDetails` | [ExportSqlDetails](shapes-1.md#exportsqldetails) | no |  | The Amazon S3 location of the ZIP archive that contains the exported data definition language (DDL) scripts.<br>Note:<br>DMS populates this field only for the `DescribeMetadataModelExportsAsScript` operation. |
| `Progress` | [Progress](shapes-1.md#progress) | no |  |  |

### SchemaResponse

- Kind: structure
- Describes a schema in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeLineCount` | long | no |  | The number of lines of code in a schema in a Fleet Advisor collector inventory. |
| `CodeSize` | long | no |  | The size level of the code in a schema in a Fleet Advisor collector inventory. |
| `Complexity` | string | no |  | The complexity level of the code in a schema in a Fleet Advisor collector inventory. |
| `Server` | [ServerShortInfoResponse](shapes-2.md#servershortinforesponse) | no |  | The database server for a schema in a Fleet Advisor collector inventory. |
| `DatabaseInstance` | [DatabaseShortInfoResponse](shapes-1.md#databaseshortinforesponse) | no |  | The database for a schema in a Fleet Advisor collector inventory. |
| `SchemaId` | string | no |  | The ID of a schema in a Fleet Advisor collector inventory. |
| `SchemaName` | string | no |  | The name of a schema in a Fleet Advisor collector inventory. |
| `OriginalSchema` | [SchemaShortInfoResponse](shapes-2.md#schemashortinforesponse) | no |  |  |
| `Similarity` | double | no |  | The similarity value for a schema in a Fleet Advisor collector inventory. A higher similarity value indicates that a schema is likely to be a duplicate. |

### SchemaShortInfoResponse

- Kind: structure
- Describes a schema in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | string | no |  | The ID of a schema in a Fleet Advisor collector inventory. |
| `SchemaName` | string | no |  | The name of a schema in a Fleet Advisor collector inventory. |
| `DatabaseId` | string | no |  | The ID of a database in a Fleet Advisor collector inventory. |
| `DatabaseName` | string | no |  | The name of a database in a Fleet Advisor collector inventory. |
| `DatabaseIpAddress` | string | no |  | The IP address of a database in a Fleet Advisor collector inventory. |

### ServerShortInfoResponse

- Kind: structure
- Describes a server in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | no |  | The ID of a server in a Fleet Advisor collector inventory. |
| `IpAddress` | string | no |  | The IP address of a server in a Fleet Advisor collector inventory. |
| `ServerName` | string | no |  | The name address of a server in a Fleet Advisor collector inventory. |

### SourceDataSetting

- Kind: structure
- Defines settings for a source data provider for a data migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CDCStartPosition` | string | no |  | The change data capture (CDC) start position for the source data provider. |
| `CDCStartTime` | timestamp | no |  | The change data capture (CDC) start time for the source data provider. |
| `CDCStopTime` | timestamp | no |  | The change data capture (CDC) stop time for the source data provider. |
| `SlotName` | string | no |  | The name of the replication slot on the source data provider. This attribute is only valid for a PostgreSQL or Aurora PostgreSQL source. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `replication-instance` |  |

### SqlServerAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `kerberos` |  |

### SslSecurityProtocolValue

- Kind: enum

| Value | Description |
|---|---|
| `plaintext` |  |
| `ssl-encryption` |  |

### StartRecommendationsRequestEntry

- Kind: structure
- Provides information about the source database to analyze and provide target recommendations according to the specified requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | yes |  | The identifier of the source database. |
| `Settings` | [RecommendationSettings](shapes-1.md#recommendationsettings) | yes |  | The required target engine settings. |

### StartReplicationMigrationTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `reload-target` |  |
| `resume-processing` |  |
| `start-replication` |  |

### StartReplicationTaskTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `start-replication` |  |
| `resume-processing` |  |
| `reload-target` |  |

### StatementProperties

- Kind: structure
- The properties of the SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | string | yes |  | The SQL text of the statement. |

### StorageQuotaExceededFault

- Kind: structure (error, client)
- The storage quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Subnet

- Kind: structure
- In response to a request by the `DescribeReplicationSubnetGroups` operation, this object identifies a subnet by its given Availability Zone, subnet identifier, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | The subnet identifier. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  | The Availability Zone of the subnet. |
| `SubnetStatus` | string | no |  | The status of the subnet. |

### SubnetAlreadyInUse

- Kind: structure (error, client)
- The specified subnet is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SupportedEndpointType

- Kind: structure
- Provides information about types of supported endpoints in response to a request by the `DescribeEndpointTypes` operation. This information includes the type of endpoint, the database engine name, and whether change data capture (CDC) is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineName` | string | no |  | The database engine name. Valid values, depending on the EndpointType, include `"mysql"`, `"oracle"`, `"postgres"`, `"mariadb"`, `"aurora"`, `"aurora-postgresql"`, `"redshift"`, `"s3"`, `"db2"`, `"db2-zos"`, `"azuredb"`, `"sybase"`, `"dynamodb"`, `"mongodb"`, `"kinesis"`, `"kafka"`, `"elasticsearch"`, `"documentdb"`, `"sqlserver"`, `"neptune"`, and `"babelfish"`. |
| `SupportsCDC` | boolean | no | model default `false` | Indicates if change data capture (CDC) is supported. |
| `EndpointType` | [ReplicationEndpointTypeValue](shapes-2.md#replicationendpointtypevalue) | no |  | The type of endpoint. Valid values are `source` and `target`. |
| `ReplicationInstanceEngineMinimumVersion` | string | no |  | The earliest DMS engine version that supports this endpoint engine. Note that endpoint engines released with DMS versions earlier than 3.1.1 do not return a value for this parameter. |
| `EngineDisplayName` | string | no |  | The expanded name for the engine name. For example, if the `EngineName` parameter is "aurora", this value would be "Amazon Aurora MySQL". |

### SybaseAseDataProviderSettings

- Kind: structure
- Provides information that defines an SAP ASE data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the SAP ASE server. |
| `Port` | integer | no |  | The port value for the SAP ASE data provider. |
| `DatabaseName` | string | no |  | The database name on the SAP ASE data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the SAP ASE data provider. The default value is `none`. |
| `EncryptPassword` | boolean | no |  | Specifies whether to encrypt the password when connecting to the Sybase ASE database. When set to true, the connection password is encrypted during transmission. Default is true. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |

### SybaseSettings

- Kind: structure
- Provides information that defines a SAP ASE endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | Database name for the endpoint. |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. The default is 5000. |
| `ServerName` | string | no |  | Fully qualified domain name of the endpoint. |
| `Username` | string | no |  | Endpoint connection user name. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the SAP ASE endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the SAP SAE endpoint connection details. |

### TablePreparationMode

- Kind: enum

| Value | Description |
|---|---|
| `do-nothing` |  |
| `truncate` |  |
| `drop-tables-on-target` |  |

### TableStatistics

- Kind: structure
- Provides a collection of table statistics in response to a request by the `DescribeTableStatistics` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaName` | string | no |  | The schema name. |
| `TableName` | string | no |  | The name of the table. |
| `Inserts` | long | no | model default `0` | The number of insert actions performed on a table. |
| `Deletes` | long | no | model default `0` | The number of delete actions performed on a table. |
| `Updates` | long | no | model default `0` | The number of update actions performed on a table. |
| `Ddls` | long | no | model default `0` | The data definition language (DDL) used to build and modify the structure of your tables. |
| `AppliedInserts` | long | no |  | The number of insert actions applied on a target table. |
| `AppliedDeletes` | long | no |  | The number of delete actions applied on a target table. |
| `AppliedUpdates` | long | no |  | The number of update actions applied on a target table. |
| `AppliedDdls` | long | no |  | The number of data definition language (DDL) statements used to build and modify the structure of your tables applied on the target. |
| `FullLoadRows` | long | no | model default `0` | The number of rows added during the full load operation. |
| `FullLoadCondtnlChkFailedRows` | long | no | model default `0` | The number of rows that failed conditional checks during the full load operation (valid only for migrations where DynamoDB is the target). |
| `FullLoadErrorRows` | long | no | model default `0` | The number of rows that failed to load during the full load operation (valid only for migrations where DynamoDB is the target). |
| `FullLoadStartTime` | timestamp | no |  | The time when the full load operation started. |
| `FullLoadEndTime` | timestamp | no |  | The time when the full load operation completed. |
| `FullLoadReloaded` | boolean | no |  | A value that indicates if the table was reloaded (`true`) or loaded as part of a new full load operation (`false`). |
| `LastUpdateTime` | timestamp | no |  | The last time a table was updated. |
| `TableState` | string | no |  | The state of the tables described.<br>Valid states: Table does not exist \| Before load \| Full load \| Table completed \| Table cancelled \| Table error \| Table is being reloaded |
| `ValidationPendingRecords` | long | no | model default `0` | The number of records that have yet to be validated. |
| `ValidationFailedRecords` | long | no | model default `0` | The number of records that failed validation. |
| `ValidationSuspendedRecords` | long | no | model default `0` | The number of records that couldn't be validated. |
| `ValidationState` | string | no |  | The validation state of the table.<br>This parameter can have the following values:<br>- Not enabled – Validation isn't enabled for the table in the migration task.<br>- Pending records – Some records in the table are waiting for validation.<br>- Mismatched records – Some records in the table don't match between the source and target.<br>- Suspended records – Some records in the table couldn't be validated.<br>- No primary key –The table couldn't be validated because it has no primary key.<br>- Table error – The table wasn't validated because it's in an error state and some data wasn't migrated.<br>- Validated – All rows in the table are validated. If the table is updated, the status can change from Validated.<br>- Error – The table couldn't be validated because of an unexpected error.<br>- Pending validation – The table is waiting validation.<br>- Preparing table – Preparing the table enabled in the migration task for validation.<br>- Pending revalidation – All rows in the table are pending validation after the table was updated. |
| `ValidationStateDetails` | string | no |  | Additional details about the state of validation. |
| `ResyncState` | string | no |  | Records the current state of table resynchronization in the migration task.<br>This parameter can have the following values:<br>- Not enabled – Resync is not enabled for the table in the migration task.<br>- Pending – The tables are waiting for resync.<br>- In progress – Resync in progress for some records in the table.<br>- No primary key – The table could not be resynced because it has no primary key.<br>- Last resync at: `date/time` – Resync session is finished at time. Time provided in UTC format. |
| `ResyncRowsAttempted` | long | no |  | Records the total number of mismatched data rows where the system attempted to apply fixes in the target database. |
| `ResyncRowsSucceeded` | long | no |  | Records the total number of mismatched data rows where fixes were successfully applied in the target database. |
| `ResyncRowsFailed` | long | no |  | Records the total number of mismatched data rows where fix attempts failed in the target database. |
| `ResyncProgress` | double | no |  | Calculates the percentage of failed validations that were successfully resynced to the system. |

### TableToReload

- Kind: structure
- Provides the name of the schema and table to be reloaded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaName` | string | yes |  | The schema name of the table to be reloaded. |
| `TableName` | string | yes |  | The table name of the table to be reloaded. |

### Tag

- Kind: structure
- A user-defined key-value pair that describes metadata added to an DMS resource and that is used by operations such as the following:<br>- `AddTagsToResource`<br>- `ListTagsForResource`<br>- `RemoveTagsFromResource`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | A key is the required name of the tag. The string value can be 1-128 Unicode characters in length and can't be prefixed with "aws:" or "dms:". The string can only contain only the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-' (Java regular expressions: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |
| `Value` | string | no |  | A value is the optional value of the tag. The string value can be 1-256 Unicode characters in length and can't be prefixed with "aws:" or "dms:". The string can only contain only the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-' (Java regular expressions: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the resource for which the tag is created. |

### TargetDataSetting

- Kind: structure
- Defines settings for a target data provider for a data migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TablePreparationMode` | [TablePreparationMode](shapes-2.md#tablepreparationmode) | no |  | This setting determines how DMS handles the target tables before starting a data migration, either by leaving them untouched, dropping and recreating them, or truncating the existing data in the target tables. |

### TargetDbType

- Kind: enum

| Value | Description |
|---|---|
| `specific-database` |  |
| `multiple-databases` |  |

### TimestreamSettings

- Kind: structure
- Provides information that defines an Amazon Timestream endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | Database name for the endpoint. |
| `MemoryDuration` | integer | yes |  | Set this attribute to specify the length of time to store all of the tables in memory that are migrated into Amazon Timestream from the source database. Time is measured in units of hours. When Timestream data comes in, it first resides in memory for the specified duration, which allows quick access to it. |
| `MagneticDuration` | integer | yes |  | Set this attribute to specify the default magnetic duration applied to the Amazon Timestream tables in days. This is the number of days that records remain in magnetic store before being discarded. For more information, see [Storage](https://docs.aws.amazon.com/timestream/latest/developerguide/storage.html) in the [Amazon Timestream Developer Guide](https://docs.aws.amazon.com/timestream/latest/developerguide/). |
| `CdcInsertsAndUpdates` | boolean | no |  | Set this attribute to `true` to specify that DMS only applies inserts and updates, and not deletes. Amazon Timestream does not allow deleting records, so if this value is `false`, DMS nulls out the corresponding record in the Timestream database rather than deleting it. |
| `EnableMagneticStoreWrites` | boolean | no |  | Set this attribute to `true` to enable memory store writes. When this value is `false`, DMS does not write records that are older in days than the value specified in `MagneticDuration`, because Amazon Timestream does not allow memory writes by default. For more information, see [Storage](https://docs.aws.amazon.com/timestream/latest/developerguide/storage.html) in the [Amazon Timestream Developer Guide](https://docs.aws.amazon.com/timestream/latest/developerguide/). |

### TlogAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `BackupOnly` |  |
| `PreferBackup` |  |
| `PreferTlog` |  |
| `TlogOnly` |  |

### UpgradeDependencyFailureFault

- Kind: structure (error, client)
- An upgrade dependency is preventing the database migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UP_TO_DATE` |  |
| `OUTDATED` |  |
| `UNSUPPORTED` |  |

### VpcSecurityGroupMembership

- Kind: structure
- Describes the status of a security group associated with the virtual private cloud (VPC) hosting your replication and DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no |  | The VPC security group ID. |
| `Status` | string | no |  | The status of the VPC security group. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ReplicationInstance`: `ReplicationInstancePublicIpAddress` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `ReplicationInstancePrivateIpAddress` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)
