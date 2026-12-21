---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service data types (database-migration-service) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `database-migration-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json#L12061-L12072 (shape `FailedDependencyFault`, lines 12061-12072 of the model file, verbatim):

```json
    "com.amazonaws.databasemigrationservice#FailedDependencyFault": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.databasemigrationservice#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A dependency threw an exception.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AccessDeniedFault

- Kind: structure (error, client)
- DMS was denied access to the endpoint. Check that the role is correctly configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountQuota

- Kind: structure
- Describes a quota for an Amazon Web Services account, for example the number of replication instances allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountQuotaName` | string | no |  | The name of the DMS quota for this Amazon Web Services account. |
| `Used` | long | no | model default `0` | The amount currently used toward the quota maximum. |
| `Max` | long | no | model default `0` | The maximum allowed value for the quota. |

### AssessmentReportType

- Kind: enum

| Value | Description |
|---|---|
| `pdf` |  |
| `csv` |  |

### AuthMechanismValue

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `mongodb_cr` |  |
| `scram_sha_1` |  |

### AuthTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `no` |  |
| `password` |  |

### AvailabilityZone

- Kind: structure
- The name of an Availability Zone for use during database migration. `AvailabilityZone` is an optional parameter to the [`CreateReplicationInstance`](https://docs.aws.amazon.com/dms/latest/APIReference/API_CreateReplicationInstance.html) operation, and it’s value relates to the Amazon Web Services Region of an endpoint. For example, the availability zone of an endpoint in the us-east-1 region might be us-east-1a, us-east-1b, us-east-1c, or us-east-1d.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Availability Zone. |

### BatchStartRecommendationsErrorEntry

- Kind: structure
- Provides information about the errors that occurred during the analysis of the source database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | no |  | The identifier of the source database. |
| `Message` | string | no |  | The information about the error. |
| `Code` | string | no |  | The code of an error that occurred during the analysis of the source database. |

### CannedAclForObjectsValue

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `authenticated-read` |  |
| `aws-exec-read` |  |
| `bucket-owner-read` |  |
| `bucket-owner-full-control` |  |

### Certificate

- Kind: structure
- The SSL certificate that can be used to encrypt connections between the endpoints and the replication instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | A customer-assigned name for the certificate. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens. |
| `CertificateCreationDate` | timestamp | no |  | The date that the certificate was created. |
| `CertificatePem` | string | no |  | The contents of a `.pem` file, which contains an X.509 certificate. |
| `CertificateWallet` | blob | no |  | The location of an imported Oracle Wallet certificate for use with SSL. Example: `filebase64("${path.root}/rds-ca-2019-root.sso")` |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the certificate. |
| `CertificateOwner` | string | no |  | The owner of the certificate. |
| `ValidFromDate` | timestamp | no |  | The beginning date that the certificate is valid. |
| `ValidToDate` | timestamp | no |  | The final date that the certificate is valid. |
| `SigningAlgorithm` | string | no |  | The signing algorithm for the certificate. |
| `KeyLength` | integer | no |  | The key length of the cryptographic algorithm being used. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the certificate.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |

### CharLengthSemantics

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `char` |  |
| `byte` |  |

### CollectorHealthCheck

- Kind: structure
- Describes the last Fleet Advisor collector health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectorStatus` | [CollectorStatus](shapes-1.md#collectorstatus) | no |  | The status of the Fleet Advisor collector. |
| `LocalCollectorS3Access` | boolean | no |  | Whether the local collector can access its Amazon S3 bucket. |
| `WebCollectorS3Access` | boolean | no |  | Whether the web collector can access its Amazon S3 bucket. |
| `WebCollectorGrantedRoleBasedAccess` | boolean | no |  | Whether the role that you provided when creating the Fleet Advisor collector has sufficient permissions to access the Fleet Advisor web collector. |

### CollectorNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified collector doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CollectorShortInfoResponse

- Kind: structure
- Briefly describes a Fleet Advisor collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectorReferencedId` | string | no |  | The reference ID of the Fleet Advisor collector. |
| `CollectorName` | string | no |  | The name of the Fleet Advisor collector. |

### CollectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNREGISTERED` |  |
| `ACTIVE` |  |

### CompressionTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `gzip` |  |

### ComputeConfig

- Kind: structure
- Configuration parameters for provisioning an DMS Serverless replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone where the DMS Serverless replication using this configuration will run. The default value is a random, system-chosen Availability Zone in the configuration's Amazon Web Services Region, for example, `"us-west-2"`. You can't set this parameter if the `MultiAZ` parameter is set to `true`. |
| `DnsNameServers` | string | no |  | A list of custom DNS name servers supported for the DMS Serverless replication to access your source or target database. This list overrides the default name servers supported by the DMS Serverless replication. You can specify a comma-separated list of internet addresses for up to four DNS name servers. For example: `"1.1.1.1,2.2.2.2,3.3.3.3,4.4.4.4"` |
| `KmsKeyId` | string | no |  | An Key Management Service (KMS) key Amazon Resource Name (ARN) that is used to encrypt the data during DMS Serverless replication.<br>If you don't specify a value for the `KmsKeyId` parameter, DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `MaxCapacityUnits` | integer | no |  | Specifies the maximum value of the DMS capacity units (DCUs) for which a given DMS Serverless replication can be provisioned. A single DCU is 2GB of RAM, with 1 DCU as the minimum value allowed. The list of valid DCU values includes 1, 2, 4, 8, 16, 32, 64, 128, 192, 256, and 384. So, the maximum value that you can specify for DMS Serverless is 384. The `MaxCapacityUnits` parameter is the only DCU parameter you are required to specify. |
| `MinCapacityUnits` | integer | no |  | Specifies the minimum value of the DMS capacity units (DCUs) for which a given DMS Serverless replication can be provisioned. A single DCU is 2GB of RAM, with 1 DCU as the minimum value allowed. The list of valid DCU values includes 1, 2, 4, 8, 16, 32, 64, 128, 192, 256, and 384. So, the minimum DCU value that you can specify for DMS Serverless is 1. If you don't set this value, DMS sets this parameter to the minimum DCU value allowed, 1. If there is no current source activity, DMS scales down your replication until it reaches the value specified in `MinCapacityUnits`. |
| `MultiAZ` | boolean | no |  | Specifies whether the DMS Serverless replication is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the `MultiAZ` parameter is set to `true`. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur for the DMS Serverless replication, in Universal Coordinated Time (UTC). The format is `ddd:hh24:mi-ddd:hh24:mi`.<br>The default is a 30-minute window selected at random from an 8-hour block of time per Amazon Web Services Region. This maintenance occurs on a random day of the week. Valid values for days of the week include `Mon`, `Tue`, `Wed`, `Thu`, `Fri`, `Sat`, and `Sun`.<br>Constraints include a minimum 30-minute window. |
| `ReplicationSubnetGroupId` | string | no |  | Specifies a subnet group identifier to associate with the DMS Serverless replication. |
| `VpcSecurityGroupIds` | list<string> | no |  | Specifies the virtual private cloud (VPC) security group to use with the DMS Serverless replication. The VPC security group must work with the VPC containing the replication. |

### Connection

- Kind: structure
- Status of the connection between an endpoint and a replication instance, including Amazon Resource Names (ARNs) and the last error message issued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | no |  | The ARN of the replication instance. |
| `EndpointArn` | string | no |  | The ARN string that uniquely identifies the endpoint. |
| `Status` | string | no |  | The connection status. This parameter can return one of the following values:<br>- `"successful"`<br>- `"testing"`<br>- `"failed"`<br>- `"deleting"` |
| `LastFailureMessage` | string | no |  | The error message when the connection last failed. |
| `EndpointIdentifier` | string | no |  | The identifier of the endpoint. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens. |
| `ReplicationInstanceIdentifier` | string | no |  | The replication instance identifier. This parameter is stored as a lowercase string. |

### DataFormatValue

- Kind: enum

| Value | Description |
|---|---|
| `csv` |  |
| `parquet` |  |

### DataMigrationSettings

- Kind: structure
- Options for configuring a data migration, including whether to enable CloudWatch logs, and the selection rules to use to include or exclude database objects from the migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfJobs` | integer | no |  | The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load them to the target. |
| `CloudwatchLogsEnabled` | boolean | no |  | Whether to enable CloudWatch logging for the data migration. |
| `SelectionRules` | string | no | sensitive | A JSON-formatted string that defines what objects to include and exclude from the migration. |

### DataMigrationStatistics

- Kind: structure
- Information about the data migration run, including start and stop time, latency, and migration progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TablesLoaded` | integer | no | model default `0` | The number of tables loaded in the current data migration run. |
| `ElapsedTimeMillis` | long | no | model default `0` | The elapsed duration of the data migration run. |
| `TablesLoading` | integer | no | model default `0` | The data migration's table loading progress. |
| `FullLoadPercentage` | integer | no | model default `0` | The data migration's progress in the full-load migration phase. |
| `CDCLatency` | integer | no | model default `0` | The current latency of the change data capture (CDC) operation. |
| `TablesQueued` | integer | no | model default `0` | The number of tables that are waiting for processing. |
| `TablesErrored` | integer | no | model default `0` | The number of tables that DMS failed to process. |
| `StartTime` | timestamp | no |  | The time when the migration started. |
| `StopTime` | timestamp | no |  | The time when the migration stopped or failed. |

### DataProviderDescriptor

- Kind: structure
- Information about a data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretsManagerSecretId` | string | no |  | The identifier of the Amazon Web Services Secrets Manager Secret used to store access credentials for the data provider. |
| `SecretsManagerAccessRoleArn` | string | no |  | The ARN of the role used to access Amazon Web Services Secrets Manager. |
| `DataProviderName` | string | no |  | The user-friendly name of the data provider. |
| `DataProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the data provider. |

### DataProviderDescriptorDefinition

- Kind: structure
- Information about a data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProviderIdentifier` | string | yes |  | The name or Amazon Resource Name (ARN) of the data provider. |
| `SecretsManagerSecretId` | string | no |  | The identifier of the Amazon Web Services Secrets Manager Secret used to store access credentials for the data provider. |
| `SecretsManagerAccessRoleArn` | string | no |  | The ARN of the role used to access Amazon Web Services Secrets Manager. |

### DatabaseInstanceSoftwareDetailsResponse

- Kind: structure
- Describes an inventory database instance for a Fleet Advisor collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The database engine of a database in a Fleet Advisor collector inventory, for example `Microsoft SQL Server`. |
| `EngineVersion` | string | no |  | The database engine version of a database in a Fleet Advisor collector inventory, for example `2019`. |
| `EngineEdition` | string | no |  | The database engine edition of a database in a Fleet Advisor collector inventory, for example `Express`. |
| `ServicePack` | string | no |  | The service pack level of the database. |
| `SupportLevel` | string | no |  | The support level of the database, for example `Mainstream support`. |
| `OsArchitecture` | integer | no |  | The operating system architecture of the database. |
| `Tooltip` | string | no |  | Information about the database engine software, for example `Mainstream support ends on November 14th, 2024`. |

### DatabaseMode

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `babelfish` |  |

### DatabaseShortInfoResponse

- Kind: structure
- Describes a database in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | no |  | The ID of a database in a Fleet Advisor collector inventory. |
| `DatabaseName` | string | no |  | The name of a database in a Fleet Advisor collector inventory. |
| `DatabaseIpAddress` | string | no |  | The IP address of a database in a Fleet Advisor collector inventory. |
| `DatabaseEngine` | string | no |  | The database engine of a database in a Fleet Advisor collector inventory, for example `PostgreSQL`. |

### DatePartitionDelimiterValue

- Kind: enum

| Value | Description |
|---|---|
| `SLASH` |  |
| `UNDERSCORE` |  |
| `DASH` |  |
| `NONE` |  |

### DatePartitionSequenceValue

- Kind: enum

| Value | Description |
|---|---|
| `YYYYMMDD` |  |
| `YYYYMMDDHH` |  |
| `YYYYMM` |  |
| `MMYYYYDD` |  |
| `DDMMYYYY` |  |

### DefaultErrorDetails

- Kind: structure
- Provides error information about a schema conversion operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |

### DmsSslModeValue

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `require` |  |
| `verify-ca` |  |
| `verify-full` |  |

### DmsTransferSettings

- Kind: structure
- The settings in JSON format for the DMS Transfer type source endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) used by the service access IAM role. The role must allow the `iam:PassRole` action. |
| `BucketName` | string | no |  | The name of the S3 bucket to use. |

### DocDbDataProviderSettings

- Kind: structure
- Provides information that defines a DocumentDB data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the source DocumentDB server. |
| `Port` | integer | no |  | The port value for the DocumentDB data provider. |
| `DatabaseName` | string | no |  | The database name on the DocumentDB data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the DocumentDB data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |

### DocDbSettings

- Kind: structure
- Provides information that defines a DocumentDB endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no |  | The user name you use to access the DocumentDB source endpoint. |
| `Password` | string | no | sensitive | The password for the user account you use to access the DocumentDB source endpoint. |
| `ServerName` | string | no |  | The name of the server on the DocumentDB source endpoint. |
| `Port` | integer | no |  | The port value for the DocumentDB source endpoint. |
| `DatabaseName` | string | no |  | The database name on the DocumentDB source endpoint. |
| `NestingLevel` | [NestingLevelValue](shapes-1.md#nestinglevelvalue) | no |  | Specifies either document or table mode.<br>Default value is `"none"`. Specify `"none"` to use document mode. Specify `"one"` to use table mode. |
| `ExtractDocId` | boolean | no |  | Specifies whether the document ID is added to the target table. Use this setting when `NestingLevel` is set to `"none"`.<br>Set `ExtractDocId` to `true` when using [multi-document transactions](https://www.mongodb.com/docs/manual/reference/method/Session.startTransaction/#mongodb-method-Session.startTransaction) with CDC.<br>Default value is `false`. |
| `DocsToInvestigate` | integer | no |  | Indicates the number of documents to preview to determine the document organization. Use this setting when `NestingLevel` is set to `"one"`.<br>Must be a positive value greater than `0`. Default value is `1000`. |
| `KmsKeyId` | string | no |  | The KMS key identifier that is used to encrypt the content on the replication instance. If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the DocumentDB endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the DocumentDB endpoint connection details. |
| `UseUpdateLookUp` | boolean | no |  | If `true`, DMS retrieves the entire document from the DocumentDB source during migration. This may cause a migration failure if the server response exceeds bandwidth limits. To fetch only updates and deletes during migration, set this parameter to `false`. |
| `ReplicateShardCollections` | boolean | no |  | If `true`, DMS replicates data to shard collections. DMS only uses this setting if the target endpoint is a DocumentDB elastic cluster.<br>When this setting is `true`, note the following:<br>- You must set `TargetTablePrepMode` to `nothing`.<br>- DMS automatically sets `useUpdateLookup` to `false`. |

### DynamoDbSettings

- Kind: structure
- Provides the Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role used to define an Amazon DynamoDB target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAccessRoleArn` | string | yes |  | The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the `iam:PassRole` action. |

### ElasticsearchSettings

- Kind: structure
- Provides information that defines an OpenSearch endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAccessRoleArn` | string | yes |  | The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the `iam:PassRole` action. |
| `EndpointUri` | string | yes |  | The endpoint for the OpenSearch cluster. DMS uses HTTPS if a transport protocol (http/https) is not specified. |
| `FullLoadErrorPercentage` | integer | no |  | The maximum percentage of records that can fail to be written before a full load operation stops.<br>To avoid early failure, this counter is only effective after 1000 records are transferred. OpenSearch also has the concept of error monitoring during the last 10 minutes of an Observation Window. If transfer of all records fail in the last 10 minutes, the full load operation stops. |
| `ErrorRetryDuration` | integer | no |  | The maximum number of seconds for which DMS retries failed API requests to the OpenSearch cluster. |
| `UseNewMappingType` | boolean | no |  | Set this option to `true` for DMS to migrate documentation using the documentation type `_doc`. OpenSearch and an Elasticsearch cluster only support the \_doc documentation type in versions 7. x and later. The default value is `false`. |

### EncodingTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `plain` |  |
| `plain-dictionary` |  |
| `rle-dictionary` |  |

### EncryptionModeValue

- Kind: enum

| Value | Description |
|---|---|
| `sse-s3` |  |
| `sse-kms` |  |

### EndpointSetting

- Kind: structure
- Endpoint settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name that you want to give the endpoint settings. |
| `Type` | [EndpointSettingTypeValue](shapes-1.md#endpointsettingtypevalue) | no |  | The type of endpoint. Valid values are `source` and `target`. |
| `EnumValues` | list<string> | no |  | Enumerated values to use for this endpoint. |
| `Sensitive` | boolean | no |  | A value that marks this endpoint setting as sensitive. |
| `Units` | string | no |  | The unit of measure for this endpoint setting. |
| `Applicability` | string | no |  | The relevance or validity of an endpoint setting for an engine name and its endpoint type. |
| `IntValueMin` | integer | no |  | The minimum value of an endpoint setting that is of type `int`. |
| `IntValueMax` | integer | no |  | The maximum value of an endpoint setting that is of type `int`. |
| `DefaultValue` | string | no |  | The default value of the endpoint setting if no value is specified using `CreateEndpoint` or `ModifyEndpoint`. |

### EndpointSettingTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `boolean` |  |
| `integer` |  |
| `enum` |  |

### EngineVersion

- Kind: structure
- Provides information about a replication instance version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no |  | The version number of the replication instance. |
| `Lifecycle` | string | no |  | The lifecycle status of the replication instance version. Valid values are `DEPRECATED`, `DEFAULT_VERSION`, and `ACTIVE`. |
| `ReleaseStatus` | [ReleaseStatusValues](shapes-1.md#releasestatusvalues) | no |  | The release status of the replication instance version. |
| `LaunchDate` | timestamp | no |  | The date when the replication instance version became publicly available. |
| `AutoUpgradeDate` | timestamp | no |  | The date when the replication instance will be automatically upgraded. This setting only applies if the `auto-minor-version` setting is enabled. |
| `DeprecationDate` | timestamp | no |  | The date when the replication instance version will be deprecated and can no longer be requested. |
| `ForceUpgradeDate` | timestamp | no |  | The date when the replication instance will have a version upgrade forced. |
| `AvailableUpgrades` | list<string> | no |  | The list of valid replication instance versions that you can upgrade to. |

### ErrorDetails

- Kind: union
- Provides error information about a project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultErrorDetails` | [DefaultErrorDetails](shapes-1.md#defaulterrordetails) | no |  | Error information about a project. |

### EventCategoryGroup

- Kind: structure
- Lists categories of events subscribed to, and generated by, the applicable DMS resource type. This data type appears in response to the [`DescribeEventCategories`](https://docs.aws.amazon.com/dms/latest/APIReference/API_EventCategoryGroup.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The type of DMS resource that generates events.<br>Valid values: replication-instance \| replication-server \| security-group \| replication-task |
| `EventCategories` | list<string> | no |  | A list of event categories from a source type that you've chosen. |

### EventSubscription

- Kind: structure
- Describes an event notification subscription created by the `CreateEventSubscription` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerAwsId` | string | no |  | The Amazon Web Services customer account associated with the DMS event notification subscription. |
| `CustSubscriptionId` | string | no |  | The DMS event notification subscription Id. |
| `SnsTopicArn` | string | no |  | The topic ARN of the DMS event notification subscription. |
| `Status` | string | no |  | The status of the DMS event notification subscription.<br>Constraints:<br>Can be one of the following: creating \| modifying \| deleting \| active \| no-permission \| topic-not-exist<br>The status "no-permission" indicates that DMS no longer has permission to post to the SNS topic. The status "topic-not-exist" indicates that the topic was deleted after the subscription was created. |
| `SubscriptionCreationTime` | string | no |  | The time the DMS event notification subscription was created. |
| `SourceType` | string | no |  | The type of DMS resource that generates events.<br>Valid values: replication-instance \| replication-server \| security-group \| replication-task |
| `SourceIdsList` | list<string> | no |  | A list of source Ids for the event subscription. |
| `EventCategoriesList` | list<string> | no |  | A lists of event categories. |
| `Enabled` | boolean | no | model default `false` | Boolean value that indicates if the event subscription is enabled. |

### ExportMetadataModelAssessmentResultEntry

- Kind: structure
- Provides information about an exported metadata model assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ObjectKey` | string | no |  | The object key for the object containing the exported metadata model assessment. |
| `ObjectURL` | string | no |  | The URL for the object containing the exported metadata model assessment. |

### ExportSqlDetails

- Kind: structure
- The Amazon S3 location of the ZIP archive that contains the exported data definition language (DDL) scripts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ObjectKey` | string | no |  | The Amazon S3 URI of the object that contains the ZIP archive with exported DDL scripts. |
| `ObjectURL` | string | no |  | The URL of the Amazon S3 object that contains the ZIP archive with exported DDL scripts. |

### FailedDependencyFault

- Kind: structure (error, client)
- A dependency threw an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Filter

- Kind: structure
- Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the filter as specified for a `Describe*` or similar operation. |
| `Values` | list<string> | yes |  | The filter value, which can specify one or more values used to narrow the returned results. |

### FleetAdvisorLsaAnalysisResponse

- Kind: structure
- Describes a large-scale assessment (LSA) analysis run by a Fleet Advisor collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LsaAnalysisId` | string | no |  | The ID of an LSA analysis run by a Fleet Advisor collector. |
| `Status` | string | no |  | The status of an LSA analysis run by a Fleet Advisor collector. |

### FleetAdvisorSchemaObjectResponse

- Kind: structure
- Describes a schema object in a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | string | no |  | The ID of a schema object in a Fleet Advisor collector inventory. |
| `ObjectType` | string | no |  | The type of the schema object, as reported by the database engine. Examples include the following:<br>- `function`<br>- `trigger`<br>- `SYSTEM_TABLE`<br>- `QUEUE` |
| `NumberOfObjects` | long | no |  | The number of objects in a schema object in a Fleet Advisor collector inventory. |
| `CodeLineCount` | long | no |  | The number of lines of code in a schema object in a Fleet Advisor collector inventory. |
| `CodeSize` | long | no |  | The size level of the code in a schema object in a Fleet Advisor collector inventory. |

### IBMDb2Settings

- Kind: structure
- Provides information that defines an IBM Db2 LUW endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | Database name for the endpoint. |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. The default value is 50000. |
| `ServerName` | string | no |  | Fully qualified domain name of the endpoint. |
| `SetDataCaptureChanges` | boolean | no |  | Enables ongoing replication (CDC) as a BOOLEAN value. The default is true. |
| `CurrentLsn` | string | no |  | For ongoing replication (CDC), use CurrentLSN to specify a log sequence number (LSN) where you want the replication to start. |
| `MaxKBytesPerRead` | integer | no |  | Maximum number of bytes per read, as a NUMBER value. The default is 64 KB. |
| `Username` | string | no |  | Endpoint connection user name. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the Db2 LUW endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the Db2 LUW endpoint connection details. |
| `LoadTimeout` | integer | no |  | The amount of time (in milliseconds) before DMS times out operations performed by DMS on the Db2 target. The default value is 1200 (20 minutes). |
| `WriteBufferSize` | integer | no |  | The size (in KB) of the in-memory file write buffer used when generating .csv files on the local disk on the DMS replication instance. The default value is 1024 (1 MB). |
| `MaxFileSize` | integer | no |  | Specifies the maximum size (in KB) of .csv files used to transfer data to Db2 LUW. |
| `KeepCsvFiles` | boolean | no |  | If true, DMS saves any .csv files to the Db2 LUW target that were used to replicate data. DMS uses these files for analysis and troubleshooting.<br>The default value is false. |

### IbmDb2LuwDataProviderSettings

- Kind: structure
- Provides information about an IBM DB2 LUW data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the DB2 LUW server. |
| `Port` | integer | no |  | The port value for the DB2 LUW data provider. |
| `DatabaseName` | string | no |  | The database name on the DB2 LUW data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the DB2 LUW data provider. The default value is `none`. Valid Values: `none` and `verify-ca`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `EncryptionAlgorithm` | integer | no |  | The encryption algorithm used for securing the connection to the IBM DB2 LUW database server. You can provide an integer value corresponding to a specific encryption algorithm, or leave this parameter empty to use the default behavior. |
| `SecurityMechanism` | integer | no |  | The security mechanism used for authenticating the connection to the IBM DB2 LUW database server. You can provide an integer value corresponding to a specific security mechanism, or leave this parameter empty to use the default behavior. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### IbmDb2zOsDataProviderSettings

- Kind: structure
- Provides information about an IBM DB2 for z/OS data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the DB2 for z/OS server. |
| `Port` | integer | no |  | The port value for the DB2 for z/OS data provider. |
| `DatabaseName` | string | no |  | The database name on the DB2 for z/OS data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the DB2 for z/OS data provider. The default value is `none`. Valid Values: `none` and `verify-ca`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### InstanceProfile

- Kind: structure
- Provides information that defines an instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the instance profile. |
| `AvailabilityZone` | string | no |  | The Availability Zone where the instance profile runs. |
| `KmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance profile.<br>If you don't specify a value for the `KmsKeyArn` parameter, then DMS uses an Amazon Web Services owned encryption key to encrypt your resources. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the instance profile. A value of `true` represents an instance profile with a public IP address. A value of `false` represents an instance profile with a private IP address. The default value is `true`. |
| `NetworkType` | string | no |  | Specifies the network type for the instance profile. A value of `IPV4` represents an instance profile with IPv4 network type and only supports IPv4 addressing. A value of `IPV6` represents an instance profile with IPv6 network type and only supports IPv6 addressing. A value of `DUAL` represents an instance profile with dual network type that supports IPv4 and IPv6 addressing. |
| `InstanceProfileName` | string | no |  | The user-friendly name for the instance profile. |
| `Description` | string | no |  | A description of the instance profile. Descriptions can have up to 31 characters. A description can contain only ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter. |
| `InstanceProfileCreationTime` | timestamp | no |  | The time the instance profile was created. |
| `SubnetGroupIdentifier` | string | no |  | The identifier of the subnet group that is associated with the instance profile. |
| `VpcSecurityGroups` | list<string> | no |  | The VPC security groups that are used with the instance profile. The VPC security group must work with the VPC containing the instance profile. |

### InsufficientResourceCapacityFault

- Kind: structure (error, client)
- There are not enough resources allocated to the database migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCertificateFault

- Kind: structure (error, client)
- The certificate was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidOperationFault

- Kind: structure (error, client)
- The action or operation requested isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidResourceStateFault

- Kind: structure (error, client)
- The resource is in a state that prevents it from being used for database migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client)
- The subnet provided isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InventoryData

- Kind: structure
- Describes a Fleet Advisor collector inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfDatabases` | integer | no |  | The number of databases in the Fleet Advisor collector inventory. |
| `NumberOfSchemas` | integer | no |  | The number of schemas in the Fleet Advisor collector inventory. |

### KMSAccessDeniedFault

- Kind: structure (error, client)
- The ciphertext references a key that doesn't exist or that the DMS account doesn't have access to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSDisabledFault

- Kind: structure (error, client)
- The specified KMS key isn't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSFault

- Kind: structure (error, client)
- An Key Management Service (KMS) error is preventing access to KMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInvalidStateFault

- Kind: structure (error, client)
- The state of the specified KMS resource isn't valid for this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSKeyNotAccessibleFault

- Kind: structure (error, client)
- DMS cannot access the KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSNotFoundFault

- Kind: structure (error, client)
- The specified KMS entity or resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSThrottlingFault

- Kind: structure (error, client)
- This request triggered KMS request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KafkaSaslMechanism

- Kind: enum

| Value | Description |
|---|---|
| `scram-sha-512` |  |
| `plain` |  |

### KafkaSecurityProtocol

- Kind: enum

| Value | Description |
|---|---|
| `plaintext` |  |
| `ssl-authentication` |  |
| `ssl-encryption` |  |
| `sasl-ssl` |  |

### KafkaSettings

- Kind: structure
- Provides information that describes an Apache Kafka endpoint. This information includes the output format of records applied to the endpoint and details of transaction and control table data information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Broker` | string | no |  | A comma-separated list of one or more broker locations in your Kafka cluster that host your Kafka instance. Specify each broker location in the form `broker-hostname-or-ip:port`. For example, `"ec2-12-345-678-901.compute-1.amazonaws.com:2345"`. For more information and examples of specifying a list of broker locations, see [Using Apache Kafka as a target for Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kafka.html) in the Database Migration Service User Guide. |
| `Topic` | string | no |  | The topic to which you migrate the data. If you don't specify a topic, DMS specifies `"kafka-default-topic"` as the migration topic. |
| `MessageFormat` | [MessageFormatValue](shapes-1.md#messageformatvalue) | no |  | The output format for the records created on the endpoint. The message format is `JSON` (default) or `JSON_UNFORMATTED` (a single line with no tab). |
| `IncludeTransactionDetails` | boolean | no |  | Provides detailed transaction information from the source database. This information includes a commit timestamp, a log position, and values for `transaction_id`, previous `transaction_id`, and `transaction_record_id` (the record offset within a transaction). The default is `false`. |
| `IncludePartitionValue` | boolean | no |  | Shows the partition value within the Kafka message output unless the partition type is `schema-table-type`. The default is `false`. |
| `PartitionIncludeSchemaTable` | boolean | no |  | Prefixes schema and table names to partition values, when the partition type is `primary-key-type`. Doing this increases data distribution among Kafka partitions. For example, suppose that a SysBench schema has thousands of tables and each table has only limited range for a primary key. In this case, the same primary key is sent from thousands of tables to the same partition, which causes throttling. The default is `false`. |
| `IncludeTableAlterOperations` | boolean | no |  | Includes any data definition language (DDL) operations that change the table in the control data, such as `rename-table`, `drop-table`, `add-column`, `drop-column`, and `rename-column`. The default is `false`. |
| `IncludeControlDetails` | boolean | no |  | Shows detailed control information for table definition, column definition, and table and column changes in the Kafka message output. The default is `false`. |
| `MessageMaxBytes` | integer | no |  | The maximum size in bytes for records created on the endpoint The default is 1,000,000. |
| `IncludeNullAndEmpty` | boolean | no |  | Include NULL and empty columns for records migrated to the endpoint. The default is `false`. |
| `SecurityProtocol` | [KafkaSecurityProtocol](shapes-1.md#kafkasecurityprotocol) | no |  | Set secure connection to a Kafka target endpoint using Transport Layer Security (TLS). Options include `ssl-encryption`, `ssl-authentication`, and `sasl-ssl`. `sasl-ssl` requires `SaslUsername` and `SaslPassword`. |
| `SslClientCertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the client certificate used to securely connect to a Kafka target endpoint. |
| `SslClientKeyArn` | string | no |  | The Amazon Resource Name (ARN) for the client private key used to securely connect to a Kafka target endpoint. |
| `SslClientKeyPassword` | string | no | sensitive | The password for the client private key used to securely connect to a Kafka target endpoint. |
| `SslCaCertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the private certificate authority (CA) cert that DMS uses to securely connect to your Kafka target endpoint. |
| `SaslUsername` | string | no |  | The secure user name you created when you first set up your MSK cluster to validate a client identity and make an encrypted connection between server and client using SASL-SSL authentication. |
| `SaslPassword` | string | no | sensitive | The secure password you created when you first set up your MSK cluster to validate a client identity and make an encrypted connection between server and client using SASL-SSL authentication. |
| `NoHexPrefix` | boolean | no |  | Set this optional parameter to `true` to avoid adding a '0x' prefix to raw data in hexadecimal format. For example, by default, DMS adds a '0x' prefix to the LOB column type in hexadecimal format moving from an Oracle source to a Kafka target. Use the `NoHexPrefix` endpoint setting to enable migration of RAW data type columns without adding the '0x' prefix. |
| `SaslMechanism` | [KafkaSaslMechanism](shapes-1.md#kafkasaslmechanism) | no |  | For SASL/SSL authentication, DMS supports the `SCRAM-SHA-512` mechanism by default. DMS versions 3.5.0 and later also support the `PLAIN` mechanism. To use the `PLAIN` mechanism, set this parameter to `PLAIN.` |
| `SslEndpointIdentificationAlgorithm` | [KafkaSslEndpointIdentificationAlgorithm](shapes-1.md#kafkasslendpointidentificationalgorithm) | no |  | Sets hostname verification for the certificate. This setting is supported in DMS version 3.5.1 and later. |
| `UseLargeIntegerValue` | boolean | no |  | Specifies using the large integer value with Kafka. |

### KafkaSslEndpointIdentificationAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `https` |  |

### KerberosAuthenticationSettings

- Kind: structure
- Specifies the settings required for kerberos authentication when creating the replication instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyCacheSecretId` | string | no |  | Specifies the ID of the secret that stores the key cache file required for kerberos authentication. |
| `KeyCacheSecretIamArn` | string | no |  | Specifies the Amazon Resource Name (ARN) of the IAM role that grants Amazon Web Services DMS access to the secret containing key cache file for the kerberos authentication. |
| `Krb5FileContents` | string | no |  | Specifies the contents of krb5 configuration file required for kerberos authentication. |

### KinesisSettings

- Kind: structure
- Provides information that describes an Amazon Kinesis Data Stream endpoint. This information includes the output format of records applied to the endpoint and details of transaction and control table data information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | no |  | The Amazon Resource Name (ARN) for the Amazon Kinesis Data Streams endpoint. |
| `MessageFormat` | [MessageFormatValue](shapes-1.md#messageformatvalue) | no |  | The output format for the records created on the endpoint. The message format is `JSON` (default) or `JSON_UNFORMATTED` (a single line with no tab). |
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that DMS uses to write to the Kinesis data stream. The role must allow the `iam:PassRole` action. |
| `IncludeTransactionDetails` | boolean | no |  | Provides detailed transaction information from the source database. This information includes a commit timestamp, a log position, and values for `transaction_id`, previous `transaction_id`, and `transaction_record_id` (the record offset within a transaction). The default is `false`. |
| `IncludePartitionValue` | boolean | no |  | Shows the partition value within the Kinesis message output, unless the partition type is `schema-table-type`. The default is `false`. |
| `PartitionIncludeSchemaTable` | boolean | no |  | Prefixes schema and table names to partition values, when the partition type is `primary-key-type`. Doing this increases data distribution among Kinesis shards. For example, suppose that a SysBench schema has thousands of tables and each table has only limited range for a primary key. In this case, the same primary key is sent from thousands of tables to the same shard, which causes throttling. The default is `false`. |
| `IncludeTableAlterOperations` | boolean | no |  | Includes any data definition language (DDL) operations that change the table in the control data, such as `rename-table`, `drop-table`, `add-column`, `drop-column`, and `rename-column`. The default is `false`. |
| `IncludeControlDetails` | boolean | no |  | Shows detailed control information for table definition, column definition, and table and column changes in the Kinesis message output. The default is `false`. |
| `IncludeNullAndEmpty` | boolean | no |  | Include NULL and empty columns for records migrated to the endpoint. The default is `false`. |
| `NoHexPrefix` | boolean | no |  | Set this optional parameter to `true` to avoid adding a '0x' prefix to raw data in hexadecimal format. For example, by default, DMS adds a '0x' prefix to the LOB column type in hexadecimal format moving from an Oracle source to an Amazon Kinesis target. Use the `NoHexPrefix` endpoint setting to enable migration of RAW data type columns without adding the '0x' prefix. |
| `UseLargeIntegerValue` | boolean | no |  | Specifies using the large integer value with Kinesis. |

### LakehouseSettings

- Kind: structure
- Provides information that defines a Lakehouse endpoint. This endpoint type is used for zero-ETL integrations with Lakehouse data warehouses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the Lakehouse resource that serves as the target for this endpoint. |

### Limitation

- Kind: structure
- Provides information about the limitations of target Amazon Web Services engines.<br>Your source database might include features that the target Amazon Web Services engine doesn't support. Fleet Advisor lists these features as limitations. You should consider these limitations during database migration. For each limitation, Fleet Advisor recommends an action that you can take to address or avoid this limitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | no |  | The identifier of the source database. |
| `EngineName` | string | no |  | The name of the target engine that Fleet Advisor should use in the target engine recommendation. Valid values include `"rds-aurora-mysql"`, `"rds-aurora-postgresql"`, `"rds-mysql"`, `"rds-oracle"`, `"rds-sql-server"`, and `"rds-postgresql"`. |
| `Name` | string | no |  | The name of the limitation. Describes unsupported database features, migration action items, and other limitations. |
| `Description` | string | no |  | A description of the limitation. Provides additional information about the limitation, and includes recommended actions that you can take to address or avoid this limitation. |
| `Impact` | string | no |  | The impact of the limitation. You can use this parameter to prioritize limitations that you want to address. Valid values include `"Blocker"`, `"High"`, `"Medium"`, and `"Low"`. |
| `Type` | string | no |  | The type of the limitation, such as action required, upgrade required, and limited feature. |

### LongVarcharMappingType

- Kind: enum

| Value | Description |
|---|---|
| `wstring` |  |
| `clob` |  |
| `nclob` |  |

### MariaDbDataProviderSettings

- Kind: structure
- Provides information that defines a MariaDB data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the MariaDB server. |
| `Port` | integer | no |  | The port value for the MariaDB data provider |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the MariaDB data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### MessageFormatValue

- Kind: enum

| Value | Description |
|---|---|
| `json` |  |
| `json-unformatted` |  |

### MetadataModelReference

- Kind: structure
- A reference to a metadata model, including its name and selection rules for location identification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataModelName` | string | no |  | The name of the metadata model. |
| `SelectionRules` | string | no |  | A JSON string that identifies this metadata model in the metadata tree. For the selection rule format, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- You can pass this value as the `SelectionRules` parameter to any operation that accepts selection rules, such as `DescribeMetadataModel`, `StartMetadataModelConversion`, and others. |

### MicrosoftSqlServerDataProviderSettings

- Kind: structure
- Provides information that defines a Microsoft SQL Server data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the Microsoft SQL Server server. |
| `Port` | integer | no |  | The port value for the Microsoft SQL Server data provider. |
| `DatabaseName` | string | no |  | The database name on the Microsoft SQL Server data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the Microsoft SQL Server data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### MigrationTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `full-load` |  |
| `cdc` |  |
| `full-load-and-cdc` |  |

### MongoDbDataProviderSettings

- Kind: structure
- Provides information that defines a MongoDB data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the MongoDB server. |
| `Port` | integer | no |  | The port value for the MongoDB data provider. |
| `DatabaseName` | string | no |  | The database name on the MongoDB data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the MongoDB data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `AuthType` | [AuthTypeValue](shapes-1.md#authtypevalue) | no |  | The authentication type for the database connection. Valid values are PASSWORD or NO. |
| `AuthSource` | string | no |  | The MongoDB database name. This setting isn't used when `AuthType` is set to `"no"`.<br>The default is `"admin"`. |
| `AuthMechanism` | [AuthMechanismValue](shapes-1.md#authmechanismvalue) | no |  | The authentication method for connecting to the data provider. Valid values are DEFAULT, MONGODB_CR, or SCRAM_SHA_1. |

### MongoDbSettings

- Kind: structure
- Provides information that defines a MongoDB endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no |  | The user name you use to access the MongoDB source endpoint. |
| `Password` | string | no | sensitive | The password for the user account you use to access the MongoDB source endpoint. |
| `ServerName` | string | no |  | The name of the server on the MongoDB source endpoint. For MongoDB Atlas, provide the server name for any of the servers in the replication set. |
| `Port` | integer | no |  | The port value for the MongoDB source endpoint. |
| `DatabaseName` | string | no |  | The database name on the MongoDB source endpoint. |
| `AuthType` | [AuthTypeValue](shapes-1.md#authtypevalue) | no |  | The authentication type you use to access the MongoDB source endpoint.<br>When when set to `"no"`, user name and password parameters are not used and can be empty. |
| `AuthMechanism` | [AuthMechanismValue](shapes-1.md#authmechanismvalue) | no |  | The authentication mechanism you use to access the MongoDB source endpoint.<br>For the default value, in MongoDB version 2.x, `"default"` is `"mongodb_cr"`. For MongoDB version 3.x or later, `"default"` is `"scram_sha_1"`. This setting isn't used when `AuthType` is set to `"no"`. |
| `NestingLevel` | [NestingLevelValue](shapes-1.md#nestinglevelvalue) | no |  | Specifies either document or table mode.<br>Default value is `"none"`. Specify `"none"` to use document mode. Specify `"one"` to use table mode. |
| `ExtractDocId` | string | no |  | Specifies whether the document ID is added to the target table. Use this setting when `NestingLevel` is set to `"none"`.<br>Set `ExtractDocId` to `"true"` when using [multi-document transactions](https://www.mongodb.com/docs/manual/reference/method/Session.startTransaction/#mongodb-method-Session.startTransaction) with CDC.<br>Default value is `"false"`. |
| `DocsToInvestigate` | string | no |  | Indicates the number of documents to preview to determine the document organization. Use this setting when `NestingLevel` is set to `"one"`.<br>Must be a positive value greater than `0`. Default value is `1000`. |
| `AuthSource` | string | no |  | The MongoDB database name. This setting isn't used when `AuthType` is set to `"no"`.<br>The default is `"admin"`. |
| `KmsKeyId` | string | no |  | The KMS key identifier that is used to encrypt the content on the replication instance. If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the MongoDB endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the MongoDB endpoint connection details. |
| `UseUpdateLookUp` | boolean | no |  | If `true`, DMS retrieves the entire document from the MongoDB source during migration. This may cause a migration failure if the server response exceeds bandwidth limits. To fetch only updates and deletes during migration, set this parameter to `false`. |
| `ReplicateShardCollections` | boolean | no |  | If `true`, DMS replicates data to shard collections. DMS only uses this setting if the target endpoint is a DocumentDB elastic cluster.<br>When this setting is `true`, note the following:<br>- You must set `TargetTablePrepMode` to `nothing`.<br>- DMS automatically sets `useUpdateLookup` to `false`. |

### MySQLAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `iam` |  |

### MySqlDataProviderSettings

- Kind: structure
- Provides information that defines a MySQL data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the MySQL server. |
| `Port` | integer | no |  | The port value for the MySQL data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the MySQL data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### NeptuneSettings

- Kind: structure
- Provides information that defines an Amazon Neptune endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the service role that you created for the Neptune target endpoint. The role must allow the `iam:PassRole` action. For more information, see [Creating an IAM Service Role for Accessing Amazon Neptune as a Target](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Neptune.html#CHAP_Target.Neptune.ServiceRole) in the Database Migration Service User Guide. |
| `S3BucketName` | string | yes |  | The name of the Amazon S3 bucket where DMS can temporarily store migrated graph data in .csv files before bulk-loading it to the Neptune target database. DMS maps the SQL source data to graph data before storing it in these .csv files. |
| `S3BucketFolder` | string | yes |  | A folder path where you want DMS to store migrated graph data in the S3 bucket specified by `S3BucketName` |
| `ErrorRetryDuration` | integer | no |  | The number of milliseconds for DMS to wait to retry a bulk-load of migrated graph data to the Neptune target database before raising an error. The default is 250. |
| `MaxFileSize` | integer | no |  | The maximum size in kilobytes of migrated graph data stored in a .csv file before DMS bulk-loads the data to the Neptune target database. The default is 1,048,576 KB. If the bulk load is successful, DMS clears the bucket, ready to store the next batch of migrated graph data. |
| `MaxRetryCount` | integer | no |  | The number of times for DMS to retry a bulk load of migrated graph data to the Neptune target database before raising an error. The default is 5. |
| `IamAuthEnabled` | boolean | no |  | If you want Identity and Access Management (IAM) authorization enabled for this endpoint, set this parameter to `true`. Then attach the appropriate IAM policy document to your service role specified by `ServiceAccessRoleArn`. The default is `false`. |

### NestingLevelValue

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `one` |  |

### OracleAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `kerberos` |  |

### OracleDataProviderSettings

- Kind: structure
- Provides information that defines an Oracle data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the Oracle server. |
| `Port` | integer | no |  | The port value for the Oracle data provider. |
| `DatabaseName` | string | no |  | The database name on the Oracle data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the Oracle data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `AsmServer` | string | no |  | The address of your Oracle Automatic Storage Management (ASM) server. You can set this value from the `asm_server` value. You set `asm_server` as part of the extra connection attribute string to access an Oracle server with Binary Reader that uses ASM. For more information, see [Configuration for change data capture (CDC) on an Oracle source database](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC.Configuration). |
| `SecretsManagerOracleAsmSecretId` | string | no |  | The identifier of the secret in Secrets Manager that contains the Oracle ASM connection details.<br>Required only if your data provider uses the Oracle ASM server. |
| `SecretsManagerOracleAsmAccessRoleArn` | string | no |  | The ARN of the IAM role that provides access to the secret in Secrets Manager that contains the Oracle ASM connection details. |
| `SecretsManagerSecurityDbEncryptionSecretId` | string | no |  | The identifier of the secret in Secrets Manager that contains the transparent data encryption (TDE) password. DMS requires this password to access Oracle redo logs encrypted by TDE using Binary Reader. |
| `SecretsManagerSecurityDbEncryptionAccessRoleArn` | string | no |  | The ARN of the IAM role that provides access to the secret in Secrets Manager that contains the TDE password. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### OracleSettings

- Kind: structure
- Provides information that defines an Oracle endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddSupplementalLogging` | boolean | no |  | Set this attribute to set up table-level supplemental logging for the Oracle database. This attribute enables PRIMARY KEY supplemental logging on all tables selected for a migration task.<br>If you use this option, you still need to enable database-level supplemental logging. |
| `ArchivedLogDestId` | integer | no |  | Specifies the ID of the destination for the archived redo logs. This value should be the same as a number in the dest_id column of the v$archived_log view. If you work with an additional redo log destination, use the `AdditionalArchivedLogDestId` option to specify the additional destination ID. Doing this improves performance by ensuring that the correct logs are accessed from the outset. |
| `AdditionalArchivedLogDestId` | integer | no |  | Set this attribute with `ArchivedLogDestId` in a primary/ standby setup. This attribute is useful in the case of a switchover. In this case, DMS needs to know which destination to get archive redo logs from to read changes. This need arises because the previous primary instance is now a standby instance after switchover.<br>Although DMS supports the use of the Oracle `RESETLOGS` option to open the database, never use `RESETLOGS` unless necessary. For additional information about `RESETLOGS`, see [RMAN Data Repair Concepts](https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/rman-data-repair-concepts.html#GUID-1805CCF7-4AF2-482D-B65A-998192F89C2B) in the Oracle Database Backup and Recovery User's Guide. |
| `ExtraArchivedLogDestIds` | list<integer> | no |  | Specifies the IDs of one more destinations for one or more archived redo logs. These IDs are the values of the `dest_id` column in the `v$archived_log` view. Use this setting with the `archivedLogDestId` extra connection attribute in a primary-to-single setup or a primary-to-multiple-standby setup.<br>This setting is useful in a switchover when you use an Oracle Data Guard database as a source. In this case, DMS needs information about what destination to get archive redo logs from to read changes. DMS needs this because after the switchover the previous primary is a standby instance. For example, in a primary-to-single standby setup you might apply the following settings.<br>`archivedLogDestId=1; ExtraArchivedLogDestIds=[2]`<br>In a primary-to-multiple-standby setup, you might apply the following settings.<br>`archivedLogDestId=1; ExtraArchivedLogDestIds=[2,3,4]`<br>Although DMS supports the use of the Oracle `RESETLOGS` option to open the database, never use `RESETLOGS` unless it's necessary. For more information about `RESETLOGS`, see [RMAN Data Repair Concepts](https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/rman-data-repair-concepts.html#GUID-1805CCF7-4AF2-482D-B65A-998192F89C2B) in the Oracle Database Backup and Recovery User's Guide. |
| `AllowSelectNestedTables` | boolean | no |  | Set this attribute to `true` to enable replication of Oracle tables containing columns that are nested tables or defined types. |
| `ParallelAsmReadThreads` | integer | no |  | Set this attribute to change the number of threads that DMS configures to perform a change data capture (CDC) load using Oracle Automatic Storage Management (ASM). You can specify an integer value between 2 (the default) and 8 (the maximum). Use this attribute together with the `readAheadBlocks` attribute. |
| `ReadAheadBlocks` | integer | no |  | Set this attribute to change the number of read-ahead blocks that DMS configures to perform a change data capture (CDC) load using Oracle Automatic Storage Management (ASM). You can specify an integer value between 1000 (the default) and 200,000 (the maximum). |
| `AccessAlternateDirectly` | boolean | no |  | Set this attribute to `false` in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle as the source. This tells the DMS instance to not access redo logs through any specified path prefix replacement using direct file access. |
| `UseAlternateFolderForOnline` | boolean | no |  | Set this attribute to `true` in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle as the source. This tells the DMS instance to use any specified prefix replacement to access all online redo logs. |
| `OraclePathPrefix` | string | no |  | Set this string attribute to the required value in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle as the source. This value specifies the default Oracle root used to access the redo logs. |
| `UsePathPrefix` | string | no |  | Set this string attribute to the required value in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle as the source. This value specifies the path prefix used to replace the default Oracle root to access the redo logs. |
| `ReplacePathPrefix` | boolean | no |  | Set this attribute to true in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle as the source. This setting tells DMS instance to replace the default Oracle root with the specified `usePathPrefix` setting to access the redo logs. |
| `EnableHomogenousTablespace` | boolean | no |  | Set this attribute to enable homogenous tablespace replication and create existing tables or indexes under the same tablespace on the target. |
| `DirectPathNoLog` | boolean | no |  | When set to `true`, this attribute helps to increase the commit rate on the Oracle target database by writing directly to tables and not writing a trail to database logs. |
| `ArchivedLogsOnly` | boolean | no |  | When this field is set to `True`, DMS only accesses the archived redo logs. If the archived redo logs are stored on Automatic Storage Management (ASM) only, the DMS user account needs to be granted ASM privileges. |
| `AsmPassword` | string | no | sensitive | For an Oracle source endpoint, your Oracle Automatic Storage Management (ASM) password. You can set this value from the `asm_user_password` value. You set this value as part of the comma-separated value that you set to the `Password` request parameter when you create the endpoint to access transaction logs using Binary Reader. For more information, see [Configuration for change data capture (CDC) on an Oracle source database](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC.Configuration). |
| `AsmServer` | string | no |  | For an Oracle source endpoint, your ASM server address. You can set this value from the `asm_server` value. You set `asm_server` as part of the extra connection attribute string to access an Oracle server with Binary Reader that uses ASM. For more information, see [Configuration for change data capture (CDC) on an Oracle source database](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC.Configuration). |
| `AsmUser` | string | no |  | For an Oracle source endpoint, your ASM user name. You can set this value from the `asm_user` value. You set `asm_user` as part of the extra connection attribute string to access an Oracle server with Binary Reader that uses ASM. For more information, see [Configuration for change data capture (CDC) on an Oracle source database](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC.Configuration). |
| `CharLengthSemantics` | [CharLengthSemantics](shapes-1.md#charlengthsemantics) | no |  | Specifies whether the length of a character column is in bytes or in characters. To indicate that the character column length is in characters, set this attribute to `CHAR`. Otherwise, the character column length is in bytes.<br>Example: `charLengthSemantics=CHAR;` |
| `DatabaseName` | string | no |  | Database name for the endpoint. |
| `DirectPathParallelLoad` | boolean | no |  | When set to `true`, this attribute specifies a parallel load when `useDirectPathFullLoad` is set to `Y`. This attribute also only applies when you use the DMS parallel load feature. Note that the target table cannot have any constraints or indexes. |
| `FailTasksOnLobTruncation` | boolean | no |  | When set to `true`, this attribute causes a task to fail if the actual size of an LOB column is greater than the specified `LobMaxSize`.<br>If a task is set to limited LOB mode and this option is set to `true`, the task fails instead of truncating the LOB data. |
| `NumberDatatypeScale` | integer | no |  | Specifies the number scale. You can select a scale up to 38, or you can select FLOAT. By default, the NUMBER data type is converted to precision 38, scale 10.<br>Example: `numberDataTypeScale=12` |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. |
| `ReadTableSpaceName` | boolean | no |  | When set to `true`, this attribute supports tablespace replication. |
| `RetryInterval` | integer | no |  | Specifies the number of seconds that the system waits before resending a query.<br>Example: `retryInterval=6;` |
| `SecurityDbEncryption` | string | no | sensitive | For an Oracle source endpoint, the transparent data encryption (TDE) password required by DMS to access Oracle redo logs encrypted by TDE using Binary Reader. It is also the `TDE_Password` part of the comma-separated value you set to the `Password` request parameter when you create the endpoint. The `SecurityDbEncryption` setting is related to this `SecurityDbEncryptionName` setting. For more information, see [Supported encryption methods for using Oracle as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.Encryption) in the Database Migration Service User Guide. |
| `SecurityDbEncryptionName` | string | no |  | For an Oracle source endpoint, the name of a key used for the transparent data encryption (TDE) of the columns and tablespaces in an Oracle source database that is encrypted using TDE. The key value is the value of the `SecurityDbEncryption` setting. For more information on setting the key name value of `SecurityDbEncryptionName`, see the information and example for setting the `securityDbEncryptionName` extra connection attribute in [Supported encryption methods for using Oracle as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.Encryption) in the Database Migration Service User Guide. |
| `ServerName` | string | no |  | Fully qualified domain name of the endpoint.<br>For an Amazon RDS Oracle instance, this is the output of [DescribeDBInstances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html), in the `[Endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_Endpoint.html).Address` field. |
| `SpatialDataOptionToGeoJsonFunctionName` | string | no |  | Use this attribute to convert `SDO_GEOMETRY` to `GEOJSON` format. By default, DMS calls the `SDO2GEOJSON` custom function if present and accessible. Or you can create your own custom function that mimics the operation of `SDOGEOJSON` and set `SpatialDataOptionToGeoJsonFunctionName` to call it instead. |
| `StandbyDelayTime` | integer | no |  | Use this attribute to specify a time in minutes for the delay in standby sync. If the source is an Oracle Active Data Guard standby database, use this attribute to specify the time lag between primary and standby databases.<br>In DMS, you can create an Oracle CDC task that uses an Active Data Guard standby instance as a source for replicating ongoing changes. Doing this eliminates the need to connect to an active database that might be in production. |
| `Username` | string | no |  | Endpoint connection user name. |
| `UseBFile` | boolean | no |  | Set this attribute to True to capture change data using the Binary Reader utility. Set `UseLogminerReader` to False to set this attribute to True. To use Binary Reader with Amazon RDS for Oracle as the source, you set additional attributes. For more information about using this setting with Oracle Automatic Storage Management (ASM), see [Using Oracle LogMiner or DMS Binary Reader for CDC](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC). |
| `UseDirectPathFullLoad` | boolean | no |  | Set this attribute to True to have DMS use a direct path full load. Specify this value to use the direct path protocol in the Oracle Call Interface (OCI). By using this OCI protocol, you can bulk-load Oracle target tables during a full load. |
| `UseLogminerReader` | boolean | no |  | Set this attribute to True to capture change data using the Oracle LogMiner utility (the default). Set this attribute to False if you want to access the redo logs as a binary file. When you set `UseLogminerReader` to False, also set `UseBfile` to True. For more information on this setting and using Oracle ASM, see [Using Oracle LogMiner or DMS Binary Reader for CDC](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.CDC) in the DMS User Guide. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the Oracle endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the Oracle endpoint connection details. |
| `SecretsManagerOracleAsmAccessRoleArn` | string | no |  | Required only if your Oracle endpoint uses Automatic Storage Management (ASM). The full ARN of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the `SecretsManagerOracleAsmSecret`. This `SecretsManagerOracleAsmSecret` has the secret value that allows access to the Oracle ASM of the endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerOracleAsmSecretId`. Or you can specify clear-text values for `AsmUser`, `AsmPassword`, and `AsmServerName`. You can't specify both. For more information on creating this `SecretsManagerOracleAsmSecret` and the `SecretsManagerOracleAsmAccessRoleArn` and `SecretsManagerOracleAsmSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerOracleAsmSecretId` | string | no |  | Required only if your Oracle endpoint uses Automatic Storage Management (ASM). The full ARN, partial ARN, or friendly name of the `SecretsManagerOracleAsmSecret` that contains the Oracle ASM connection details for the Oracle endpoint. |
| `TrimSpaceInChar` | boolean | no |  | Use the `TrimSpaceInChar` source endpoint setting to trim data on CHAR and NCHAR data types during migration. The default value is `true`. |
| `ConvertTimestampWithZoneToUTC` | boolean | no |  | When true, converts timestamps with the `timezone` datatype to their UTC value. |
| `OpenTransactionWindow` | integer | no |  | The timeframe in minutes to check for open transactions for a CDC-only task.<br>You can specify an integer value between 0 (the default) and 240 (the maximum).<br>Note:<br>This parameter is only valid in DMS version 3.5.0 and later. |
| `AuthenticationMethod` | [OracleAuthenticationMethod](shapes-1.md#oracleauthenticationmethod) | no |  | Specifies the authentication method to be used with Oracle. |

### OrderableReplicationInstance

- Kind: structure
- In response to the `DescribeOrderableReplicationInstances` operation, this object describes an available replication instance. This description includes the replication instance's type, engine version, and allocated storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineVersion` | string | no |  | The version of the replication engine. |
| `ReplicationInstanceClass` | string | no | length 0..30 | The compute and memory capacity of the replication instance as defined for the specified replication instance class. For example to specify the instance class dms.c4.large, set this parameter to `"dms.c4.large"`.<br>For more information on the settings and capacities for the available replication instance classes, see [Selecting the right DMS replication instance for your migration](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html#CHAP_ReplicationInstance.InDepth). |
| `StorageType` | string | no |  | The type of storage used by the replication instance. |
| `MinAllocatedStorage` | integer | no | model default `0` | The minimum amount of storage (in gigabytes) that can be allocated for the replication instance. |
| `MaxAllocatedStorage` | integer | no | model default `0` | The minimum amount of storage (in gigabytes) that can be allocated for the replication instance. |
| `DefaultAllocatedStorage` | integer | no | model default `0` | The default amount of storage (in gigabytes) that is allocated for the replication instance. |
| `IncludedAllocatedStorage` | integer | no | model default `0` | The amount of storage (in gigabytes) that is allocated for the replication instance. |
| `AvailabilityZones` | list<string> | no |  | List of Availability Zones for this replication instance. |
| `ReleaseStatus` | [ReleaseStatusValues](shapes-1.md#releasestatusvalues) | no |  | The value returned when the specified `EngineVersion` of the replication instance is in Beta or test mode. This indicates some features might not work as expected.<br>Note:<br>DMS supports the `ReleaseStatus` parameter in versions 3.1.4 and later. |

### OriginTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE` |  |
| `TARGET` |  |

### ParquetVersionValue

- Kind: enum

| Value | Description |
|---|---|
| `parquet-1-0` |  |
| `parquet-2-0` |  |

### PendingMaintenanceAction

- Kind: structure
- Describes a maintenance action pending for an DMS resource, including when and how it will be applied. This data type is a response element to the `DescribePendingMaintenanceActions` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no |  | The type of pending maintenance action that is available for the resource. |
| `AutoAppliedAfterDate` | timestamp | no |  | The date of the maintenance window when the action is to be applied. The maintenance action is applied to the resource during its first maintenance window after this date. If this date is specified, any `next-maintenance` opt-in requests are ignored. |
| `ForcedApplyDate` | timestamp | no |  | The date when the maintenance action will be automatically applied. The maintenance action is applied to the resource on this date regardless of the maintenance window for the resource. If this date is specified, any `immediate` opt-in requests are ignored. |
| `OptInStatus` | string | no |  | The type of opt-in request that has been received for the resource. |
| `CurrentApplyDate` | timestamp | no |  | The effective date when the pending maintenance action will be applied to the resource. This date takes into account opt-in requests received from the `ApplyPendingMaintenanceAction` API operation, and also the `AutoAppliedAfterDate` and `ForcedApplyDate` parameter values. This value is blank if an opt-in request has not been received and nothing has been specified for `AutoAppliedAfterDate` or `ForcedApplyDate`. |
| `Description` | string | no |  | A description providing more detail about the maintenance action. |

### PluginNameValue

- Kind: enum

| Value | Description |
|---|---|
| `no-preference` |  |
| `test-decoding` |  |
| `pglogical` |  |

### PostgreSQLAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `iam` |  |

### PostgreSQLSettings

- Kind: structure
- Provides information that defines a PostgreSQL endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AfterConnectScript` | string | no |  | For use with change data capture (CDC) only, this attribute has DMS bypass foreign keys and user triggers to reduce the time it takes to bulk load data.<br>Example: `afterConnectScript=SET session_replication_role='replica'` |
| `CaptureDdls` | boolean | no |  | To capture DDL events, DMS creates various artifacts in the PostgreSQL database when the task starts. You can later remove these artifacts.<br>The default value is `true`.<br>If this value is set to `N`, you don't have to create tables or triggers on the source database. |
| `MaxFileSize` | integer | no |  | Specifies the maximum size (in KB) of any .csv file used to transfer data to PostgreSQL.<br>The default value is 32,768 KB (32 MB).<br>Example: `maxFileSize=512` |
| `DatabaseName` | string | no |  | Database name for the endpoint. |
| `DdlArtifactsSchema` | string | no |  | The schema in which the operational DDL database artifacts are created.<br>The default value is `public`.<br>Example: `ddlArtifactsSchema=xyzddlschema;` |
| `ExecuteTimeout` | integer | no |  | Sets the client statement timeout for the PostgreSQL instance, in seconds. The default value is 60 seconds.<br>Example: `executeTimeout=100;` |
| `FailTasksOnLobTruncation` | boolean | no |  | When set to `true`, this value causes a task to fail if the actual size of a LOB column is greater than the specified `LobMaxSize`.<br>The default value is `false`.<br>If task is set to Limited LOB mode and this option is set to true, the task fails instead of truncating the LOB data. |
| `HeartbeatEnable` | boolean | no |  | The write-ahead log (WAL) heartbeat feature mimics a dummy transaction. By doing this, it prevents idle logical replication slots from holding onto old WAL logs, which can result in storage full situations on the source. This heartbeat keeps `restart_lsn` moving and prevents storage full scenarios.<br>The default value is `false`. |
| `HeartbeatSchema` | string | no |  | Sets the schema in which the heartbeat artifacts are created.<br>The default value is `public`. |
| `HeartbeatFrequency` | integer | no |  | Sets the WAL heartbeat frequency (in minutes).<br>The default value is 5 minutes. |
| `Password` | string | no | sensitive | Endpoint connection password. |
| `Port` | integer | no |  | Endpoint TCP port. The default is 5432. |
| `ServerName` | string | no |  | The host name of the endpoint database.<br>For an Amazon RDS PostgreSQL instance, this is the output of [DescribeDBInstances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html), in the `[Endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_Endpoint.html).Address` field.<br>For an Aurora PostgreSQL instance, this is the output of [DescribeDBClusters](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBClusters.html), in the `Endpoint` field. |
| `Username` | string | no |  | Endpoint connection user name. |
| `SlotName` | string | no |  | Sets the name of a previously created logical replication slot for a change data capture (CDC) load of the PostgreSQL source instance.<br>When used with the `CdcStartPosition` request parameter for the DMS API , this attribute also makes it possible to use native CDC start points. DMS verifies that the specified logical replication slot exists before starting the CDC load task. It also verifies that the task was created with a valid setting of `CdcStartPosition`. If the specified slot doesn't exist or the task doesn't have a valid `CdcStartPosition` setting, DMS raises an error.<br>For more information about setting the `CdcStartPosition` request parameter, see [Determining a CDC native start point](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Task.CDC.html#CHAP_Task.CDC.StartPoint.Native) in the Database Migration Service User Guide. For more information about using `CdcStartPosition`, see [CreateReplicationTask](https://docs.aws.amazon.com/dms/latest/APIReference/API_CreateReplicationTask.html), [StartReplicationTask](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartReplicationTask.html), and [ModifyReplicationTask](https://docs.aws.amazon.com/dms/latest/APIReference/API_ModifyReplicationTask.html). |
| `PluginName` | [PluginNameValue](shapes-1.md#pluginnamevalue) | no |  | Specifies the plugin to use to create a replication slot.<br>The default value is `pglogical`. |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the PostgreSQL endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the PostgreSQL endpoint connection details. |
| `TrimSpaceInChar` | boolean | no |  | Use the `TrimSpaceInChar` source endpoint setting to trim data on CHAR and NCHAR data types during migration. The default value is `true`. |
| `MapBooleanAsBoolean` | boolean | no |  | When true, lets PostgreSQL migrate the boolean type as boolean. By default, PostgreSQL migrates booleans as `varchar(5)`. You must set this setting on both the source and target endpoints for it to take effect.<br>The default value is `false`. |
| `MapJsonbAsClob` | boolean | no |  | When true, DMS migrates JSONB values as CLOB.<br>The default value is `false`. |
| `MapLongVarcharAs` | [LongVarcharMappingType](shapes-1.md#longvarcharmappingtype) | no |  | Sets what datatype to map LONG values as.<br>The default value is `wstring`. |
| `DatabaseMode` | [DatabaseMode](shapes-1.md#databasemode) | no |  | Specifies the default behavior of the replication's handling of PostgreSQL- compatible endpoints that require some additional configuration, such as Babelfish endpoints. |
| `BabelfishDatabaseName` | string | no |  | The Babelfish for Aurora PostgreSQL database name for the endpoint. |
| `DisableUnicodeSourceFilter` | boolean | no |  | Disables the Unicode source filter with PostgreSQL, for values passed into the Selection rule filter on Source Endpoint column values. By default DMS performs source filter comparisons using a Unicode string which can cause look ups to ignore the indexes in the text columns and slow down migrations.<br>Unicode support should only be disabled when using a selection rule filter is on a text column in the Source database that is indexed. |
| `ServiceAccessRoleArn` | string | no |  | The IAM role arn you can use to authenticate the connection to your endpoint. Ensure to include `iam:PassRole` and `rds-db:connect` actions in permission policy. |
| `AuthenticationMethod` | [PostgreSQLAuthenticationMethod](shapes-1.md#postgresqlauthenticationmethod) | no |  | This attribute allows you to specify the authentication method as "iam auth". |

### PostgreSqlDataProviderSettings

- Kind: structure
- Provides information that defines a PostgreSQL data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the PostgreSQL server. |
| `Port` | integer | no |  | The port value for the PostgreSQL data provider. |
| `DatabaseName` | string | no |  | The database name on the PostgreSQL data provider. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the PostgreSQL data provider. The default value is `none`. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### ProcessedObject

- Kind: structure
- The database object that the schema conversion operation currently uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the database object. |
| `Type` | string | no |  | The type of the database object. For example, a table, view, procedure, and so on. |
| `EndpointType` | string | no |  | The type of the data provider. This parameter can store one of the following values: `"SOURCE"` or `"TARGET"`. |

### Progress

- Kind: structure
- Provides information about the progress of the schema conversion operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProgressPercent` | double | no |  | The percent complete for the current step of the schema conversion operation. |
| `TotalObjects` | long | no | model default `0` | The number of objects in this schema conversion operation. |
| `ProgressStep` | string | no |  | The step of the schema conversion operation. This parameter can store one of the following values:<br>- `IN_PROGRESS` – The operation is running.<br>- `LOADING_METADATA` – Loads metadata from the source database.<br>- `COUNTING_OBJECTS` – Determines the number of objects involved in the operation.<br>- `ANALYZING` – Analyzes the source database objects.<br>- `CONVERTING` – Converts the source database objects to a format compatible with the target database.<br>- `APPLYING` – Applies the converted code to the target database.<br>- `FINISHED` – The operation completed successfully. |
| `ProcessedObject` | [ProcessedObject](shapes-1.md#processedobject) | no |  | The name of the database object that the schema conversion operation currently uses. |

### ProvisionData

- Kind: structure
- Information about provisioning resources for an DMS serverless replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionState` | string | no |  | The current provisioning state |
| `ProvisionedCapacityUnits` | integer | no | model default `0` | The number of capacity units the replication is using. |
| `DateProvisioned` | timestamp | no |  | The timestamp when DMS provisioned replication resources. |
| `IsNewProvisioningAvailable` | boolean | no | model default `false` | Whether the new provisioning is available to the replication. |
| `DateNewProvisioningDataAvailable` | timestamp | no |  | The timestamp when provisioning became available. |
| `ReasonForNewProvisioningData` | string | no |  | A message describing the reason that DMS provisioned new resources for the serverless replication. |

### RdsConfiguration

- Kind: structure
- Provides information that describes the configuration of the recommended target engine on Amazon RDS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineEdition` | string | no |  | Describes the recommended target Amazon RDS engine edition. |
| `InstanceType` | string | no |  | Describes the recommended target Amazon RDS instance type. |
| `InstanceVcpu` | double | no |  | Describes the number of virtual CPUs (vCPU) on the recommended Amazon RDS DB instance that meets your requirements. |
| `InstanceMemory` | double | no |  | Describes the memory on the recommended Amazon RDS DB instance that meets your requirements. |
| `StorageType` | string | no |  | Describes the storage type of the recommended Amazon RDS DB instance that meets your requirements.<br>Amazon RDS provides three storage types: General Purpose SSD (also known as gp2 and gp3), Provisioned IOPS SSD (also known as io1), and magnetic (also known as standard). |
| `StorageSize` | integer | no |  | Describes the storage size of the recommended Amazon RDS DB instance that meets your requirements. |
| `StorageIops` | integer | no |  | Describes the number of I/O operations completed each second (IOPS) on the recommended Amazon RDS DB instance that meets your requirements. |
| `DeploymentOption` | string | no |  | Describes the deployment option for the recommended Amazon RDS DB instance. The deployment options include Multi-AZ and Single-AZ deployments. Valid values include `"MULTI_AZ"` and `"SINGLE_AZ"`. |
| `EngineVersion` | string | no |  | Describes the recommended target Amazon RDS engine version. |

### RdsRecommendation

- Kind: structure
- Provides information that describes a recommendation of a target engine on Amazon RDS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequirementsToTarget` | [RdsRequirements](shapes-1.md#rdsrequirements) | no |  | Supplemental information about the requirements to the recommended target database on Amazon RDS. |
| `TargetConfiguration` | [RdsConfiguration](shapes-1.md#rdsconfiguration) | no |  | Supplemental information about the configuration of the recommended target database on Amazon RDS. |

### RdsRequirements

- Kind: structure
- Provides information that describes the requirements to the target engine on Amazon RDS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineEdition` | string | no |  | The required target Amazon RDS engine edition. |
| `InstanceVcpu` | double | no |  | The required number of virtual CPUs (vCPU) on the Amazon RDS DB instance. |
| `InstanceMemory` | double | no |  | The required memory on the Amazon RDS DB instance. |
| `StorageSize` | integer | no |  | The required Amazon RDS DB instance storage size. |
| `StorageIops` | integer | no |  | The required number of I/O operations completed each second (IOPS) on your Amazon RDS DB instance. |
| `DeploymentOption` | string | no |  | The required deployment option for the Amazon RDS DB instance. Valid values include `"MULTI_AZ"` for Multi-AZ deployments and `"SINGLE_AZ"` for Single-AZ deployments. |
| `EngineVersion` | string | no |  | The required target Amazon RDS engine version. |

### Recommendation

- Kind: structure
- Provides information that describes a recommendation of a target engine.<br>A recommendation is a set of possible Amazon Web Services target engines that you can choose to migrate your source on-premises database. In this set, Fleet Advisor suggests a single target engine as the right sized migration destination. To determine this rightsized migration destination, Fleet Advisor uses the inventory metadata and metrics from data collector. You can use recommendations before the start of migration to save costs and reduce risks.<br>With recommendations, you can explore different target options and compare metrics, so you can make an informed decision when you choose the migration target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | no |  | The identifier of the source database for which Fleet Advisor provided this recommendation. |
| `EngineName` | string | no |  | The name of the target engine. Valid values include `"rds-aurora-mysql"`, `"rds-aurora-postgresql"`, `"rds-mysql"`, `"rds-oracle"`, `"rds-sql-server"`, and `"rds-postgresql"`. |
| `CreatedDate` | string | no |  | The date when Fleet Advisor created the target engine recommendation. |
| `Status` | string | no |  | The status of the target engine recommendation. Valid values include `"alternate"`, `"in-progress"`, `"not-viable"`, and `"recommended"`. |
| `Preferred` | boolean | no |  | Indicates that this target is the rightsized migration destination. |
| `Settings` | [RecommendationSettings](shapes-1.md#recommendationsettings) | no |  | The settings in JSON format for the preferred target engine parameters. These parameters include capacity, resource utilization, and the usage type (production, development, or testing). |
| `Data` | [RecommendationData](shapes-1.md#recommendationdata) | no |  | The recommendation of a target engine for the specified source database. |

### RecommendationData

- Kind: structure
- Provides information about the target engine for the specified source database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RdsEngine` | [RdsRecommendation](shapes-1.md#rdsrecommendation) | no |  | The recommendation of a target Amazon RDS database engine. |

### RecommendationSettings

- Kind: structure
- Provides information about the required target engine settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceSizingType` | string | yes |  | The size of your target instance. Fleet Advisor calculates this value based on your data collection type, such as total capacity and resource utilization. Valid values include `"total-capacity"` and `"utilization"`. |
| `WorkloadType` | string | yes |  | The deployment option for your target engine. For production databases, Fleet Advisor chooses Multi-AZ deployment. For development or test databases, Fleet Advisor chooses Single-AZ deployment. Valid values include `"development"` and `"production"`. |

### RedisAuthTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `auth-role` |  |
| `auth-token` |  |

### RedshiftDataProviderSettings

- Kind: structure
- Provides information that defines an Amazon Redshift data provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerName` | string | no |  | The name of the Amazon Redshift server. |
| `Port` | integer | no |  | The port value for the Amazon Redshift data provider. |
| `DatabaseName` | string | no |  | The database name on the Amazon Redshift data provider. |
| `S3Path` | string | no |  | The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema. |
| `S3AccessRoleArn` | string | no |  | The ARN for the role the application uses to access its Amazon S3 bucket. |

### RedshiftSettings

- Kind: structure
- Provides information that defines an Amazon Redshift endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptAnyDate` | boolean | no |  | A value that indicates to allow any date format, including invalid formats such as 00/00/00 00:00:00, to be loaded without generating an error. You can choose `true` or `false` (the default).<br>This parameter applies only to TIMESTAMP and DATE columns. Always use ACCEPTANYDATE with the DATEFORMAT parameter. If the date format for the data doesn't match the DATEFORMAT specification, Amazon Redshift inserts a NULL value into that field. |
| `AfterConnectScript` | string | no |  | Code to run after connecting. This parameter should contain the code itself, not the name of a file containing the code. |
| `BucketFolder` | string | no |  | An S3 folder where the comma-separated-value (.csv) files are stored before being uploaded to the target Redshift cluster.<br>For full load mode, DMS converts source records into .csv files and loads them to the BucketFolder/TableID path. DMS uses the Redshift `COPY` command to upload the .csv files to the target table. The files are deleted once the `COPY` operation has finished. For more information, see [COPY](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY.html) in the Amazon Redshift Database Developer Guide.<br>For change-data-capture (CDC) mode, DMS creates a NetChanges table, and loads the .csv files to this BucketFolder/NetChangesTableID path. |
| `BucketName` | string | no |  | The name of the intermediate S3 bucket used to store .csv files before uploading data to Redshift. |
| `CaseSensitiveNames` | boolean | no |  | If Amazon Redshift is configured to support case sensitive schema names, set `CaseSensitiveNames` to `true`. The default is `false`. |
| `CompUpdate` | boolean | no |  | If you set `CompUpdate` to `true` Amazon Redshift applies automatic compression if the table is empty. This applies even if the table columns already have encodings other than `RAW`. If you set `CompUpdate` to `false`, automatic compression is disabled and existing column encodings aren't changed. The default is `true`. |
| `ConnectionTimeout` | integer | no |  | A value that sets the amount of time to wait (in milliseconds) before timing out, beginning from when you initially establish a connection. |
| `DatabaseName` | string | no |  | The name of the Amazon Redshift data warehouse (service) that you are working with. |
| `DateFormat` | string | no |  | The date format that you are using. Valid values are `auto` (case-sensitive), your date format string enclosed in quotes, or NULL. If this parameter is left unset (NULL), it defaults to a format of 'YYYY-MM-DD'. Using `auto` recognizes most strings, even some that aren't supported when you use a date format string.<br>If your date and time values use formats different from each other, set this to `auto`. |
| `EmptyAsNull` | boolean | no |  | A value that specifies whether DMS should migrate empty CHAR and VARCHAR fields as NULL. A value of `true` sets empty CHAR and VARCHAR fields to null. The default is `false`. |
| `EncryptionMode` | [EncryptionModeValue](shapes-1.md#encryptionmodevalue) | no |  | The type of server-side encryption that you want to use for your data. This encryption type is part of the endpoint settings or the extra connections attributes for Amazon S3. You can choose either `SSE_S3` (the default) or `SSE_KMS`.<br>Note:<br>For the `ModifyEndpoint` operation, you can change the existing value of the `EncryptionMode` parameter from `SSE_KMS` to `SSE_S3`. But you can’t change the existing value from `SSE_S3` to `SSE_KMS`.<br>To use `SSE_S3`, create an Identity and Access Management (IAM) role with a policy that allows `"arn:aws:s3:::*"` to use the following actions: `"s3:PutObject", "s3:ListBucket"` |
| `ExplicitIds` | boolean | no |  | This setting is only valid for a full-load migration task. Set `ExplicitIds` to `true` to have tables with `IDENTITY` columns override their auto-generated values with explicit values loaded from the source data files used to populate the tables. The default is `false`. |
| `FileTransferUploadStreams` | integer | no |  | The number of threads used to upload a single file. This parameter accepts a value from 1 through 64. It defaults to 10.<br>The number of parallel streams used to upload a single .csv file to an S3 bucket using S3 Multipart Upload. For more information, see [Multipart upload overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html).<br>`FileTransferUploadStreams` accepts a value from 1 through 64. It defaults to 10. |
| `LoadTimeout` | integer | no |  | The amount of time to wait (in seconds) before timing out of operations performed by DMS on a Redshift cluster, such as Redshift COPY, INSERT, DELETE, and UPDATE. |
| `MaxFileSize` | integer | no |  | The maximum size (in KB) of any .csv file used to load data on an S3 bucket and transfer data to Amazon Redshift. It defaults to 1048576KB (1 GB). |
| `Password` | string | no | sensitive | The password for the user named in the `username` property. |
| `Port` | integer | no |  | The port number for Amazon Redshift. The default value is 5439. |
| `RemoveQuotes` | boolean | no |  | A value that specifies to remove surrounding quotation marks from strings in the incoming data. All characters within the quotation marks, including delimiters, are retained. Choose `true` to remove quotation marks. The default is `false`. |
| `ReplaceInvalidChars` | string | no |  | A list of characters that you want to replace. Use with `ReplaceChars`. |
| `ReplaceChars` | string | no |  | A value that specifies to replaces the invalid characters specified in `ReplaceInvalidChars`, substituting the specified characters instead. The default is `"?"`. |
| `ServerName` | string | no |  | The name of the Amazon Redshift cluster you are using. |
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that has access to the Amazon Redshift service. The role must allow the `iam:PassRole` action. |
| `ServerSideEncryptionKmsKeyId` | string | no |  | The KMS key ID. If you are using `SSE_KMS` for the `EncryptionMode`, provide this key ID. The key that you use needs an attached policy that enables IAM user permissions and allows use of the key. |
| `TimeFormat` | string | no |  | The time format that you want to use. Valid values are `auto` (case-sensitive), `'timeformat_string'`, `'epochsecs'`, or `'epochmillisecs'`. It defaults to 10. Using `auto` recognizes most strings, even some that aren't supported when you use a time format string.<br>If your date and time values use formats different from each other, set this parameter to `auto`. |
| `TrimBlanks` | boolean | no |  | A value that specifies to remove the trailing white space characters from a VARCHAR string. This parameter applies only to columns with a VARCHAR data type. Choose `true` to remove unneeded white space. The default is `false`. |
| `TruncateColumns` | boolean | no |  | A value that specifies to truncate data in columns to the appropriate number of characters, so that the data fits in the column. This parameter applies only to columns with a VARCHAR or CHAR data type, and rows with a size of 4 MB or less. Choose `true` to truncate data. The default is `false`. |
| `Username` | string | no |  | An Amazon Redshift user name for a registered user. |
| `WriteBufferSize` | integer | no |  | The size (in KB) of the in-memory file write buffer used when generating .csv files on the local disk at the DMS replication instance. The default value is 1000 (buffer size is 1000KB). |
| `SecretsManagerAccessRoleArn` | string | no |  | The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the required permissions to access the value in `SecretsManagerSecret`. The role must allow the `iam:PassRole` action. `SecretsManagerSecret` has the value of the Amazon Web Services Secrets Manager secret that allows access to the Amazon Redshift endpoint.<br>Note:<br>You can specify one of two sets of values for these permissions. You can specify the values for this setting and `SecretsManagerSecretId`. Or you can specify clear-text values for `UserName`, `Password`, `ServerName`, and `Port`. You can't specify both. For more information on creating this `SecretsManagerSecret` and the `SecretsManagerAccessRoleArn` and `SecretsManagerSecretId` required to access it, see [Using secrets to access Database Migration Service resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Security.html#security-iam-secretsmanager) in the Database Migration Service User Guide. |
| `SecretsManagerSecretId` | string | no |  | The full ARN, partial ARN, or friendly name of the `SecretsManagerSecret` that contains the Amazon Redshift endpoint connection details. |
| `MapBooleanAsBoolean` | boolean | no |  | When true, lets Redshift migrate the boolean type as boolean. By default, Redshift migrates booleans as `varchar(1)`. You must set this setting on both the source and target endpoints for it to take effect. |

### RefreshSchemasStatus

- Kind: structure
- Provides information that describes status of a schema at an endpoint specified by the `DescribeRefreshSchemaStatus` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `ReplicationInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the replication instance. |
| `Status` | [RefreshSchemasStatusTypeValue](shapes-1.md#refreshschemasstatustypevalue) | no |  | The status of the schema. |
| `LastRefreshDate` | timestamp | no |  | The date the schema was last refreshed. |
| `LastFailureMessage` | string | no |  | The last failure message for the schema. |

### RefreshSchemasStatusTypeValue

- Kind: enum

| Value | Description |
|---|---|
| `successful` |  |
| `failed` |  |
| `refreshing` |  |

### ReleaseStatusValues

- Kind: enum

| Value | Description |
|---|---|
| `beta` |  |
| `prod` |  |

### ReloadOptionValue

- Kind: enum

| Value | Description |
|---|---|
| `data-reload` |  |
| `validate-only` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `EngineVersion`: the model description of `Lifecycle` says "The lifecycle status of the replication instance version. Valid values are DEPRECATED, DEFAULT_VERSION, and ACTIVE." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
