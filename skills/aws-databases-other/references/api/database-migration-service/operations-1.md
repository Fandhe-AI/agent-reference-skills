---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service operations (database-migration-service) (part 1/4)

## Signature / Usage

Operations of `database-migration-service` (sdkId `Database Migration Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddTagsToResource`

- Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or used in a Condition statement in an IAM policy for DMS. For more information, see [`Tag`](https://docs.aws.amazon.com/dms/latest/APIReference/API_Tag.html) data type description.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.AddTagsToResource`
- CLI: `aws dms add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `dms`)
- IAM actions: `dms:AddTagsToResource`

Request (`AddTagsToResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Identifies the DMS resource to which tags should be added. The value for this parameter is an Amazon Resource Name (ARN).<br>For DMS, you can tag a replication instance, an endpoint, or a replication task. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | One or more tags to be assigned to the resource. |

Response (`AddTagsToResourceResponse`):

(no members)

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `AddTagsToResource`, lines 103-116 of the model file, verbatim): Add tags to resource

```json
          {
            "title": "Add tags to resource",
            "documentation": "Adds metadata tags to an AWS DMS resource, including replication instance, endpoint, security group, and migration task. These tags can also be used with cost allocation reporting to track cost associated with AWS DMS resources, or used in a Condition statement in an IAM policy for AWS DMS.",
            "input": {
              "ResourceArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
              "Tags": [
                {
                  "Key": "Acount",
                  "Value": "1633456"
                }
              ]
            },
            "output": {}
          }
```

### `ApplyPendingMaintenanceAction`

- Applies a pending maintenance action to a resource (for example, to a replication instance).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ApplyPendingMaintenanceAction`
- CLI: `aws dms apply-pending-maintenance-action`
- boto3: `apply_pending_maintenance_action` (client `dms`)
- IAM actions: `dms:ApplyPendingMaintenanceAction`

Request (`ApplyPendingMaintenanceActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the DMS resource that the pending maintenance action applies to. |
| `ApplyAction` | string | yes |  | The pending maintenance action to apply to this resource.<br>Valid values: `os-upgrade`, `system-update`, `db-upgrade`, `os-patch` |
| `OptInType` | string | yes |  | A value that specifies the type of opt-in request, or undoes an opt-in request. You can't undo an opt-in request of type `immediate`.<br>Valid values:<br>- `immediate` - Apply the maintenance action immediately.<br>- `next-maintenance` - Apply the maintenance action during the next maintenance window for the resource.<br>- `undo-opt-in` - Cancel any existing `next-maintenance` opt-in requests. |

Response (`ApplyPendingMaintenanceActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePendingMaintenanceActions` | [ResourcePendingMaintenanceActions](shapes-2.md#resourcependingmaintenanceactions) |  | The DMS resource that the pending maintenance action will be applied to. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `BatchStartRecommendations`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Starts the analysis of up to 20 source databases to recommend target engines for each source database. This is a batch version of [StartRecommendations](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartRecommendations.html).<br>The result of analysis of each source database is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.BatchStartRecommendations`
- CLI: `aws dms batch-start-recommendations`
- boto3: `batch_start_recommendations` (client `dms`)
- IAM actions: `dms:BatchStartRecommendations`

Request (`BatchStartRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | list<[StartRecommendationsRequestEntry](shapes-2.md#startrecommendationsrequestentry)> | no |  | Provides information about source databases to analyze. After this analysis, Fleet Advisor recommends target engines for each source database. |

Response (`BatchStartRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ErrorEntries` | list<[BatchStartRecommendationsErrorEntry](shapes-1.md#batchstartrecommendationserrorentry)> |  | A list with error details about the analysis of each source database. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `CancelMetadataModelConversion`

- Cancels a single metadata model conversion operation that was started with `StartMetadataModelConversion`.<br>Required permissions: `dms:CancelMetadataModelConversion`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CancelMetadataModelConversion`
- CLI: `aws dms cancel-metadata-model-conversion`
- boto3: `cancel_metadata_model_conversion` (client `dms`)
- IAM actions: `dms:CancelMetadataModelConversion`

Request (`CancelMetadataModelConversionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `RequestIdentifier` | string | yes |  | The identifier for the metadata model conversion operation to cancel. This operation was initiated by StartMetadataModelConversion. |

Response (`CancelMetadataModelConversionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Request` | [SchemaConversionRequest](shapes-2.md#schemaconversionrequest) |  | The metadata model conversion request.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `CancelMetadataModelConversion`, lines 2105-2119 of the model file, verbatim): Cancel a metadata model conversion

```json
          {
            "title": "Cancel a metadata model conversion",
            "documentation": "The following example cancels a metadata model conversion operation.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "Request": {
                "Status": "CANCELING",
                "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
              }
            }
          }
```

### `CancelMetadataModelCreation`

- Cancels a single metadata model creation operation that was started with `StartMetadataModelCreation`.<br>Required permissions: `dms:CancelMetadataModelCreation`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CancelMetadataModelCreation`
- CLI: `aws dms cancel-metadata-model-creation`
- boto3: `cancel_metadata_model_creation` (client `dms`)
- IAM actions: `dms:CancelMetadataModelCreation`

Request (`CancelMetadataModelCreationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `RequestIdentifier` | string | yes |  | The identifier for the metadata model creation operation to cancel. This operation was initiated by `StartMetadataModelCreation`. |

Response (`CancelMetadataModelCreationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Request` | [SchemaConversionRequest](shapes-2.md#schemaconversionrequest) |  | The metadata model creation request.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `CancelMetadataModelCreation`, lines 2181-2195 of the model file, verbatim): Cancel a metadata model creation

```json
          {
            "title": "Cancel a metadata model creation",
            "documentation": "The following example cancels a metadata model creation operation.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "Request": {
                "Status": "CANCELING",
                "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
              }
            }
          }
```

### `CancelReplicationTaskAssessmentRun`

- Cancels a single premigration assessment run.<br>This operation prevents any individual assessments from running if they haven't started running. It also attempts to cancel any individual assessments that are currently running.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CancelReplicationTaskAssessmentRun`
- CLI: `aws dms cancel-replication-task-assessment-run`
- boto3: `cancel_replication_task_assessment_run` (client `dms`)
- IAM actions: `dms:CancelReplicationTaskAssessmentRun`

Request (`CancelReplicationTaskAssessmentRunMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskAssessmentRunArn` | string | yes |  | Amazon Resource Name (ARN) of the premigration assessment run to be canceled. |

Response (`CancelReplicationTaskAssessmentRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTaskAssessmentRun` | [ReplicationTaskAssessmentRun](shapes-2.md#replicationtaskassessmentrun) |  | The `ReplicationTaskAssessmentRun` object for the canceled assessment run. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `CreateDataMigration`

- Creates a data migration using the provided settings.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateDataMigration`
- CLI: `aws dms create-data-migration`
- boto3: `create_data_migration` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateDataMigration`, `iam:PassRole`

Request (`CreateDataMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationName` | string | no |  | A user-friendly name for the data migration. Data migration names have the following constraints:<br>- Must begin with a letter, and can only contain ASCII letters, digits, and hyphens.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Length must be from 1 to 255 characters. |
| `MigrationProjectIdentifier` | string | yes |  | An identifier for the migration project. |
| `DataMigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | yes |  | Specifies if the data migration is full-load only, change data capture (CDC) only, or full-load and CDC. |
| `ServiceAccessRoleArn` | string | yes |  | The Amazon Resource Name (ARN) for the service access role that you want to use to create the data migration. |
| `EnableCloudwatchLogs` | boolean | no |  | Specifies whether to enable CloudWatch logs for the data migration. |
| `SourceDataSettings` | list<[SourceDataSetting](shapes-2.md#sourcedatasetting)> | no |  | Specifies information about the source data provider. |
| `TargetDataSettings` | list<[TargetDataSetting](shapes-2.md#targetdatasetting)> | no |  | Specifies information about the target data provider. |
| `NumberOfJobs` | integer | no |  | The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load them to the target. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the data migration. |
| `SelectionRules` | string | no | sensitive | An optional JSON string specifying what tables, views, and schemas to include or exclude from the migration. |

Response (`CreateDataMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigration` | [DataMigration](shapes-2.md#datamigration) |  | Information about the created data migration. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidOperationFault`](shapes-1.md#invalidoperationfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

### `CreateDataProvider`

- Creates a data provider using the provided settings. A data provider stores a data store type and location information about your database.<br>Required permissions: `dms:CreateDataProvider`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateDataProvider`
- CLI: `aws dms create-data-provider`
- boto3: `create_data_provider` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateDataProvider`, `iam:PassRole`

Request (`CreateDataProviderMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProviderName` | string | no |  | A user-friendly name for the data provider. |
| `Description` | string | no |  | A user-friendly description of the data provider. |
| `Engine` | string | yes |  | The type of database engine for the data provider.<br>Valid values: `aurora`, `aurora-postgresql`, `db2`, `db2-zos`, `docdb`, `mariadb`, `mongodb`, `mysql`, `oracle`, `postgres`, `redshift`, `sqlserver`, and `sybase`. A value of `aurora` represents Amazon Aurora MySQL-Compatible Edition. |
| `Virtual` | boolean | no |  | Indicates whether the data provider is virtual. |
| `Settings` | [DataProviderSettings](shapes-2.md#dataprovidersettings) | yes |  | The settings in JSON format for a data provider. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the data provider. |

Response (`CreateDataProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataProvider` | [DataProvider](shapes-2.md#dataprovider) |  | The data provider that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateDataProvider`, lines 2896-2931 of the model file, verbatim): Create a Microsoft SQL Server data provider

```json
          {
            "title": "Create a Microsoft SQL Server data provider",
            "documentation": "The following example creates a Microsoft SQL Server data provider.",
            "input": {
              "DataProviderName": "example-data-provider",
              "Engine": "sqlserver",
              "Description": "Example data provider for documentation",
              "Settings": {
                "MicrosoftSqlServerSettings": {
                  "ServerName": "example-source-server.us-east-1.rds.amazonaws.com",
                  "Port": 1433,
                  "DatabaseName": "ExampleDatabase",
                  "SslMode": "verify-full",
                  "CertificateArn": "arn:aws:dms:us-east-1:111122223333:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
                }
              }
            },
            "output": {
              "DataProvider": {
                "DataProviderName": "example-data-provider",
                "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "DataProviderCreationTime": "2026-01-09T12:30:00.000000Z",
                "Description": "Example data provider for documentation",
                "Engine": "sqlserver",
                "Settings": {
                  "MicrosoftSqlServerSettings": {
                    "ServerName": "example-source-server.us-east-1.rds.amazonaws.com",
                    "Port": 1433,
                    "DatabaseName": "ExampleDatabase",
                    "SslMode": "verify-full",
                    "CertificateArn": "arn:aws:dms:us-east-1:111122223333:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                }
              }
            }
          }
```

### `CreateEndpoint`

- Creates an endpoint using the provided settings.<br>Note:<br>For a MySQL source or target endpoint, don't explicitly specify the database using the `DatabaseName` request parameter on the `CreateEndpoint` API call. Specifying `DatabaseName` when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateEndpoint`
- CLI: `aws dms create-endpoint`
- boto3: `create_endpoint` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateEndpoint`, `iam:PassRole`

Request (`CreateEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointIdentifier` | string | yes |  | The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens. |
| `EndpointType` | [ReplicationEndpointTypeValue](shapes-2.md#replicationendpointtypevalue) | yes |  | The type of endpoint. Valid values are `source` and `target`. |
| `EngineName` | string | yes |  | The type of engine for the endpoint. Valid values, depending on the `EndpointType` value, include `"mysql"`, `"oracle"`, `"postgres"`, `"mariadb"`, `"aurora"`, `"aurora-postgresql"`, `"opensearch"`, `"redshift"`, `"s3"`, `"db2"`, `"db2-zos"`, `"azuredb"`, `"sybase"`, `"dynamodb"`, `"mongodb"`, `"kinesis"`, `"kafka"`, `"elasticsearch"`, `"docdb"`, `"sqlserver"`, `"neptune"`, `"babelfish"`, `redshift-serverless`, `aurora-serverless`, `aurora-postgresql-serverless`, `gcp-mysql`, `azure-sql-managed-instance`, `redis`, `dms-transfer`. |
| `Username` | string | no |  | The user name to be used to log in to the endpoint database. |
| `Password` | string | no | sensitive | The password to be used to log in to the endpoint database. |
| `ServerName` | string | no |  | The name of the server where the endpoint database resides. |
| `Port` | integer | no |  | The port used by the endpoint database. |
| `DatabaseName` | string | no |  | The name of the endpoint database. For a MySQL source or target endpoint, do not specify DatabaseName. To migrate to a specific database, use this setting and `targetDbType`. |
| `ExtraConnectionAttributes` | string | no |  | Additional attributes associated with the connection. Each attribute is specified as a name-value pair associated by an equal sign (=). Multiple attributes are separated by a semicolon (;) with no additional white space. For information on the attributes available for connecting your source or target endpoint, see [Working with DMS Endpoints](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Endpoints.html) in the Database Migration Service User Guide. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the connection parameters for the endpoint.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the endpoint. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the certificate. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The Secure Sockets Layer (SSL) mode to use for the SSL connection. The default is `none` |
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the service access role that you want to use to create the endpoint. The role must allow the `iam:PassRole` action. |
| `ExternalTableDefinition` | string | no |  | The external table definition. |
| `DynamoDbSettings` | [DynamoDbSettings](shapes-1.md#dynamodbsettings) | no |  | Settings in JSON format for the target Amazon DynamoDB endpoint. For information about other available settings, see [Using Object Mapping to Migrate Data to DynamoDB](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DynamoDB.html#CHAP_Target.DynamoDB.ObjectMapping) in the Database Migration Service User Guide. |
| `S3Settings` | [S3Settings](shapes-2.md#s3settings) | no |  | Settings in JSON format for the target Amazon S3 endpoint. For more information about the available settings, see [Extra Connection Attributes When Using Amazon S3 as a Target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.Configuring) in the Database Migration Service User Guide. |
| `DmsTransferSettings` | [DmsTransferSettings](shapes-1.md#dmstransfersettings) | no |  | The settings in JSON format for the DMS transfer type of source endpoint.<br>Possible settings include the following:<br>- `ServiceAccessRoleArn` - The Amazon Resource Name (ARN) used by the service access IAM role. The role must allow the `iam:PassRole` action.<br>- `BucketName` - The name of the S3 bucket to use.<br>Shorthand syntax for these settings is as follows: `ServiceAccessRoleArn=string,BucketName=string`<br>JSON syntax for these settings is as follows: `{ "ServiceAccessRoleArn": "string", "BucketName": "string", }` |
| `MongoDbSettings` | [MongoDbSettings](shapes-1.md#mongodbsettings) | no |  | Settings in JSON format for the source MongoDB endpoint. For more information about the available settings, see [Endpoint configuration settings when using MongoDB as a source for Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.MongoDB.html#CHAP_Source.MongoDB.Configuration) in the Database Migration Service User Guide. |
| `KinesisSettings` | [KinesisSettings](shapes-1.md#kinesissettings) | no |  | Settings in JSON format for the target endpoint for Amazon Kinesis Data Streams. For more information about the available settings, see [Using object mapping to migrate data to a Kinesis data stream](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kinesis.html#CHAP_Target.Kinesis.ObjectMapping) in the Database Migration Service User Guide. |
| `KafkaSettings` | [KafkaSettings](shapes-1.md#kafkasettings) | no |  | Settings in JSON format for the target Apache Kafka endpoint. For more information about the available settings, see [Using object mapping to migrate data to a Kafka topic](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kafka.html#CHAP_Target.Kafka.ObjectMapping) in the Database Migration Service User Guide. |
| `ElasticsearchSettings` | [ElasticsearchSettings](shapes-1.md#elasticsearchsettings) | no |  | Settings in JSON format for the target OpenSearch endpoint. For more information about the available settings, see [Extra Connection Attributes When Using OpenSearch as a Target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Elasticsearch.html#CHAP_Target.Elasticsearch.Configuration) in the Database Migration Service User Guide. |
| `NeptuneSettings` | [NeptuneSettings](shapes-1.md#neptunesettings) | no |  | Settings in JSON format for the target Amazon Neptune endpoint. For more information about the available settings, see [Specifying graph-mapping rules using Gremlin and R2RML for Amazon Neptune as a target](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Neptune.html#CHAP_Target.Neptune.EndpointSettings) in the Database Migration Service User Guide. |
| `RedshiftSettings` | [RedshiftSettings](shapes-1.md#redshiftsettings) | no |  |  |
| `PostgreSQLSettings` | [PostgreSQLSettings](shapes-1.md#postgresqlsettings) | no |  | Settings in JSON format for the source and target PostgreSQL endpoint. For information about other available settings, see [Extra connection attributes when using PostgreSQL as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.PostgreSQL.html#CHAP_Source.PostgreSQL.ConnectionAttrib) and [Extra connection attributes when using PostgreSQL as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.PostgreSQL.html#CHAP_Target.PostgreSQL.ConnectionAttrib) in the Database Migration Service User Guide. |
| `MySQLSettings` | [MySQLSettings](shapes-2.md#mysqlsettings) | no |  | Settings in JSON format for the source and target MySQL endpoint. For information about other available settings, see [Extra connection attributes when using MySQL as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.MySQL.html#CHAP_Source.MySQL.ConnectionAttrib) and [Extra connection attributes when using a MySQL-compatible database as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.MySQL.html#CHAP_Target.MySQL.ConnectionAttrib) in the Database Migration Service User Guide. |
| `OracleSettings` | [OracleSettings](shapes-1.md#oraclesettings) | no |  | Settings in JSON format for the source and target Oracle endpoint. For information about other available settings, see [Extra connection attributes when using Oracle as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.ConnectionAttrib) and [Extra connection attributes when using Oracle as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Oracle.html#CHAP_Target.Oracle.ConnectionAttrib) in the Database Migration Service User Guide. |
| `SybaseSettings` | [SybaseSettings](shapes-2.md#sybasesettings) | no |  | Settings in JSON format for the source and target SAP ASE endpoint. For information about other available settings, see [Extra connection attributes when using SAP ASE as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.SAP.html#CHAP_Source.SAP.ConnectionAttrib) and [Extra connection attributes when using SAP ASE as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.SAP.html#CHAP_Target.SAP.ConnectionAttrib) in the Database Migration Service User Guide. |
| `MicrosoftSQLServerSettings` | [MicrosoftSQLServerSettings](shapes-2.md#microsoftsqlserversettings) | no |  | Settings in JSON format for the source and target Microsoft SQL Server endpoint. For information about other available settings, see [Extra connection attributes when using SQL Server as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.SQLServer.html#CHAP_Source.SQLServer.ConnectionAttrib) and [Extra connection attributes when using SQL Server as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.SQLServer.html#CHAP_Target.SQLServer.ConnectionAttrib) in the Database Migration Service User Guide. |
| `IBMDb2Settings` | [IBMDb2Settings](shapes-1.md#ibmdb2settings) | no |  | Settings in JSON format for the source IBM Db2 LUW endpoint. For information about other available settings, see [Extra connection attributes when using Db2 LUW as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.DB2.html#CHAP_Source.DB2.ConnectionAttrib) in the Database Migration Service User Guide. |
| `ResourceIdentifier` | string | no |  | A friendly name for the resource identifier at the end of the `EndpointArn` response parameter that is returned in the created `Endpoint` object. The value for this parameter can have up to 31 characters. It can contain only ASCII letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter, such as `Example-App-ARN1`. For example, this value might result in the `EndpointArn` value `arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1`. If you don't specify a `ResourceIdentifier` value, DMS generates a default identifier value for the end of `EndpointArn`. |
| `DocDbSettings` | [DocDbSettings](shapes-1.md#docdbsettings) | no |  |  |
| `RedisSettings` | [RedisSettings](shapes-2.md#redissettings) | no |  | Settings in JSON format for the target Redis endpoint. |
| `GcpMySQLSettings` | [GcpMySQLSettings](shapes-2.md#gcpmysqlsettings) | no |  | Settings in JSON format for the source GCP MySQL endpoint. |
| `TimestreamSettings` | [TimestreamSettings](shapes-2.md#timestreamsettings) | no |  | Settings in JSON format for the target Amazon Timestream endpoint. |

Response (`CreateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoint` | [Endpoint](shapes-2.md#endpoint) |  | The endpoint that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault)

Example from the model (`smithy.api#examples` of `CreateEndpoint`, lines 3029-3065 of the model file, verbatim): Create endpoint

```json
          {
            "title": "Create endpoint",
            "documentation": "Creates an endpoint using the provided settings.",
            "input": {
              "EndpointIdentifier": "test-endpoint-1",
              "EndpointType": "source",
              "EngineName": "mysql",
              "Username": "username",
              "Password": "pasword",
              "ServerName": "mydb.cx1llnox7iyx.us-west-2.rds.amazonaws.com",
              "Port": 3306,
              "DatabaseName": "testdb",
              "ExtraConnectionAttributes": "",
              "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
              "Tags": [
                {
                  "Key": "Acount",
                  "Value": "143327655"
                }
              ],
              "CertificateArn": "",
              "SslMode": "require"
            },
            "output": {
              "Endpoint": {
                "Username": "username",
                "Status": "active",
                "EndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:RAAR3R22XSH46S3PWLC3NJAWKM",
                "ServerName": "mydb.cx1llnox7iyx.us-west-2.rds.amazonaws.com",
                "EndpointType": "source",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
                "EngineName": "mysql",
                "EndpointIdentifier": "test-endpoint-1",
                "Port": 3306
              }
            }
          }
```

### `CreateEventSubscription`

- Creates an DMS event notification subscription.<br>You can specify the type of source (`SourceType`) you want to be notified of, provide a list of DMS source IDs (`SourceIds`) that triggers the events, and provide a list of event categories (`EventCategories`) for events you want to be notified of. If you specify both the `SourceType` and `SourceIds`, such as `SourceType = replication-instance` and `SourceIdentifier = my-replinstance`, you will be notified of all the replication instance events for the specified source. If you specify a `SourceType` but don't specify a `SourceIdentifier`, you receive notice of the events for that source type for all your DMS sources. If you don't specify either `SourceType` nor `SourceIdentifier`, you will be notified of events generated from all DMS sources belonging to your customer account.<br>For more information about DMS events, see [Working with Events and Notifications](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Events.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateEventSubscription`
- CLI: `aws dms create-event-subscription`
- boto3: `create_event_subscription` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateEventSubscription`

Request (`CreateEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the DMS event notification subscription. This name must be less than 255 characters. |
| `SnsTopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of DMS resource that generates the events. For example, if you want to be notified of events generated by a replication instance, you set this parameter to `replication-instance`. If this value isn't specified, all events are returned.<br>Valid values: `replication-instance` \| `replication-task` |
| `EventCategories` | list<string> | no |  | A list of event categories for a source type that you want to subscribe to. For more information, see [Working with Events and Notifications](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Events.html) in the Database Migration Service User Guide. |
| `SourceIds` | list<string> | no |  | A list of identifiers for which DMS provides notification events.<br>If you don't specify a value, notifications are provided for all sources.<br>If you specify multiple values, they must be of the same type. For example, if you specify a database instance ID, then all of the other values must be database instance IDs. |
| `Enabled` | boolean | no |  | A Boolean value; set to `true` to activate the subscription, or set to `false` to create the subscription but not activate it. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the event subscription. |

Response (`CreateEventSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  | The event subscription that was created. |

Errors: [`KMSAccessDeniedFault`](shapes-1.md#kmsaccessdeniedfault), [`KMSDisabledFault`](shapes-1.md#kmsdisabledfault), [`KMSInvalidStateFault`](shapes-1.md#kmsinvalidstatefault), [`KMSNotFoundFault`](shapes-1.md#kmsnotfoundfault), [`KMSThrottlingFault`](shapes-1.md#kmsthrottlingfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault)

### `CreateFleetAdvisorCollector`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Creates a Fleet Advisor collector using the specified parameters.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateFleetAdvisorCollector`
- CLI: `aws dms create-fleet-advisor-collector`
- boto3: `create_fleet_advisor_collector` (client `dms`)
- IAM actions: `dms:CreateFleetAdvisorCollector`, `iam:PassRole`

Request (`CreateFleetAdvisorCollectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectorName` | string | yes |  | The name of your Fleet Advisor collector (for example, `sample-collector`). |
| `Description` | string | no |  | A summary description of your Fleet Advisor collector. |
| `ServiceAccessRoleArn` | string | yes |  | The IAM role that grants permissions to access the specified Amazon S3 bucket. |
| `S3BucketName` | string | yes |  | The Amazon S3 bucket that the Fleet Advisor collector uses to store inventory metadata. |

Response (`CreateFleetAdvisorCollectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CollectorReferencedId` | string |  | The unique ID of the new Fleet Advisor collector, for example: `22fda70c-40d5-4acf-b233-a495bd8eb7f5` |
| `CollectorName` | string |  | The name of the new Fleet Advisor collector. |
| `Description` | string |  | A summary description of the Fleet Advisor collector. |
| `ServiceAccessRoleArn` | string |  | The IAM role that grants permissions to access the specified Amazon S3 bucket. |
| `S3BucketName` | string |  | The Amazon S3 bucket that the collector uses to store inventory metadata. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

### `CreateInstanceProfile`

- Creates the instance profile using the specified parameters.<br>Required permissions: `dms:CreateInstanceProfile`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateInstanceProfile`
- CLI: `aws dms create-instance-profile`
- boto3: `create_instance_profile` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateInstanceProfile`, `iam:PassRole`

Request (`CreateInstanceProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone where the instance profile will be created. The default value is a random, system-chosen Availability Zone in the Amazon Web Services Region where your data provider is created, for examplem `us-east-1d`. |
| `KmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance profile.<br>If you don't specify a value for the `KmsKeyArn` parameter, then DMS uses an Amazon Web Services owned encryption key to encrypt your resources. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the instance profile. A value of `true` represents an instance profile with a public IP address. A value of `false` represents an instance profile with a private IP address. The default value is `true`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the instance profile. |
| `NetworkType` | string | no |  | Specifies the network type for the instance profile. A value of `IPV4` represents an instance profile with IPv4 network type and only supports IPv4 addressing. A value of `IPV6` represents an instance profile with IPv6 network type and only supports IPv6 addressing. A value of `DUAL` represents an instance profile with dual network type that supports IPv4 and IPv6 addressing. |
| `InstanceProfileName` | string | no |  | A user-friendly name for the instance profile. |
| `Description` | string | no |  | A user-friendly description of the instance profile. |
| `SubnetGroupIdentifier` | string | no |  | A subnet group to associate with the instance profile. |
| `VpcSecurityGroups` | list<string> | no |  | Specifies the VPC security group names to be used with the instance profile. The VPC security group must work with the VPC containing the instance profile. |

Response (`CreateInstanceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | The instance profile that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `CreateInstanceProfile`, lines 3554-3583 of the model file, verbatim): Create an instance profile

```json
          {
            "title": "Create an instance profile",
            "documentation": "The following example creates an instance profile.",
            "input": {
              "InstanceProfileName": "example-instance-profile",
              "Description": "Example instance profile for documentation",
              "SubnetGroupIdentifier": "example-replication-subnet-group",
              "VpcSecurityGroups": [
                "sg-0123456789abcdef0"
              ],
              "KmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "NetworkType": "IPV4",
              "PubliclyAccessible": false
            },
            "output": {
              "InstanceProfile": {
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "KmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "PubliclyAccessible": false,
                "NetworkType": "IPV4",
                "InstanceProfileName": "example-instance-profile",
                "Description": "Example instance profile for documentation",
                "InstanceProfileCreationTime": "2026-01-09T12:30:00.000000Z",
                "SubnetGroupIdentifier": "example-replication-subnet-group",
                "VpcSecurityGroups": [
                  "sg-0123456789abcdef0"
                ]
              }
            }
          }
```

### `CreateMigrationProject`

- Creates the migration project using the specified parameters.<br>You can run this action only after you create an instance profile and data providers using [CreateInstanceProfile](https://docs.aws.amazon.com/dms/latest/APIReference/API_CreateInstanceProfile.html) and [CreateDataProvider](https://docs.aws.amazon.com/dms/latest/APIReference/API_CreateDataProvider.html).<br>Required permissions: `dms:CreateMigrationProject`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateMigrationProject`
- CLI: `aws dms create-migration-project`
- boto3: `create_migration_project` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateMigrationProject`, `iam:PassRole`

Request (`CreateMigrationProjectMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectName` | string | no |  | A user-friendly name for the migration project. |
| `SourceDataProviderDescriptors` | list<[DataProviderDescriptorDefinition](shapes-1.md#dataproviderdescriptordefinition)> | yes |  | Information about the source data provider, including the name, ARN, and Secrets Manager parameters. |
| `TargetDataProviderDescriptors` | list<[DataProviderDescriptorDefinition](shapes-1.md#dataproviderdescriptordefinition)> | yes |  | Information about the target data provider, including the name, ARN, and Amazon Web Services Secrets Manager parameters. |
| `InstanceProfileIdentifier` | string | yes |  | The identifier of the associated instance profile. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens. |
| `TransformationRules` | string | no |  | A JSON string that specifies the transformation rules for the migration project. Transformation rules let you customize how DMS Schema Conversion converts your source database objects, including renaming, adding prefixes or suffixes, and changing data types. For the transformation rule format and examples, see [Transformation rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-transformation-rules.html).<br>Note:<br>Homogeneous data migrations do not support transformation rules. |
| `Description` | string | no |  | A user-friendly description of the migration project. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the migration project. |
| `SchemaConversionApplicationAttributes` | [SCApplicationAttributes](shapes-2.md#scapplicationattributes) | no |  | The schema conversion application attributes, including the Amazon S3 bucket name and Amazon S3 role ARN. |

Response (`CreateMigrationProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MigrationProject` | [MigrationProject](shapes-2.md#migrationproject) |  | The migration project that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `CreateMigrationProject`, lines 3697-3755 of the model file, verbatim): Create a migration project

```json
          {
            "title": "Create a migration project",
            "documentation": "The following example creates a migration project.",
            "input": {
              "MigrationProjectName": "example-migration-project",
              "Description": "Example migration project for documentation",
              "SourceDataProviderDescriptors": [
                {
                  "DataProviderIdentifier": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-source-secret-A1B2C3",
                  "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role"
                }
              ],
              "TargetDataProviderDescriptors": [
                {
                  "DataProviderIdentifier": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-target-secret-A1B2C3",
                  "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role"
                }
              ],
              "InstanceProfileIdentifier": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "TransformationRules": "{\"rules\":[{\"rule-type\":\"transformation\",\"rule-id\":\"1\",\"rule-name\":\"1\",\"rule-target\":\"schema\",\"rule-action\":\"rename\",\"object-locator\":{\"schema-name\":\"ExampleSchema\"},\"value\":\"TargetSchema\"}]}",
              "SchemaConversionApplicationAttributes": {
                "S3BucketPath": "s3://amzn-s3-demo-bucket",
                "S3BucketRoleArn": "arn:aws:iam::111122223333:role/example-s3-access-role"
              }
            },
            "output": {
              "MigrationProject": {
                "MigrationProjectName": "example-migration-project",
                "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "MigrationProjectCreationTime": "2026-01-09T12:30:00.000000Z",
                "SourceDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-source-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "TargetDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-target-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "InstanceProfileName": "example-instance-profile",
                "TransformationRules": "{\"rules\":[{\"rule-type\":\"transformation\",\"rule-id\":\"1\",\"rule-name\":\"1\",\"rule-target\":\"schema\",\"rule-action\":\"rename\",\"object-locator\":{\"schema-name\":\"ExampleSchema\"},\"value\":\"TargetSchema\"}]}",
                "Description": "Example migration project for documentation",
                "SchemaConversionApplicationAttributes": {
                  "S3BucketPath": "s3://amzn-s3-demo-bucket",
                  "S3BucketRoleArn": "arn:aws:iam::111122223333:role/example-s3-access-role"
                }
              }
            }
          }
```

### `CreateReplicationConfig`

- Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You can also provide options to validate the configuration inputs before you start the replication.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateReplicationConfig`
- CLI: `aws dms create-replication-config`
- boto3: `create_replication_config` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateReplicationConfig`

Request (`CreateReplicationConfigMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigIdentifier` | string | yes |  | A unique identifier that you want to use to create a `ReplicationConfigArn` that is returned as part of the output from this action. You can then pass this output `ReplicationConfigArn` as the value of the `ReplicationConfigArn` option for other actions to identify both DMS Serverless replications and replication configurations that you want those actions to operate on. For some actions, you can also use either this unique identifier or a corresponding ARN in action filters to identify the specific replication and replication configuration to operate on. |
| `SourceEndpointArn` | string | yes |  | The Amazon Resource Name (ARN) of the source endpoint for this DMS Serverless replication configuration. |
| `TargetEndpointArn` | string | yes |  | The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration. |
| `ComputeConfig` | [ComputeConfig](shapes-1.md#computeconfig) | yes |  | Configuration parameters for provisioning an DMS Serverless replication. |
| `ReplicationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | yes |  | The type of DMS Serverless replication to provision using this replication configuration.<br>Possible values:<br>- `"full-load"`<br>- `"cdc"`<br>- `"full-load-and-cdc"` |
| `TableMappings` | string | yes |  | JSON table mappings for DMS Serverless replications that are provisioned using this replication configuration. For more information, see [Specifying table selection and transformations rules using JSON](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.CustomizingTasks.TableMapping.SelectionTransformation.html). |
| `ReplicationSettings` | string | no |  | Optional JSON settings for DMS Serverless replications that are provisioned using this replication configuration. For example, see [Change processing tuning settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.CustomizingTasks.TaskSettings.ChangeProcessingTuning.html). |
| `SupplementalSettings` | string | no |  | Optional JSON settings for specifying supplemental data. For more information, see [Specifying supplemental data for task settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.TaskData.html). |
| `ResourceIdentifier` | string | no |  | Optional unique value or name that you set for a given resource that can be used to construct an Amazon Resource Name (ARN) for that resource. For more information, see [Fine-grained access control using resource names and tags](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#CHAP_Security.FineGrainedAccess). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more optional tags associated with resources used by the DMS Serverless replication. For more information, see [Tagging resources in Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tagging.html). |

Response (`CreateReplicationConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationConfig` | [ReplicationConfig](shapes-2.md#replicationconfig) |  | Configuration parameters returned from the DMS Serverless replication after it is created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ReplicationSubnetGroupDoesNotCoverEnoughAZs`](shapes-2.md#replicationsubnetgroupdoesnotcoverenoughazs), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

### `CreateReplicationInstance`

- Creates the replication instance using the specified parameters.<br>DMS requires that your account have certain roles with appropriate permissions before you can create a replication instance. For information on the required roles, see [Creating the IAM Roles to Use With the CLI and DMS API](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#CHAP_Security.APIRole). For information on the required permissions, see [IAM Permissions Needed to Use DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#CHAP_Security.IAMPermissions).<br>Note:<br>If you don't specify a version when creating a replication instance, DMS will create the instance using the default engine version. For information about the default engine version, see [Release Notes](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReleaseNotes.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateReplicationInstance`
- CLI: `aws dms create-replication-instance`
- boto3: `create_replication_instance` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateReplicationInstance`, `iam:PassRole`

Request (`CreateReplicationInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceIdentifier` | string | yes |  | The replication instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain 1-63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `myrepinstance` |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) to be initially allocated for the replication instance. |
| `ReplicationInstanceClass` | string | yes | length 0..30 | The compute and memory capacity of the replication instance as defined for the specified replication instance class. For example to specify the instance class dms.c4.large, set this parameter to `"dms.c4.large"`.<br>For more information on the settings and capacities for the available replication instance classes, see [Choosing the right DMS replication instance](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.Types.html ); and, [Selecting the best size for a replication instance](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_BestPractices.SizingReplicationInstance.html). |
| `VpcSecurityGroupIds` | list<string> | no |  | Specifies the VPC security group to be used with the replication instance. The VPC security group must work with the VPC containing the replication instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone where the replication instance will be created. The default value is a random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region, for example: `us-east-1d`. |
| `ReplicationSubnetGroupIdentifier` | string | no |  | A subnet group to associate with the replication instance. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Default: A 30-minute window selected at random from an 8-hour block of time per Amazon Web Services Region, occurring on a random day of the week.<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `MultiAZ` | boolean | no |  | Specifies whether the replication instance is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the Multi-AZ parameter is set to `true`. |
| `EngineVersion` | string | no |  | The engine version number of the replication instance.<br>If an engine version number is not specified when a replication instance is created, the default is the latest engine version available. |
| `AutoMinorVersionUpgrade` | boolean | no |  | A value that indicates whether minor engine upgrades are applied automatically to the replication instance during the maintenance window. This parameter defaults to `true`.<br>Default: `true` |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the replication instance. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the data on the replication instance.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the replication instance. A value of `true` represents an instance with a public IP address. A value of `false` represents an instance with a private IP address. The default value is `true`. |
| `DnsNameServers` | string | no |  | A list of custom DNS name servers supported for the replication instance to access your on-premise source or target database. This list overrides the default name servers supported by the replication instance. You can specify a comma-separated list of internet addresses for up to four on-premise DNS name servers. For example: `"1.1.1.1,2.2.2.2,3.3.3.3,4.4.4.4"` |
| `ResourceIdentifier` | string | no |  | A friendly name for the resource identifier at the end of the `EndpointArn` response parameter that is returned in the created `Endpoint` object. The value for this parameter can have up to 31 characters. It can contain only ASCII letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter, such as `Example-App-ARN1`. For example, this value might result in the `EndpointArn` value `arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1`. If you don't specify a `ResourceIdentifier` value, DMS generates a default identifier value for the end of `EndpointArn`. |
| `NetworkType` | string | no |  | The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported. |
| `KerberosAuthenticationSettings` | [KerberosAuthenticationSettings](shapes-1.md#kerberosauthenticationsettings) | no |  | Specifies the settings required for kerberos authentication when creating the replication instance. |

Response (`CreateReplicationInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationInstance` | [ReplicationInstance](shapes-2.md#replicationinstance) |  | The replication instance that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InsufficientResourceCapacityFault`](shapes-1.md#insufficientresourcecapacityfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ReplicationSubnetGroupDoesNotCoverEnoughAZs`](shapes-2.md#replicationsubnetgroupdoesnotcoverenoughazs), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`StorageQuotaExceededFault`](shapes-2.md#storagequotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateReplicationInstance`, lines 4003-4077 of the model file, verbatim): Create replication instance

```json
          {
            "title": "Create replication instance",
            "documentation": "Creates the replication instance using the specified parameters.",
            "input": {
              "ReplicationInstanceIdentifier": "",
              "AllocatedStorage": 123,
              "ReplicationInstanceClass": "",
              "VpcSecurityGroupIds": [],
              "AvailabilityZone": "",
              "ReplicationSubnetGroupIdentifier": "",
              "PreferredMaintenanceWindow": "",
              "MultiAZ": true,
              "EngineVersion": "",
              "AutoMinorVersionUpgrade": true,
              "Tags": [
                {
                  "Key": "string",
                  "Value": "string"
                }
              ],
              "KmsKeyId": "",
              "PubliclyAccessible": true
            },
            "output": {
              "ReplicationInstance": {
                "PubliclyAccessible": true,
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "ReplicationInstanceClass": "dms.t2.micro",
                "ReplicationSubnetGroup": {
                  "ReplicationSubnetGroupDescription": "default",
                  "Subnets": [
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-f6dd91af",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1d"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-3605751d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1b"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-c2daefb5",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1c"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-85e90cb8",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1e"
                      }
                    }
                  ],
                  "VpcId": "vpc-6741a603",
                  "SubnetGroupStatus": "Complete",
                  "ReplicationSubnetGroupIdentifier": "default"
                },
                "AutoMinorVersionUpgrade": true,
                "ReplicationInstanceStatus": "creating",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
                "AllocatedStorage": 5,
                "EngineVersion": "1.5.0",
                "ReplicationInstanceIdentifier": "test-rep-1",
                "PreferredMaintenanceWindow": "sun:06:00-sun:14:00",
                "PendingModifiedValues": {}
              }
            }
          }
```

### `CreateReplicationSubnetGroup`

- Creates a replication subnet group given a list of the subnet IDs in a VPC.<br>The VPC needs to have at least one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will throw a `ReplicationSubnetGroupDoesNotCoverEnoughAZs` exception.<br>If a replication subnet group exists in your Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so, use the [DeleteReplicationSubnetGroup](https://docs.aws.amazon.com/en_us/dms/latest/APIReference/API_DeleteReplicationSubnetGroup.html) action. Optionally, choose Subnet groups in the DMS console, then choose your subnet group. Next, choose Delete from Actions.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateReplicationSubnetGroup`
- CLI: `aws dms create-replication-subnet-group`
- boto3: `create_replication_subnet_group` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateReplicationSubnetGroup`

Request (`CreateReplicationSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationSubnetGroupIdentifier` | string | yes |  | The name for the replication subnet group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 alphanumeric characters, periods, underscores, or hyphens. Must not be "default".<br>Example: `mySubnetgroup` |
| `ReplicationSubnetGroupDescription` | string | yes |  | The description for the subnet group.<br>Constraints: This parameter Must not contain non-printable control characters. |
| `SubnetIds` | list<string> | yes |  | Two or more subnet IDs to be assigned to the subnet group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the subnet group. |

Response (`CreateReplicationSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationSubnetGroup` | [ReplicationSubnetGroup](shapes-2.md#replicationsubnetgroup) |  | The replication subnet group that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ReplicationSubnetGroupDoesNotCoverEnoughAZs`](shapes-2.md#replicationsubnetgroupdoesnotcoverenoughazs), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateReplicationSubnetGroup`, lines 4240-4260 of the model file, verbatim): Create replication subnet group

```json
          {
            "title": "Create replication subnet group",
            "documentation": "Creates a replication subnet group given a list of the subnet IDs in a VPC.",
            "input": {
              "ReplicationSubnetGroupIdentifier": "us-west-2ab-vpc-215ds366",
              "ReplicationSubnetGroupDescription": "US West subnet group",
              "SubnetIds": [
                "subnet-e145356n",
                "subnet-58f79200"
              ],
              "Tags": [
                {
                  "Key": "Acount",
                  "Value": "145235"
                }
              ]
            },
            "output": {
              "ReplicationSubnetGroup": {}
            }
          }
```

### `CreateReplicationTask`

- Creates a replication task using the specified parameters.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.CreateReplicationTask`
- CLI: `aws dms create-replication-task`
- boto3: `create_replication_task` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:CreateReplicationTask`, `iam:PassRole`

Request (`CreateReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskIdentifier` | string | yes |  | An identifier for the replication task.<br>Constraints:<br>- Must contain 1-255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SourceEndpointArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies the source endpoint. |
| `TargetEndpointArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies the target endpoint. |
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of a replication instance. |
| `MigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | yes |  | The migration type. Valid values: `full-load` \| `cdc` \| `full-load-and-cdc` |
| `TableMappings` | string | yes |  | The table mappings for the task, in JSON format. For more information, see [Using Table Mapping to Specify Task Settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.CustomizingTasks.TableMapping.html) in the Database Migration Service User Guide. |
| `ReplicationTaskSettings` | string | no |  | Overall settings for the task, in JSON format. For more information, see [Specifying Task Settings for Database Migration Service Tasks](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.CustomizingTasks.TaskSettings.html) in the Database Migration Service User Guide. |
| `CdcStartTime` | timestamp | no |  | Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition to specify when you want a CDC operation to start. Specifying both values results in an error.<br>Timestamp Example: --cdc-start-time “2018-03-08T12:12:12” |
| `CdcStartPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or CdcStartTime to specify when you want a CDC operation to start. Specifying both values results in an error.<br>The value can be in date, checkpoint, or LSN/SCN format.<br>Date Example: --cdc-start-position “2018-03-08T12:12:12”<br>Checkpoint Example: --cdc-start-position "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#\*#0#93"<br>LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373”<br>Note:<br>When you use this task setting with a source PostgreSQL database, a logical replication slot should already be created and associated with the source endpoint. You can verify this by setting the `slotName` extra connection attribute to the name of this logical replication slot. For more information, see [Extra Connection Attributes When Using PostgreSQL as a Source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.PostgreSQL.html#CHAP_Source.PostgreSQL.ConnectionAttrib). |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time.<br>Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12”<br>Commit time example: --cdc-stop-position “commit_time:2018-02-09T12:12:12“ |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the replication task. |
| `TaskData` | string | no |  | Supplemental information that the task requires to migrate the data for certain source and target endpoints. For more information, see [Specifying Supplemental Data for Task Settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.TaskData.html) in the Database Migration Service User Guide. |
| `ResourceIdentifier` | string | no |  | A friendly name for the resource identifier at the end of the `EndpointArn` response parameter that is returned in the created `Endpoint` object. The value for this parameter can have up to 31 characters. It can contain only ASCII letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter, such as `Example-App-ARN1`. For example, this value might result in the `EndpointArn` value `arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1`. If you don't specify a `ResourceIdentifier` value, DMS generates a default identifier value for the end of `EndpointArn`. |

Response (`CreateReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The replication task that was created. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateReplicationTask`, lines 4346-4379 of the model file, verbatim): Create replication task

```json
          {
            "title": "Create replication task",
            "documentation": "Creates a replication task using the specified parameters.",
            "input": {
              "ReplicationTaskIdentifier": "task1",
              "SourceEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
              "TargetEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
              "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
              "MigrationType": "full-load",
              "TableMappings": "file://mappingfile.json",
              "ReplicationTaskSettings": "",
              "CdcStartTime": "2016-12-14T18:25:43Z",
              "Tags": [
                {
                  "Key": "Acount",
                  "Value": "24352226"
                }
              ]
            },
            "output": {
              "ReplicationTask": {
                "SourceEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
                "ReplicationTaskIdentifier": "task1",
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "TableMappings": "file://mappingfile.json",
                "Status": "creating",
                "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:task:OEAMB3NXSTZ6LFYZFEPPBBXPYM",
                "ReplicationTaskCreationDate": "2016-12-14T18:25:43Z",
                "MigrationType": "full-load",
                "TargetEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
                "ReplicationTaskSettings": "{\"TargetMetadata\":{\"TargetSchema\":\"\",\"SupportLobs\":true,\"FullLobMode\":true,\"LobChunkSize\":64,\"LimitedSizeLobMode\":false,\"LobMaxSize\":0},\"FullLoadSettings\":{\"FullLoadEnabled\":true,\"ApplyChangesEnabled\":false,\"TargetTablePrepMode\":\"DROP_AND_CREATE\",\"CreatePkAfterFullLoad\":false,\"StopTaskCachedChangesApplied\":false,\"StopTaskCachedChangesNotApplied\":false,\"ResumeEnabled\":false,\"ResumeMinTableSize\":100000,\"ResumeOnlyClusteredPKTables\":true,\"MaxFullLoadSubTasks\":8,\"TransactionConsistencyTimeout\":600,\"CommitRate\":10000},\"Logging\":{\"EnableLogging\":false}}"
              }
            }
          }
```

### `DeleteCertificate`

- Deletes the specified certificate.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteCertificate`
- CLI: `aws dms delete-certificate`
- boto3: `delete_certificate` (client `dms`)
- IAM actions: `dms:DeleteCertificate`

Request (`DeleteCertificateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes |  | The Amazon Resource Name (ARN) of the certificate. |

Response (`DeleteCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [Certificate](shapes-1.md#certificate) |  | The Secure Sockets Layer (SSL) certificate. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteCertificate`, lines 5160-5169 of the model file, verbatim): Delete Certificate

```json
          {
            "title": "Delete Certificate",
            "documentation": "Deletes the specified certificate.",
            "input": {
              "CertificateArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUSM457DE6XFJCJQ"
            },
            "output": {
              "Certificate": {}
            }
          }
```

### `DeleteConnection`

- Deletes the connection between a replication instance and an endpoint.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteConnection`
- CLI: `aws dms delete-connection`
- boto3: `delete_connection` (client `dms`)
- IAM actions: `dms:DeleteConnection`

Request (`DeleteConnectionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |

Response (`DeleteConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) |  | The connection that is being deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteConnection`, lines 5239-5249 of the model file, verbatim): Delete Connection

```json
          {
            "title": "Delete Connection",
            "documentation": "Deletes the connection between the replication instance and the endpoint.",
            "input": {
              "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
              "EndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:RAAR3R22XSH46S3PWLC3NJAWKM"
            },
            "output": {
              "Connection": {}
            }
          }
```

### `DeleteDataMigration`

- Deletes the specified data migration.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteDataMigration`
- CLI: `aws dms delete-data-migration`
- boto3: `delete_data_migration` (client `dms`)
- IAM actions: `dms:DeleteDataMigration`

Request (`DeleteDataMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationIdentifier` | string | yes |  | The identifier (name or ARN) of the data migration to delete. |

Response (`DeleteDataMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigration` | [DataMigration](shapes-2.md#datamigration) |  | The deleted data migration. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DeleteDataProvider`

- Deletes the specified data provider.<br>Required permissions: `dms:DeleteDataProvider`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>All migration projects associated with the data provider must be deleted or modified before you can delete the data provider.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteDataProvider`
- CLI: `aws dms delete-data-provider`
- boto3: `delete_data_provider` (client `dms`)
- IAM actions: `dms:DeleteDataProvider`

Request (`DeleteDataProviderMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProviderIdentifier` | string | yes |  | The identifier of the data provider to delete. |

Response (`DeleteDataProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataProvider` | [DataProvider](shapes-2.md#dataprovider) |  | The data provider that was deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteDataProvider`, lines 5368-5392 of the model file, verbatim): Delete a data provider

```json
          {
            "title": "Delete a data provider",
            "documentation": "The following example deletes a data provider identified by its ARN.",
            "input": {
              "DataProviderIdentifier": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
            },
            "output": {
              "DataProvider": {
                "DataProviderName": "example-data-provider",
                "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "DataProviderCreationTime": "2026-01-09T12:30:00.000000Z",
                "Description": "Example data provider for documentation",
                "Engine": "sqlserver",
                "Settings": {
                  "MicrosoftSqlServerSettings": {
                    "ServerName": "example-source-server.us-east-1.rds.amazonaws.com",
                    "Port": 1433,
                    "DatabaseName": "ExampleDatabase",
                    "SslMode": "verify-full",
                    "CertificateArn": "arn:aws:dms:us-east-1:111122223333:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                }
              }
            }
          }
```

### `DeleteEndpoint`

- Deletes the specified endpoint.<br>Note:<br>All tasks associated with the endpoint must be deleted before you can delete the endpoint.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteEndpoint`
- CLI: `aws dms delete-endpoint`
- boto3: `delete_endpoint` (client `dms`)
- IAM actions: `dms:DeleteEndpoint`

Request (`DeleteEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |

Response (`DeleteEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoint` | [Endpoint](shapes-2.md#endpoint) |  | The endpoint that was deleted. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteEndpoint`, lines 5444-5463 of the model file, verbatim): Delete Endpoint

```json
          {
            "title": "Delete Endpoint",
            "documentation": "Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete the endpoint.\n",
            "input": {
              "EndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:RAAR3R22XSH46S3PWLC3NJAWKM"
            },
            "output": {
              "Endpoint": {
                "Username": "username",
                "Status": "active",
                "EndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:RAAR3R22XSH46S3PWLC3NJAWKM",
                "ServerName": "mydb.cx1llnox7iyx.us-west-2.rds.amazonaws.com",
                "EndpointType": "source",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
                "EngineName": "mysql",
                "EndpointIdentifier": "test-endpoint-1",
                "Port": 3306
              }
            }
          }
```

### `DeleteEventSubscription`

- Deletes an DMS event subscription.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteEventSubscription`
- CLI: `aws dms delete-event-subscription`
- boto3: `delete_event_subscription` (client `dms`)
- IAM actions: `dms:DeleteEventSubscription`

Request (`DeleteEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the DMS event notification subscription to be deleted. |

Response (`DeleteEventSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  | The event subscription that was deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DeleteFleetAdvisorCollector`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Deletes the specified Fleet Advisor collector.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteFleetAdvisorCollector`
- CLI: `aws dms delete-fleet-advisor-collector`
- boto3: `delete_fleet_advisor_collector` (client `dms`)
- IAM actions: `dms:DeleteFleetAdvisorCollector`

Request (`DeleteCollectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectorReferencedId` | string | yes |  | The reference ID of the Fleet Advisor collector to delete. |

Response: none

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`CollectorNotFoundFault`](shapes-1.md#collectornotfoundfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DeleteFleetAdvisorDatabases`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Deletes the specified Fleet Advisor collector databases.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteFleetAdvisorDatabases`
- CLI: `aws dms delete-fleet-advisor-databases`
- boto3: `delete_fleet_advisor_databases` (client `dms`)
- IAM actions: `dms:DeleteFleetAdvisorDatabases`

Request (`DeleteFleetAdvisorDatabasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseIds` | list<string> | yes |  | The IDs of the Fleet Advisor collector databases to delete. |

Response (`DeleteFleetAdvisorDatabasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatabaseIds` | list<string> |  | The IDs of the databases that the operation deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidOperationFault`](shapes-1.md#invalidoperationfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DeleteInstanceProfile`

- Deletes the specified instance profile.<br>Required permissions: `dms:DeleteInstanceProfile`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>All migration projects associated with the instance profile must be deleted or modified before you can delete the instance profile.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteInstanceProfile`
- CLI: `aws dms delete-instance-profile`
- boto3: `delete_instance_profile` (client `dms`)
- IAM actions: `dms:DeleteInstanceProfile`

Request (`DeleteInstanceProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileIdentifier` | string | yes |  | The identifier of the instance profile to delete. |

Response (`DeleteInstanceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | The instance profile that was deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteInstanceProfile`, lines 5652-5673 of the model file, verbatim): Delete an instance profile

```json
          {
            "title": "Delete an instance profile",
            "documentation": "The following example deletes an instance profile identified by its ARN.",
            "input": {
              "InstanceProfileIdentifier": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS"
            },
            "output": {
              "InstanceProfile": {
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "KmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "PubliclyAccessible": false,
                "NetworkType": "IPV4",
                "InstanceProfileName": "example-instance-profile",
                "Description": "Example instance profile for documentation",
                "InstanceProfileCreationTime": "2026-01-09T12:30:00.000000Z",
                "SubnetGroupIdentifier": "example-replication-subnet-group",
                "VpcSecurityGroups": [
                  "sg-0123456789abcdef0"
                ]
              }
            }
          }
```

### `DeleteMigrationProject`

- Deletes the specified migration project.<br>Required permissions: `dms:DeleteMigrationProject`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>The migration project must be closed before you can delete it.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteMigrationProject`
- CLI: `aws dms delete-migration-project`
- boto3: `delete_migration_project` (client `dms`)
- IAM actions: `dms:DeleteMigrationProject`

Request (`DeleteMigrationProjectMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes |  | The name or Amazon Resource Name (ARN) of the migration project to delete. |

Response (`DeleteMigrationProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MigrationProject` | [MigrationProject](shapes-2.md#migrationproject) |  | The migration project that was deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteMigrationProject`, lines 5731-5768 of the model file, verbatim): Delete a migration project

```json
          {
            "title": "Delete a migration project",
            "documentation": "The following example deletes a migration project identified by its ARN.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
            },
            "output": {
              "MigrationProject": {
                "MigrationProjectName": "example-migration-project",
                "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "MigrationProjectCreationTime": "2026-01-09T12:30:00.000000Z",
                "SourceDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-source-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "TargetDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-target-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "InstanceProfileName": "example-instance-profile",
                "TransformationRules": "{\"rules\":[{\"rule-type\":\"transformation\",\"rule-id\":\"1\",\"rule-name\":\"1\",\"rule-target\":\"schema\",\"rule-action\":\"rename\",\"object-locator\":{\"schema-name\":\"ExampleSchema\"},\"value\":\"TargetSchema\"}]}",
                "Description": "Example migration project for documentation",
                "SchemaConversionApplicationAttributes": {
                  "S3BucketPath": "s3://amzn-s3-demo-bucket",
                  "S3BucketRoleArn": "arn:aws:iam::111122223333:role/example-s3-access-role"
                }
              }
            }
          }
```

### `DeleteReplicationConfig`

- Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications that use this configuration. You can't delete the configuration for an DMS Serverless replication that is ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteReplicationConfig`
- CLI: `aws dms delete-replication-config`
- boto3: `delete_replication_config` (client `dms`)
- IAM actions: `dms:DeleteReplicationConfig`

Request (`DeleteReplicationConfigMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The replication config to delete. |

Response (`DeleteReplicationConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationConfig` | [ReplicationConfig](shapes-2.md#replicationconfig) |  | Configuration parameters returned for the DMS Serverless replication after it is deleted. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DeleteReplicationInstance`

- Deletes the specified replication instance.<br>Note:<br>You must delete any migration tasks that are associated with the replication instance before you can delete it.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteReplicationInstance`
- CLI: `aws dms delete-replication-instance`
- boto3: `delete_replication_instance` (client `dms`)
- IAM actions: `dms:DeleteReplicationInstance`

Request (`DeleteReplicationInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance to be deleted. |

Response (`DeleteReplicationInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationInstance` | [ReplicationInstance](shapes-2.md#replicationinstance) |  | The replication instance that was deleted. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteReplicationInstance`, lines 5874-5931 of the model file, verbatim): Delete Replication Instance

```json
          {
            "title": "Delete Replication Instance",
            "documentation": "Deletes the specified replication instance. You must delete any migration tasks that are associated with the replication instance before you can delete it.\n\n",
            "input": {
              "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ"
            },
            "output": {
              "ReplicationInstance": {
                "PubliclyAccessible": true,
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "ReplicationInstanceClass": "dms.t2.micro",
                "ReplicationSubnetGroup": {
                  "ReplicationSubnetGroupDescription": "default",
                  "Subnets": [
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-f6dd91af",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1d"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-3605751d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1b"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-c2daefb5",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1c"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-85e90cb8",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1e"
                      }
                    }
                  ],
                  "VpcId": "vpc-6741a603",
                  "SubnetGroupStatus": "Complete",
                  "ReplicationSubnetGroupIdentifier": "default"
                },
                "AutoMinorVersionUpgrade": true,
                "ReplicationInstanceStatus": "creating",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
                "AllocatedStorage": 5,
                "EngineVersion": "1.5.0",
                "ReplicationInstanceIdentifier": "test-rep-1",
                "PreferredMaintenanceWindow": "sun:06:00-sun:14:00",
                "PendingModifiedValues": {}
              }
            }
          }
```

### `DeleteReplicationSubnetGroup`

- Deletes a subnet group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteReplicationSubnetGroup`
- CLI: `aws dms delete-replication-subnet-group`
- boto3: `delete_replication_subnet_group` (client `dms`)
- IAM actions: `dms:DeleteReplicationSubnetGroup`

Request (`DeleteReplicationSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationSubnetGroupIdentifier` | string | yes |  | The subnet group name of the replication instance. |

Response (`DeleteReplicationSubnetGroupResponse`):

(no members)

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteReplicationSubnetGroup`, lines 5988-5995 of the model file, verbatim): Delete Replication Subnet Group

```json
          {
            "title": "Delete Replication Subnet Group",
            "documentation": "Deletes a replication subnet group.",
            "input": {
              "ReplicationSubnetGroupIdentifier": "us-west-2ab-vpc-215ds366"
            },
            "output": {}
          }
```

### `DeleteReplicationTask`

- Deletes the specified replication task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteReplicationTask`
- CLI: `aws dms delete-replication-task`
- boto3: `delete_replication_task` (client `dms`)
- IAM actions: `dms:DeleteReplicationTask`

Request (`DeleteReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task to be deleted. |

Response (`DeleteReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The deleted replication task. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteReplicationTask`, lines 6042-6062 of the model file, verbatim): Delete Replication Task

```json
          {
            "title": "Delete Replication Task",
            "documentation": "Deletes the specified replication task.",
            "input": {
              "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ"
            },
            "output": {
              "ReplicationTask": {
                "SourceEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
                "ReplicationTaskIdentifier": "task1",
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "TableMappings": "file://mappingfile.json",
                "Status": "creating",
                "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:task:OEAMB3NXSTZ6LFYZFEPPBBXPYM",
                "ReplicationTaskCreationDate": "2016-12-14T18:25:43Z",
                "MigrationType": "full-load",
                "TargetEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
                "ReplicationTaskSettings": "{\"TargetMetadata\":{\"TargetSchema\":\"\",\"SupportLobs\":true,\"FullLobMode\":true,\"LobChunkSize\":64,\"LimitedSizeLobMode\":false,\"LobMaxSize\":0},\"FullLoadSettings\":{\"FullLoadEnabled\":true,\"ApplyChangesEnabled\":false,\"TargetTablePrepMode\":\"DROP_AND_CREATE\",\"CreatePkAfterFullLoad\":false,\"StopTaskCachedChangesApplied\":false,\"StopTaskCachedChangesNotApplied\":false,\"ResumeEnabled\":false,\"ResumeMinTableSize\":100000,\"ResumeOnlyClusteredPKTables\":true,\"MaxFullLoadSubTasks\":8,\"TransactionConsistencyTimeout\":600,\"CommitRate\":10000},\"Logging\":{\"EnableLogging\":false}}"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `BatchStartRecommendations` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `CreateFleetAdvisorCollector` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DeleteFleetAdvisorCollector` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DeleteFleetAdvisorDatabases` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dms/2016-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
