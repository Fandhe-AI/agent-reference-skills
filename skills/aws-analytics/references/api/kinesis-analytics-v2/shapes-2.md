---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json
---

# Amazon Kinesis Analytics data types (kinesis-analytics-v2) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kinesis-analytics-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json#L9128-L9138 (shape `StorageLocationType`, lines 9128-9138 of the model file, verbatim):

```json
    "com.amazonaws.kinesisanalyticsv2#StorageLocationType": {
      "type": "enum",
      "members": {
        "S3": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "S3"
          }
        }
      }
    },
```

## Options / Props

### ApplicationConfiguration

- Kind: structure
- Specifies the creation parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlApplicationConfiguration` | [SqlApplicationConfiguration](shapes-2.md#sqlapplicationconfiguration) | no |  | The creation and update parameters for a SQL-based Kinesis Data Analytics application. |
| `FlinkApplicationConfiguration` | [FlinkApplicationConfiguration](shapes-1.md#flinkapplicationconfiguration) | no |  | The creation and update parameters for a Managed Service for Apache Flink application. |
| `EnvironmentProperties` | [EnvironmentProperties](shapes-1.md#environmentproperties) | no |  | Describes execution properties for a Managed Service for Apache Flink application. |
| `ApplicationCodeConfiguration` | [ApplicationCodeConfiguration](shapes-1.md#applicationcodeconfiguration) | no |  | The code location and type parameters for a Managed Service for Apache Flink application. |
| `ApplicationSnapshotConfiguration` | [ApplicationSnapshotConfiguration](shapes-1.md#applicationsnapshotconfiguration) | no |  | Describes whether snapshots are enabled for a Managed Service for Apache Flink application. |
| `ApplicationSystemRollbackConfiguration` | [ApplicationSystemRollbackConfiguration](shapes-1.md#applicationsystemrollbackconfiguration) | no |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |
| `VpcConfigurations` | list<[VpcConfiguration](shapes-2.md#vpcconfiguration)> | no |  | The array of descriptions of VPC configurations available to the application. |
| `ZeppelinApplicationConfiguration` | [ZeppelinApplicationConfiguration](shapes-2.md#zeppelinapplicationconfiguration) | no |  | The configuration parameters for a Managed Service for Apache Flink Studio notebook. |
| `ApplicationEncryptionConfiguration` | [ApplicationEncryptionConfiguration](shapes-1.md#applicationencryptionconfiguration) | no |  | The configuration to manage encryption at rest. |

### ApplicationConfigurationDescription

- Kind: structure
- Describes details about the application code and starting parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlApplicationConfigurationDescription` | [SqlApplicationConfigurationDescription](shapes-2.md#sqlapplicationconfigurationdescription) | no |  | The details about inputs, outputs, and reference data sources for a SQL-based Kinesis Data Analytics application. |
| `ApplicationCodeConfigurationDescription` | [ApplicationCodeConfigurationDescription](shapes-1.md#applicationcodeconfigurationdescription) | no |  | The details about the application code for a Managed Service for Apache Flink application. |
| `RunConfigurationDescription` | [RunConfigurationDescription](shapes-1.md#runconfigurationdescription) | no |  | The details about the starting properties for a Managed Service for Apache Flink application. |
| `FlinkApplicationConfigurationDescription` | [FlinkApplicationConfigurationDescription](shapes-1.md#flinkapplicationconfigurationdescription) | no |  | The details about a Managed Service for Apache Flink application. |
| `EnvironmentPropertyDescriptions` | [EnvironmentPropertyDescriptions](shapes-1.md#environmentpropertydescriptions) | no |  | Describes execution properties for a Managed Service for Apache Flink application. |
| `ApplicationSnapshotConfigurationDescription` | [ApplicationSnapshotConfigurationDescription](shapes-1.md#applicationsnapshotconfigurationdescription) | no |  | Describes whether snapshots are enabled for a Managed Service for Apache Flink application. |
| `ApplicationSystemRollbackConfigurationDescription` | [ApplicationSystemRollbackConfigurationDescription](shapes-1.md#applicationsystemrollbackconfigurationdescription) | no |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |
| `VpcConfigurationDescriptions` | list<[VpcConfigurationDescription](shapes-2.md#vpcconfigurationdescription)> | no |  | The array of descriptions of VPC configurations available to the application. |
| `ZeppelinApplicationConfigurationDescription` | [ZeppelinApplicationConfigurationDescription](shapes-2.md#zeppelinapplicationconfigurationdescription) | no |  | The configuration parameters for a Managed Service for Apache Flink Studio notebook. |
| `ApplicationEncryptionConfigurationDescription` | [ApplicationEncryptionConfigurationDescription](shapes-1.md#applicationencryptionconfigurationdescription) | no |  | Describes the encryption at rest configuration. |

### ApplicationConfigurationUpdate

- Kind: structure
- Describes updates to an application's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlApplicationConfigurationUpdate` | [SqlApplicationConfigurationUpdate](shapes-2.md#sqlapplicationconfigurationupdate) | no |  | Describes updates to a SQL-based Kinesis Data Analytics application's configuration. |
| `ApplicationCodeConfigurationUpdate` | [ApplicationCodeConfigurationUpdate](shapes-1.md#applicationcodeconfigurationupdate) | no |  | Describes updates to an application's code configuration. |
| `FlinkApplicationConfigurationUpdate` | [FlinkApplicationConfigurationUpdate](shapes-1.md#flinkapplicationconfigurationupdate) | no |  | Describes updates to a Managed Service for Apache Flink application's configuration. |
| `EnvironmentPropertyUpdates` | [EnvironmentPropertyUpdates](shapes-1.md#environmentpropertyupdates) | no |  | Describes updates to the environment properties for a Managed Service for Apache Flink application. |
| `ApplicationSnapshotConfigurationUpdate` | [ApplicationSnapshotConfigurationUpdate](shapes-1.md#applicationsnapshotconfigurationupdate) | no |  | Describes whether snapshots are enabled for a Managed Service for Apache Flink application. |
| `ApplicationSystemRollbackConfigurationUpdate` | [ApplicationSystemRollbackConfigurationUpdate](shapes-1.md#applicationsystemrollbackconfigurationupdate) | no |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |
| `VpcConfigurationUpdates` | list<[VpcConfigurationUpdate](shapes-2.md#vpcconfigurationupdate)> | no |  | Updates to the array of descriptions of VPC configurations available to the application. |
| `ZeppelinApplicationConfigurationUpdate` | [ZeppelinApplicationConfigurationUpdate](shapes-2.md#zeppelinapplicationconfigurationupdate) | no |  | Updates to the configuration of a Managed Service for Apache Flink Studio notebook. |
| `ApplicationEncryptionConfigurationUpdate` | [ApplicationEncryptionConfigurationUpdate](shapes-1.md#applicationencryptionconfigurationupdate) | no |  | Represents an update for encryption at rest configuration. |

### ApplicationDetail

- Kind: structure
- Describes the application, including the application Amazon Resource Name (ARN), status, latest version, and input and output configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the application. |
| `ApplicationDescription` | string | no | length 0..1024 | The description of the application. |
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `RuntimeEnvironment` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | yes |  | The runtime environment for the application. |
| `ServiceExecutionRole` | string | no | length 1..2048; pattern `^arn:` | Specifies the IAM role that the application uses to access external resources. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | yes |  | The status of the application. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | Provides the current application version. Managed Service for Apache Flink updates the `ApplicationVersionId` each time you update the application. |
| `CreateTimestamp` | timestamp | no |  | The current timestamp when the application was created. |
| `LastUpdateTimestamp` | timestamp | no |  | The current timestamp when the application was last updated. |
| `ApplicationConfigurationDescription` | [ApplicationConfigurationDescription](shapes-2.md#applicationconfigurationdescription) | no |  | Describes details about the application code and starting parameters for a Managed Service for Apache Flink application. |
| `CloudWatchLoggingOptionDescriptions` | list<[CloudWatchLoggingOptionDescription](shapes-1.md#cloudwatchloggingoptiondescription)> | no |  | Describes the application Amazon CloudWatch logging options. |
| `ApplicationMaintenanceConfigurationDescription` | [ApplicationMaintenanceConfigurationDescription](shapes-1.md#applicationmaintenanceconfigurationdescription) | no |  | The details of the maintenance configuration for the application. |
| `ApplicationVersionUpdatedFrom` | long | no | range 1..999999999 | The previous application version before the latest application update. RollbackApplication reverts the application to this version. |
| `ApplicationVersionRolledBackFrom` | long | no | range 1..999999999 | If you reverted the application using RollbackApplication, the application version when `RollbackApplication` was called. |
| `ApplicationVersionCreateTimestamp` | timestamp | no |  | The timestamp that indicates when the application version was created. |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. |
| `ApplicationVersionRolledBackTo` | long | no | range 1..999999999 | The version to which you want to roll back the application. |
| `ApplicationMode` | [ApplicationMode](shapes-1.md#applicationmode) | no |  | To create a Managed Service for Apache Flink Studio notebook, you must set the mode to `INTERACTIVE`. However, for a Managed Service for Apache Flink application, the mode is optional. |

### ExportDestinationConfiguration

- Kind: structure
- Describes the destination of the exported snapshot data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationType` | [StorageLocationType](shapes-2.md#storagelocationtype) | yes |  | The type of the destination location. The only supported value is `S3`. |
| `ExportRoleArn` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Managed Service for Apache Flink assumes to write the snapshot data to the destination location. For information about the permissions that this role requires, see [Import and export](https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html). |
| `DestinationEncryptionConfiguration` | [SnapshotEncryptionConfiguration](shapes-1.md#snapshotencryptionconfiguration) | no |  | The encryption configuration of the exported snapshot data. If you don't specify this parameter, Managed Service for Apache Flink uses a key of type `AWS_OWNED_KEY`. If you specify a KMS key, you must specify the key ARN. |
| `DestinationS3PrefixLocation` | [S3PrefixLocation](shapes-1.md#s3prefixlocation) | yes |  | The Amazon S3 bucket and key prefix to export the snapshot data to. Managed Service for Apache Flink writes the data under a unique prefix that it appends to the key prefix that you specify. After the export completes, use `DescribeSnapshotOperation` to get the full prefix. The bucket must be owned by your account and must be in the same Region as the request. |

### ImportSourceConfiguration

- Kind: structure
- Describes the source of the savepoint data to import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | [StorageLocationType](shapes-2.md#storagelocationtype) | yes |  | The type of the source location. The only supported value is `S3`. |
| `ImportRoleArn` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Managed Service for Apache Flink assumes to read the savepoint data from the source location. For information about the permissions that this role requires, see [Import and export](https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html). |
| `SourceEncryptionConfiguration` | [SnapshotEncryptionConfiguration](shapes-1.md#snapshotencryptionconfiguration) | no |  | The encryption configuration of the savepoint data at the source location. If you don't specify this parameter, Managed Service for Apache Flink uses a key of type `AWS_OWNED_KEY`. If you specify a KMS key, you must specify the key ARN. |
| `SourceS3PrefixLocation` | [S3PrefixLocation](shapes-1.md#s3prefixlocation) | yes |  | The Amazon S3 bucket and key prefix that contain the savepoint data to import. The bucket must be owned by your account and must be in the same Region as the request. |

### Input

- Kind: structure
- When you configure the application input for a SQL-based Kinesis Data Analytics application, you specify the streaming source, the in-application stream name that is created, and the mapping between the two.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | yes | length 1..32; pattern `^[^-\s<>&]*$` | The name prefix to use when creating an in-application stream. Suppose that you specify a prefix "`MyInApplicationStream`." Kinesis Data Analytics then creates one or more (as per the `InputParallelism` count you specified) in-application streams with the names "`MyInApplicationStream_001`," "`MyInApplicationStream_002`," and so on. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | no |  | The InputProcessingConfiguration for the input. An input processor transforms records as they are received from the stream, before the application's SQL code executes. Currently, the only input processing configuration available is InputLambdaProcessor. |
| `KinesisStreamsInput` | [KinesisStreamsInput](shapes-1.md#kinesisstreamsinput) | no |  | If the streaming source is an Amazon Kinesis data stream, identifies the stream's Amazon Resource Name (ARN). |
| `KinesisFirehoseInput` | [KinesisFirehoseInput](shapes-1.md#kinesisfirehoseinput) | no |  | If the streaming source is an Amazon Kinesis Data Firehose delivery stream, identifies the delivery stream's ARN. |
| `InputParallelism` | [InputParallelism](shapes-1.md#inputparallelism) | no |  | Describes the number of in-application streams to create. |
| `InputSchema` | [SourceSchema](shapes-2.md#sourceschema) | yes |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns in the in-application stream that is being created.<br>Also used to describe the format of the reference data source. |

### InputDescription

- Kind: structure
- Describes the application input configuration for a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The input ID that is associated with the application input. This is the ID that Kinesis Data Analytics assigns to each input configuration that you add to your application. |
| `NamePrefix` | string | no | length 1..32; pattern `^[^-\s<>&]*$` | The in-application name prefix. |
| `InAppStreamNames` | list<string> | no |  | Returns the in-application stream names that are mapped to the stream source. |
| `InputProcessingConfigurationDescription` | [InputProcessingConfigurationDescription](shapes-1.md#inputprocessingconfigurationdescription) | no |  | The description of the preprocessor that executes on records in this input before the application's code is run. |
| `KinesisStreamsInputDescription` | [KinesisStreamsInputDescription](shapes-1.md#kinesisstreamsinputdescription) | no |  | If a Kinesis data stream is configured as a streaming source, provides the Kinesis data stream's Amazon Resource Name (ARN). |
| `KinesisFirehoseInputDescription` | [KinesisFirehoseInputDescription](shapes-1.md#kinesisfirehoseinputdescription) | no |  | If a Kinesis Data Firehose delivery stream is configured as a streaming source, provides the delivery stream's ARN. |
| `InputSchema` | [SourceSchema](shapes-2.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns in the in-application stream that is being created. |
| `InputParallelism` | [InputParallelism](shapes-1.md#inputparallelism) | no |  | Describes the configured parallelism (number of in-application streams mapped to the streaming source). |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | no |  | The point at which the application is configured to read from the input stream. |

### ReferenceDataSource

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the reference data source by providing the source information (Amazon S3 bucket name and object key name), the resulting in-application table name that is created, and the necessary schema to map the data elements in the Amazon S3 object to the in-application table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..32 | The name of the in-application table to create. |
| `S3ReferenceDataSource` | [S3ReferenceDataSource](shapes-1.md#s3referencedatasource) | no |  | Identifies the S3 bucket and object that contains the reference data. A SQL-based Kinesis Data Analytics application loads reference data only once. If the data changes, you call the UpdateApplication operation to trigger reloading of data into your application. |
| `ReferenceSchema` | [SourceSchema](shapes-2.md#sourceschema) | yes |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### ReferenceDataSourceDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the reference data source configured for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the reference data source. This is the ID that Kinesis Data Analytics assigns when you add the reference data source to your application using the CreateApplication or UpdateApplication operation. |
| `TableName` | string | yes | length 1..32 | The in-application table name created by the specific reference data source configuration. |
| `S3ReferenceDataSourceDescription` | [S3ReferenceDataSourceDescription](shapes-1.md#s3referencedatasourcedescription) | yes |  | Provides the Amazon S3 bucket name, the object key name that contains the reference data. |
| `ReferenceSchema` | [SourceSchema](shapes-2.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### ReferenceDataSourceUpdate

- Kind: structure
- When you update a reference data source configuration for a SQL-based Kinesis Data Analytics application, this object provides all the updated values (such as the source bucket name and object key name), the in-application table name that is created, and updated mapping information that maps the data in the Amazon S3 object to the in-application reference table that is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the reference data source that is being updated. You can use the DescribeApplication operation to get this value. |
| `TableNameUpdate` | string | no | length 1..32 | The in-application table name that is created by this update. |
| `S3ReferenceDataSourceUpdate` | [S3ReferenceDataSourceUpdate](shapes-1.md#s3referencedatasourceupdate) | no |  | Describes the S3 bucket name, object key name, and IAM role that Kinesis Data Analytics can assume to read the Amazon S3 object on your behalf and populate the in-application reference table. |
| `ReferenceSchemaUpdate` | [SourceSchema](shapes-2.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### RunConfiguration

- Kind: structure
- Describes the starting parameters for an Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlinkRunConfiguration` | [FlinkRunConfiguration](shapes-1.md#flinkrunconfiguration) | no |  | Describes the starting parameters for a Managed Service for Apache Flink application. |
| `SqlRunConfigurations` | list<[SqlRunConfiguration](shapes-2.md#sqlrunconfiguration)> | no |  | Describes the starting parameters for a SQL-based Kinesis Data Analytics application application. |
| `ApplicationRestoreConfiguration` | [ApplicationRestoreConfiguration](shapes-1.md#applicationrestoreconfiguration) | no |  | Describes the restore behavior of a restarting application. |

### SnapshotDetails

- Kind: structure
- Provides details about a snapshot of application state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The identifier for the application snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) | yes |  | The status of the application snapshot. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | The current application version ID when the snapshot was created. |
| `SnapshotCreationTimestamp` | timestamp | no |  | The timestamp of the application snapshot. |
| `RuntimeEnvironment` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | no |  | The Flink Runtime for the application snapshot. |
| `ApplicationEncryptionConfigurationDescription` | [ApplicationEncryptionConfigurationDescription](shapes-1.md#applicationencryptionconfigurationdescription) | no |  | Specifies the encryption settings of data at rest for the application snapshot. |

### SnapshotInfo

- Kind: structure
- Provides summary information about an enhanced snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. |
| `SnapshotArn` | string | yes | length 1..2048 | The ARN of the enhanced snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) | yes |  | The status of the enhanced snapshot. |
| `SnapshotCreationTimestamp` | timestamp | yes |  | The timestamp that indicates when the snapshot was created. |
| `SnapshotInitiator` | [SnapshotInitiator](shapes-1.md#snapshotinitiator) | yes |  | Indicates who initiated the snapshot. `USER` indicates a snapshot that you created or imported. `SYSTEM` indicates a snapshot that Managed Service for Apache Flink created. |
| `SnapshotInitiatorOperation` | [SnapshotInitiatorOperation](shapes-1.md#snapshotinitiatoroperation) | yes |  | The operation that created the snapshot. |
| `SourceApplicationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `SnapshotFormat` | [SnapshotFormat](shapes-1.md#snapshotformat) | yes |  | The format of the snapshot. |

### SnapshotInfoDetails

- Kind: structure
- Provides details about an enhanced snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. |
| `SnapshotArn` | string | yes | length 1..2048 | The ARN of the enhanced snapshot. |
| `SnapshotDescription` | string | no | length 0..1024; pattern `^[^\u0000-\u001F\u007F]*$` | The summary description of the snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) | yes |  | The status of the enhanced snapshot. |
| `SnapshotCreationTimestamp` | timestamp | yes |  | The timestamp that indicates when the snapshot was created. |
| `RuntimeEnvironment` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | no |  | The Flink runtime of the application that the snapshot was created from. This field is not present for imported snapshots. |
| `SnapshotSizeInBytes` | long | no | model default `0` | The size of the snapshot, in bytes. The value is `0` until the snapshot status is `READY`. |
| `SnapshotEncryptionConfigurationDescription` | [SnapshotEncryptionConfiguration](shapes-1.md#snapshotencryptionconfiguration) | no |  | Describes the encryption settings of data at rest for the snapshot. |
| `SnapshotInitiator` | [SnapshotInitiator](shapes-1.md#snapshotinitiator) | yes |  | Indicates who initiated the snapshot. `USER` indicates a snapshot that you created or imported. `SYSTEM` indicates a snapshot that Managed Service for Apache Flink created. |
| `SnapshotInitiatorOperation` | [SnapshotInitiatorOperation](shapes-1.md#snapshotinitiatoroperation) | yes |  | The operation that created the snapshot. |
| `SnapshotSourceDescription` | [SnapshotSourceDescription](shapes-2.md#snapshotsourcedescription) | yes |  | Describes the source of the snapshot. |
| `SnapshotFormat` | [SnapshotFormat](shapes-1.md#snapshotformat) | yes |  | The format of the snapshot. |

### SnapshotOperationInfo

- Kind: structure
- Provides summary information about an operation that was performed on an enhanced snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotOperationId` | string | yes | length 1..64 | The ID of the snapshot operation. |
| `SnapshotOperation` | [SnapshotOperation](shapes-1.md#snapshotoperation) | yes |  | The type of operation that was performed on the snapshot. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) | yes |  | The status of the snapshot operation. |
| `StartTime` | timestamp | no |  | The timestamp that indicates when the operation was created. |
| `EndTime` | timestamp | no |  | The timestamp that indicates when the operation finished. This field is present only after the operation completes. |

### SnapshotOperationInfoDetails

- Kind: structure
- A description of a snapshot operation that provides information about the operation that was performed on an enhanced snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotOperationId` | string | yes | length 1..64 | The ID of the snapshot operation. |
| `SnapshotOperation` | [SnapshotOperation](shapes-1.md#snapshotoperation) | yes |  | The type of operation that was performed on the snapshot. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) | yes |  | The status of the snapshot operation. |
| `SnapshotArn` | string | yes | length 1..2048 | The ARN of the enhanced snapshot. |
| `SourceEncryptionConfigurationDescription` | [EncryptionConfigurationDescription](shapes-1.md#encryptionconfigurationdescription) | no |  | Describes the encryption configuration of the source data. This field is present only for `ImportSnapshot` operation. |
| `DestinationEncryptionConfigurationDescription` | [EncryptionConfigurationDescription](shapes-1.md#encryptionconfigurationdescription) | no |  | Describes the encryption configuration of the destination data. This field is present only for `ImportSnapshot` and `ExportSnapshot` operations. |
| `SnapshotSourceLocationDescription` | [SnapshotOperationLocationDescription](shapes-2.md#snapshotoperationlocationdescription) | no |  | Describes the location that the snapshot data was read from. This field is present only for `ImportSnapshot` operations. |
| `SnapshotDestinationLocationDescription` | [SnapshotOperationLocationDescription](shapes-2.md#snapshotoperationlocationdescription) | no |  | Describes the location that the snapshot data was written to. This field is present only for `ExportSnapshot` operations, after the operation completes. |
| `ApplicationOperationDescription` | [ApplicationOperationDescription](shapes-1.md#applicationoperationdescription) | no |  | Describes the application operation that initiated the snapshot operation. This field is present only for `SystemCreateSnapshot` operations. |
| `StartTime` | timestamp | no |  | The timestamp that indicates when the operation was created. |
| `EndTime` | timestamp | no |  | The timestamp that indicates when the operation finished. This field is present only after the operation completes. |
| `SnapshotOperationFailureDetails` | [SnapshotOperationFailureDetails](shapes-1.md#snapshotoperationfailuredetails) | no |  | Provides a description of the operation failure. This field is present only if `SnapshotOperationStatus` is `FAILED`. |

### SnapshotOperationLocationDescription

- Kind: structure
- Describes the location of snapshot data for a snapshot operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationType` | [StorageLocationType](shapes-2.md#storagelocationtype) | yes |  | The type of the location. The only supported value is `S3`. |
| `S3PrefixLocation` | [SnapshotOperationS3PrefixLocation](shapes-1.md#snapshotoperations3prefixlocation) | yes |  | Describes the Amazon S3 bucket and key prefix of the location. |

### SnapshotSourceDescription

- Kind: structure
- Describes the source of an enhanced snapshot. For a snapshot that was created from an application, `SourceApplicationDescription` is present. For an imported snapshot, `S3PrefixLocation` is present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3PrefixLocation` | [S3PrefixLocation](shapes-1.md#s3prefixlocation) | no |  | The Amazon S3 location that the snapshot was imported from. This field is present only if `SnapshotInitiatorOperation` is `ImportSnapshot`. |
| `SourceApplicationDescription` | [SourceApplicationDescription](shapes-2.md#sourceapplicationdescription) | no |  | Describes the application that the snapshot was created from. This field is not present for imported snapshots. |

### SnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `DELETING` |  |
| `FAILED` |  |

### SourceApplicationDescription

- Kind: structure
- Describes the application that an enhanced snapshot was created from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `ApplicationCreationTimestamp` | timestamp | yes |  | The timestamp that indicates when the source application was created. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | The version ID of the source application when the snapshot was created. |

### SourceSchema

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormat` | [RecordFormat](shapes-1.md#recordformat) | yes |  | Specifies the format of the records on the streaming source. |
| `RecordEncoding` | string | no | length 5..5; pattern `^UTF-8$` | Specifies the encoding of the records in the streaming source. For example, UTF-8. |
| `RecordColumns` | list<[RecordColumn](shapes-1.md#recordcolumn)> | yes | length 1..1000 | A list of `RecordColumn` objects. |

### SqlApplicationConfiguration

- Kind: structure
- Describes the inputs, outputs, and reference data sources for a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inputs` | list<[Input](shapes-2.md#input)> | no |  | The array of Input objects describing the input streams used by the application. |
| `Outputs` | list<[Output](shapes-1.md#output)> | no |  | The array of Output objects describing the destination streams used by the application. |
| `ReferenceDataSources` | list<[ReferenceDataSource](shapes-2.md#referencedatasource)> | no |  | The array of ReferenceDataSource objects describing the reference data sources used by the application. |

### SqlApplicationConfigurationDescription

- Kind: structure
- Describes the inputs, outputs, and reference data sources for a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDescriptions` | list<[InputDescription](shapes-2.md#inputdescription)> | no |  | The array of InputDescription objects describing the input streams used by the application. |
| `OutputDescriptions` | list<[OutputDescription](shapes-1.md#outputdescription)> | no |  | The array of OutputDescription objects describing the destination streams used by the application. |
| `ReferenceDataSourceDescriptions` | list<[ReferenceDataSourceDescription](shapes-2.md#referencedatasourcedescription)> | no |  | The array of ReferenceDataSourceDescription objects describing the reference data sources used by the application. |

### SqlApplicationConfigurationUpdate

- Kind: structure
- Describes updates to the input streams, destination streams, and reference data sources for a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputUpdates` | list<[InputUpdate](shapes-1.md#inputupdate)> | no |  | The array of InputUpdate objects describing the new input streams used by the application. |
| `OutputUpdates` | list<[OutputUpdate](shapes-1.md#outputupdate)> | no |  | The array of OutputUpdate objects describing the new destination streams used by the application. |
| `ReferenceDataSourceUpdates` | list<[ReferenceDataSourceUpdate](shapes-2.md#referencedatasourceupdate)> | no |  | The array of ReferenceDataSourceUpdate objects describing the new reference data sources used by the application. |

### SqlRunConfiguration

- Kind: structure
- Describes the starting parameters for a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The input source ID. You can get this ID by calling the DescribeApplication operation. |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | yes |  | The point at which you want the application to start processing records from the streaming source. |

### StorageLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### Tag

- Kind: structure
- A key-value pair (the value is optional) that you can define and assign to Amazon resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the key-value tag. |
| `Value` | string | no | length 0..256 | The value of the key-value tag. The value is optional. |

### TooManyTagsException

- Kind: structure (error, client)
- Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToDetectSchemaException

- Kind: structure (error, client)
- The data format is not valid. Kinesis Data Analytics cannot detect the schema for the given streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RawInputRecords` | list<string> | no |  | Raw stream data that was sampled to infer the schema. |
| `ProcessedInputRecords` | list<string> | no |  | Stream data that was modified by the processor specified in the `InputProcessingConfiguration` parameter. |

### UnsupportedOperationException

- Kind: structure (error, client)
- The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UrlType

- Kind: enum

| Value | Description |
|---|---|
| `FLINK_DASHBOARD_URL` |  |
| `ZEPPELIN_UI_URL` |  |

### VpcConfiguration

- Kind: structure
- Describes the parameters of a VPC used by the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..16 | The array of [Subnet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Subnet.html) IDs used by the VPC configuration. |
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The array of [SecurityGroup](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecurityGroup.html) IDs used by the VPC configuration. |

### VpcConfigurationDescription

- Kind: structure
- Describes the parameters of a VPC used by the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfigurationId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the VPC configuration. |
| `VpcId` | string | yes |  | The ID of the associated VPC. |
| `SubnetIds` | list<string> | yes | length 1..16 | The array of [Subnet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Subnet.html) IDs used by the VPC configuration. |
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The array of [SecurityGroup](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecurityGroup.html) IDs used by the VPC configuration. |

### VpcConfigurationUpdate

- Kind: structure
- Describes updates to the VPC configuration used by the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfigurationId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Describes an update to the ID of the VPC configuration. |
| `SubnetIdUpdates` | list<string> | no | length 1..16 | Describes updates to the array of [Subnet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Subnet.html) IDs used by the VPC configuration. |
| `SecurityGroupIdUpdates` | list<string> | no | length 1..5 | Describes updates to the array of [SecurityGroup](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecurityGroup.html) IDs used by the VPC configuration. |

### ZeppelinApplicationConfiguration

- Kind: structure
- The configuration of a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringConfiguration` | [ZeppelinMonitoringConfiguration](shapes-2.md#zeppelinmonitoringconfiguration) | no |  | The monitoring configuration of a Managed Service for Apache Flink Studio notebook. |
| `CatalogConfiguration` | [CatalogConfiguration](shapes-1.md#catalogconfiguration) | no |  | The Amazon Glue Data Catalog that you use in queries in a Managed Service for Apache Flink Studio notebook. |
| `DeployAsApplicationConfiguration` | [DeployAsApplicationConfiguration](shapes-1.md#deployasapplicationconfiguration) | no |  | The information required to deploy a Managed Service for Apache Flink Studio notebook as an application with durable state. |
| `CustomArtifactsConfiguration` | list<[CustomArtifactConfiguration](shapes-1.md#customartifactconfiguration)> | no | length 0..50 | Custom artifacts are dependency JARs and user-defined functions (UDF). |

### ZeppelinApplicationConfigurationDescription

- Kind: structure
- The configuration of a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringConfigurationDescription` | [ZeppelinMonitoringConfigurationDescription](shapes-2.md#zeppelinmonitoringconfigurationdescription) | yes |  | The monitoring configuration of a Managed Service for Apache Flink Studio notebook. |
| `CatalogConfigurationDescription` | [CatalogConfigurationDescription](shapes-1.md#catalogconfigurationdescription) | no |  | The Amazon Glue Data Catalog that is associated with the Managed Service for Apache Flink Studio notebook. |
| `DeployAsApplicationConfigurationDescription` | [DeployAsApplicationConfigurationDescription](shapes-1.md#deployasapplicationconfigurationdescription) | no |  | The parameters required to deploy a Managed Service for Apache Flink Studio notebook as an application with durable state. |
| `CustomArtifactsConfigurationDescription` | list<[CustomArtifactConfigurationDescription](shapes-1.md#customartifactconfigurationdescription)> | no | length 0..50 | Custom artifacts are dependency JARs and user-defined functions (UDF). |

### ZeppelinApplicationConfigurationUpdate

- Kind: structure
- Updates to the configuration of Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringConfigurationUpdate` | [ZeppelinMonitoringConfigurationUpdate](shapes-2.md#zeppelinmonitoringconfigurationupdate) | no |  | Updates to the monitoring configuration of a Managed Service for Apache Flink Studio notebook. |
| `CatalogConfigurationUpdate` | [CatalogConfigurationUpdate](shapes-1.md#catalogconfigurationupdate) | no |  | Updates to the configuration of the Amazon Glue Data Catalog that is associated with the Managed Service for Apache Flink Studio notebook. |
| `DeployAsApplicationConfigurationUpdate` | [DeployAsApplicationConfigurationUpdate](shapes-1.md#deployasapplicationconfigurationupdate) | no |  |  |
| `CustomArtifactsConfigurationUpdate` | list<[CustomArtifactConfiguration](shapes-1.md#customartifactconfiguration)> | no | length 0..50 | Updates to the customer artifacts. Custom artifacts are dependency JAR files and user-defined functions (UDF). |

### ZeppelinMonitoringConfiguration

- Kind: structure
- Describes configuration parameters for Amazon CloudWatch logging for a Managed Service for Apache Flink Studio notebook. For more information about CloudWatch logging, see [Monitoring](https://docs.aws.amazon.com/kinesisanalytics/latest/java/monitoring-overview.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | yes |  | The verbosity of the CloudWatch Logs for an application. |

### ZeppelinMonitoringConfigurationDescription

- Kind: structure
- The monitoring configuration for Apache Zeppelin within a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | no |  | Describes the verbosity of the CloudWatch Logs for an application. |

### ZeppelinMonitoringConfigurationUpdate

- Kind: structure
- Updates to the monitoring configuration for Apache Zeppelin within a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogLevelUpdate` | [LogLevel](shapes-1.md#loglevel) | yes |  | Updates to the logging level for Apache Zeppelin within a Managed Service for Apache Flink Studio notebook. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
