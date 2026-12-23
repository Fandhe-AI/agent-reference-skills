---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json
---

# Amazon Kinesis Analytics data types (kinesis-analytics-v2) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kinesis-analytics-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json#L3651-L3661 (shape `ErrorInfo`, lines 3651-3661 of the model file, verbatim):

```json
    "com.amazonaws.kinesisanalyticsv2#ErrorInfo": {
      "type": "structure",
      "members": {
        "ErrorString": {
          "target": "com.amazonaws.kinesisanalyticsv2#ErrorString"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A description of the error that caused an operation to fail.</p>"
      }
    },
```

## Options / Props

### ApplicationCodeConfiguration

- Kind: structure
- Describes code configuration for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeContent` | [CodeContent](shapes-1.md#codecontent) | no |  | The location and type of the application code. |
| `CodeContentType` | [CodeContentType](shapes-1.md#codecontenttype) | yes |  | Specifies whether the code content is in text or zip format. |

### ApplicationCodeConfigurationDescription

- Kind: structure
- Describes code configuration for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeContentType` | [CodeContentType](shapes-1.md#codecontenttype) | yes |  | Specifies whether the code content is in text or zip format. |
| `CodeContentDescription` | [CodeContentDescription](shapes-1.md#codecontentdescription) | no |  | Describes details about the location and format of the application code. |

### ApplicationCodeConfigurationUpdate

- Kind: structure
- Describes code configuration updates for an application. This is supported for a Managed Service for Apache Flink application or a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeContentTypeUpdate` | [CodeContentType](shapes-1.md#codecontenttype) | no |  | Describes updates to the code content type. |
| `CodeContentUpdate` | [CodeContentUpdate](shapes-1.md#codecontentupdate) | no |  | Describes updates to the code content of an application. |

### ApplicationEncryptionConfiguration

- Kind: structure
- Specifies the configuration to manage encryption at rest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | The key ARN, key ID, alias ARN, or alias name of the KMS key used for encryption at rest. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | Specifies the type of key used for encryption at rest. |

### ApplicationEncryptionConfigurationDescription

- Kind: structure
- Describes the encryption at rest configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | The key ARN, key ID, alias ARN, or alias name of the KMS key used for encryption at rest. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | Specifies the type of key used for encryption at rest. |

### ApplicationEncryptionConfigurationUpdate

- Kind: structure
- Describes configuration updates to encryption at rest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdUpdate` | string | no | length 1..2048 | The key ARN, key ID, alias ARN, or alias name of the KMS key to be used for encryption at rest. |
| `KeyTypeUpdate` | [KeyType](shapes-1.md#keytype) | yes |  | Specifies the type of key to be used for encryption at rest. |

### ApplicationMaintenanceConfigurationDescription

- Kind: structure
- The details of the maintenance configuration for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationMaintenanceWindowStartTime` | string | yes | length 5..5; pattern `^([01][0-9]\|2[0-3]):[0-5][0-9]$` | The start time for the maintenance window. |
| `ApplicationMaintenanceWindowEndTime` | string | yes | length 5..5; pattern `^([01][0-9]\|2[0-3]):[0-5][0-9]$` | The end time for the maintenance window. |

### ApplicationMaintenanceConfigurationUpdate

- Kind: structure
- Describes the updated maintenance configuration for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationMaintenanceWindowStartTimeUpdate` | string | yes | length 5..5; pattern `^([01][0-9]\|2[0-3]):[0-5][0-9]$` | The updated start time for the maintenance window. |

### ApplicationMode

- Kind: enum

| Value | Description |
|---|---|
| `STREAMING` |  |
| `INTERACTIVE` |  |

### ApplicationOperationDescription

- Kind: structure
- Describes the application operation that initiated a snapshot operation. To get information about the application operation, use `DescribeApplicationOperation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationOperationId` | string | no | length 1..64 |  |
| `ApplicationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |

### ApplicationOperationInfo

- Kind: structure
- A description of the aplication operation that provides information about the updates that were made to the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | string | no | length 1..64 |  |
| `OperationId` | string | no | length 1..64 |  |
| `StartTime` | timestamp | no |  | The timestamp that indicates when the operation was created. |
| `EndTime` | timestamp | no |  | The timestamp that indicates when the operation finished. |
| `OperationStatus` | [OperationStatus](shapes-1.md#operationstatus) | no |  |  |

### ApplicationOperationInfoDetails

- Kind: structure
- A description of the application operation that provides information about the updates that were made to the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | string | yes | length 1..64 |  |
| `StartTime` | timestamp | yes |  | The timestamp that indicates when the operation was created. |
| `EndTime` | timestamp | yes |  | The timestamp that indicates when the operation finished. |
| `OperationStatus` | [OperationStatus](shapes-1.md#operationstatus) | yes |  |  |
| `ApplicationVersionChangeDetails` | [ApplicationVersionChangeDetails](shapes-1.md#applicationversionchangedetails) | no |  |  |
| `OperationFailureDetails` | [OperationFailureDetails](shapes-1.md#operationfailuredetails) | no |  |  |

### ApplicationRestoreConfiguration

- Kind: structure
- Specifies the method and snapshot to use when restarting an application using previously saved application state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationRestoreType` | [ApplicationRestoreType](shapes-1.md#applicationrestoretype) | yes |  | Specifies how the application should be restored. |
| `SnapshotName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The identifier of an existing snapshot of application state to use to restart an application. The application uses this value if `RESTORE_FROM_CUSTOM_SNAPSHOT` is specified for the `ApplicationRestoreType`. |
| `SnapshotArn` | string | no | length 1..2048 | The identifier of an existing enhanced snapshot of application state to use to restart an application. The application uses this value if `RESTORE_FROM_CUSTOM_SNAPSHOT` is specified for the `ApplicationRestoreType` and `SnapshotMode` is `ENHANCED_SNAPSHOTS`. |

### ApplicationRestoreType

- Kind: enum

| Value | Description |
|---|---|
| `SKIP_RESTORE_FROM_SNAPSHOT` |  |
| `RESTORE_FROM_LATEST_SNAPSHOT` |  |
| `RESTORE_FROM_CUSTOM_SNAPSHOT` |  |

### ApplicationSnapshotConfiguration

- Kind: structure
- Describes whether snapshots are enabled for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotsEnabled` | boolean | yes |  | Describes whether snapshots are enabled for a Managed Service for Apache Flink application. |
| `SnapshotMode` | [SnapshotMode](shapes-1.md#snapshotmode) | no |  | Specifies the snapshot mode for a Managed Service for Apache Flink application. To use enhanced snapshots, specify `ENHANCED_SNAPSHOTS`. If you don't specify this parameter, the application uses `APPLICATION_SNAPSHOTS_LEGACY`. For more information, see [Enhanced Snapshots](https://docs.aws.amazon.com/managed-flink/latest/java/how-snapshots.html).<br>To use `ENHANCED_SNAPSHOTS`, the application must use Apache Flink version 1.20 or later. |

### ApplicationSnapshotConfigurationDescription

- Kind: structure
- Describes whether snapshots are enabled for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotsEnabled` | boolean | yes |  | Describes whether snapshots are enabled for a Managed Service for Apache Flink application. |
| `SnapshotMode` | [SnapshotMode](shapes-1.md#snapshotmode) | no |  | Describes the snapshot mode of a Managed Service for Apache Flink application. |

### ApplicationSnapshotConfigurationUpdate

- Kind: structure
- Describes updates to whether snapshots are enabled for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotsEnabledUpdate` | boolean | yes |  | Describes updates to whether snapshots are enabled for an application. |
| `SnapshotModeUpdate` | [SnapshotMode](shapes-1.md#snapshotmode) | no |  | Describes updates to the snapshot mode of a Managed Service for Apache Flink application. You can update the snapshot mode from `APPLICATION_SNAPSHOTS_LEGACY` to `ENHANCED_SNAPSHOTS`. You can't use `UpdateApplication` to change the snapshot mode back to `APPLICATION_SNAPSHOTS_LEGACY`.<br>To return to `APPLICATION_SNAPSHOTS_LEGACY`, use `RollbackApplication`. After you update an application that uses `ENHANCED_SNAPSHOTS`, you can't roll it back to `APPLICATION_SNAPSHOTS_LEGACY`.<br>To use `ENHANCED_SNAPSHOTS`, the application must use Apache Flink version 1.20 or later. |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `DELETING` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `READY` |  |
| `RUNNING` |  |
| `UPDATING` |  |
| `AUTOSCALING` |  |
| `FORCE_STOPPING` |  |
| `ROLLING_BACK` |  |
| `MAINTENANCE` |  |
| `ROLLED_BACK` |  |

### ApplicationSummary

- Kind: structure
- Provides application summary information, including the application Amazon Resource Name (ARN), name, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `ApplicationARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the application. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | yes |  | The status of the application. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | Provides the current application version. |
| `RuntimeEnvironment` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | yes |  | The runtime environment for the application. |
| `ApplicationMode` | [ApplicationMode](shapes-1.md#applicationmode) | no |  | For a Managed Service for Apache Flink application, the mode is `STREAMING`. For a Managed Service for Apache Flink Studio notebook, it is `INTERACTIVE`. |

### ApplicationSystemRollbackConfiguration

- Kind: structure
- Describes the system rollback configuration for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackEnabled` | boolean | yes |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |

### ApplicationSystemRollbackConfigurationDescription

- Kind: structure
- Describes the system rollback configuration for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackEnabled` | boolean | yes |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |

### ApplicationSystemRollbackConfigurationUpdate

- Kind: structure
- Describes the system rollback configuration for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackEnabledUpdate` | boolean | yes |  | Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application. |

### ApplicationVersionChangeDetails

- Kind: structure
- Contains information about the version changes that the operation applied to the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationVersionUpdatedFrom` | long | yes | range 1..999999999 | The new version that the application was updated to. |
| `ApplicationVersionUpdatedTo` | long | yes | range 1..999999999 | The version that the operation execution applied to the applicartion. |

### ApplicationVersionSummary

- Kind: structure
- The summary of the application version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationVersionId` | long | yes | range 1..999999999 | The ID of the application version. Managed Service for Apache Flink updates the `ApplicationVersionId` each time you update the application. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | yes |  | The status of the application. |

### ArtifactType

- Kind: enum

| Value | Description |
|---|---|
| `UDF` |  |
| `DEPENDENCY_JAR` |  |

### CSVMappingParameters

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides additional mapping information when the record format uses delimiters, such as CSV. For example, the following sample records use CSV format, where the records use the '\n' as the row delimiter and a comma (",") as the column delimiter:<br>`"name1", "address1"`<br>`"name2", "address2"`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordRowDelimiter` | string | yes | length 1..1024 | The row delimiter. For example, in a CSV format, '\n' is the typical row delimiter. |
| `RecordColumnDelimiter` | string | yes | length 1..1024 | The column delimiter. For example, in a CSV format, a comma (",") is the typical column delimiter. |

### CatalogConfiguration

- Kind: structure
- The configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueDataCatalogConfiguration` | [GlueDataCatalogConfiguration](shapes-1.md#gluedatacatalogconfiguration) | yes |  | The configuration parameters for the default Amazon Glue database. You use this database for Apache Flink SQL queries and table API transforms that you write in a Managed Service for Apache Flink Studio notebook. |

### CatalogConfigurationDescription

- Kind: structure
- The configuration parameters for the default Amazon Glue database. You use this database for Apache Flink SQL queries and table API transforms that you write in a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueDataCatalogConfigurationDescription` | [GlueDataCatalogConfigurationDescription](shapes-1.md#gluedatacatalogconfigurationdescription) | yes |  | The configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook. |

### CatalogConfigurationUpdate

- Kind: structure
- Updates to the configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueDataCatalogConfigurationUpdate` | [GlueDataCatalogConfigurationUpdate](shapes-1.md#gluedatacatalogconfigurationupdate) | yes |  | Updates to the configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook. |

### CheckpointConfiguration

- Kind: structure
- Describes an application's checkpointing configuration. Checkpointing is the process of persisting application state for fault tolerance. For more information, see [Checkpoints for Fault Tolerance](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/dev/datastream/fault-tolerance/checkpointing/#enabling-and-configuring-checkpointing) in the [Apache Flink Documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | yes |  | Describes whether the application uses Managed Service for Apache Flink' default checkpointing behavior. You must set this property to `CUSTOM` in order to set the `CheckpointingEnabled`, `CheckpointInterval`, or `MinPauseBetweenCheckpoints` parameters.<br>Note:<br>If this value is set to `DEFAULT`, the application will use the following values, even if they are set to other values using APIs or application code:<br>- CheckpointingEnabled: true<br>- CheckpointInterval: 60000<br>- MinPauseBetweenCheckpoints: 5000 |
| `CheckpointingEnabled` | boolean | no |  | Describes whether checkpointing is enabled for a Managed Service for Apache Flink application.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointingEnabled` value of `true`, even if this value is set to another value using this API or in application code. |
| `CheckpointInterval` | long | no | range 1.. | Describes the interval in milliseconds between checkpoint operations.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointInterval` value of 60000, even if this value is set to another value using this API or in application code. |
| `MinPauseBetweenCheckpoints` | long | no | range 0.. | Describes the minimum time in milliseconds after a checkpoint operation completes that a new checkpoint operation can start. If a checkpoint operation takes longer than the `CheckpointInterval`, the application otherwise performs continual checkpoint operations. For more information, see [Tuning Checkpointing](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/ops/state/large_state_tuning/#tuning-checkpointing) in the [Apache Flink Documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/).<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `MinPauseBetweenCheckpoints` value of 5000, even if this value is set using this API or in application code. |

### CheckpointConfigurationDescription

- Kind: structure
- Describes checkpointing parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes whether the application uses the default checkpointing behavior in Managed Service for Apache Flink.<br>Note:<br>If this value is set to `DEFAULT`, the application will use the following values, even if they are set to other values using APIs or application code:<br>- CheckpointingEnabled: true<br>- CheckpointInterval: 60000<br>- MinPauseBetweenCheckpoints: 5000 |
| `CheckpointingEnabled` | boolean | no |  | Describes whether checkpointing is enabled for a Managed Service for Apache Flink application.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointingEnabled` value of `true`, even if this value is set to another value using this API or in application code. |
| `CheckpointInterval` | long | no | range 1.. | Describes the interval in milliseconds between checkpoint operations.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointInterval` value of 60000, even if this value is set to another value using this API or in application code. |
| `MinPauseBetweenCheckpoints` | long | no | range 0.. | Describes the minimum time in milliseconds after a checkpoint operation completes that a new checkpoint operation can start.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `MinPauseBetweenCheckpoints` value of 5000, even if this value is set using this API or in application code. |

### CheckpointConfigurationUpdate

- Kind: structure
- Describes updates to the checkpointing parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationTypeUpdate` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes updates to whether the application uses the default checkpointing behavior of Managed Service for Apache Flink. You must set this property to `CUSTOM` in order to set the `CheckpointingEnabled`, `CheckpointInterval`, or `MinPauseBetweenCheckpoints` parameters.<br>Note:<br>If this value is set to `DEFAULT`, the application will use the following values, even if they are set to other values using APIs or application code:<br>- CheckpointingEnabled: true<br>- CheckpointInterval: 60000<br>- MinPauseBetweenCheckpoints: 5000 |
| `CheckpointingEnabledUpdate` | boolean | no |  | Describes updates to whether checkpointing is enabled for an application.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointingEnabled` value of `true`, even if this value is set to another value using this API or in application code. |
| `CheckpointIntervalUpdate` | long | no | range 1.. | Describes updates to the interval in milliseconds between checkpoint operations.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `CheckpointInterval` value of 60000, even if this value is set to another value using this API or in application code. |
| `MinPauseBetweenCheckpointsUpdate` | long | no | range 0.. | Describes updates to the minimum time in milliseconds after a checkpoint operation completes that a new checkpoint operation can start.<br>Note:<br>If `CheckpointConfiguration.ConfigurationType` is `DEFAULT`, the application will use a `MinPauseBetweenCheckpoints` value of 5000, even if this value is set using this API or in application code. |

### CloudWatchLoggingOption

- Kind: structure
- Provides a description of Amazon CloudWatch logging options, including the log stream Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogStreamARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the CloudWatch log to receive application messages. |

### CloudWatchLoggingOptionDescription

- Kind: structure
- Describes the Amazon CloudWatch logging option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingOptionId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the CloudWatch logging option description. |
| `LogStreamARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the CloudWatch log to receive application messages. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The IAM ARN of the role to use to send application messages.<br>Note:<br>Provided for backward compatibility. Applications created with the current API version have an application-level service execution role rather than a resource-level role. |

### CloudWatchLoggingOptionUpdate

- Kind: structure
- Describes the Amazon CloudWatch logging option updates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingOptionId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the CloudWatch logging option to update |
| `LogStreamARNUpdate` | string | no | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the CloudWatch log to receive application messages. |

### CodeContent

- Kind: structure
- Specifies either the application code, or the location of the application code, for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextContent` | string | no | length 0..102400 | The text-format code for a Managed Service for Apache Flink application. |
| `ZipFileContent` | blob | no | length 0..52428800 | The zip-format code for a Managed Service for Apache Flink application. |
| `S3ContentLocation` | [S3ContentLocation](shapes-1.md#s3contentlocation) | no |  | Information about the Amazon S3 bucket that contains the application code. |

### CodeContentDescription

- Kind: structure
- Describes details about the code of a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextContent` | string | no | length 0..102400 | The text-format code |
| `CodeMD5` | string | no | length 128..128 | The checksum that can be used to validate zip-format code. |
| `CodeSize` | long | no | range 0..52428800 | The size in bytes of the application code. Can be used to validate zip-format code. |
| `S3ApplicationCodeLocationDescription` | [S3ApplicationCodeLocationDescription](shapes-1.md#s3applicationcodelocationdescription) | no |  | The S3 bucket Amazon Resource Name (ARN), file key, and object version of the application code stored in Amazon S3. |

### CodeContentType

- Kind: enum

| Value | Description |
|---|---|
| `PLAINTEXT` |  |
| `ZIPFILE` |  |

### CodeContentUpdate

- Kind: structure
- Describes an update to the code of an application. Not supported for Apache Zeppelin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextContentUpdate` | string | no | length 0..102400 | Describes an update to the text code for an application. |
| `ZipFileContentUpdate` | blob | no | length 0..52428800 | Describes an update to the zipped code for an application. |
| `S3ContentLocationUpdate` | [S3ContentLocationUpdate](shapes-1.md#s3contentlocationupdate) | no |  | Describes an update to the location of code for an application. |

### CodeValidationException

- Kind: structure (error, client)
- The user-provided application code (query) is not valid. This can be a simple syntax error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `CUSTOM` |  |

### CustomArtifactConfiguration

- Kind: structure
- Specifies dependency JARs, as well as JAR files that contain user-defined functions (UDF).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactType` | [ArtifactType](shapes-1.md#artifacttype) | yes |  | `UDF` stands for user-defined functions. This type of artifact must be in an S3 bucket. A `DEPENDENCY_JAR` can be in either Maven or an S3 bucket. |
| `S3ContentLocation` | [S3ContentLocation](shapes-1.md#s3contentlocation) | no |  |  |
| `MavenReference` | [MavenReference](shapes-1.md#mavenreference) | no |  | The parameters required to fully specify a Maven reference. |

### CustomArtifactConfigurationDescription

- Kind: structure
- Specifies a dependency JAR or a JAR of user-defined functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactType` | [ArtifactType](shapes-1.md#artifacttype) | no |  | `UDF` stands for user-defined functions. This type of artifact must be in an S3 bucket. A `DEPENDENCY_JAR` can be in either Maven or an S3 bucket. |
| `S3ContentLocationDescription` | [S3ContentLocation](shapes-1.md#s3contentlocation) | no |  |  |
| `MavenReferenceDescription` | [MavenReference](shapes-1.md#mavenreference) | no |  | The parameters that are required to specify a Maven dependency. |

### DeployAsApplicationConfiguration

- Kind: structure
- The information required to deploy a Managed Service for Apache Flink Studio notebook as an application with durable state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ContentLocation` | [S3ContentBaseLocation](shapes-1.md#s3contentbaselocation) | yes |  | The description of an Amazon S3 object that contains the Amazon Data Analytics application, including the Amazon Resource Name (ARN) of the S3 bucket, the name of the Amazon S3 object that contains the data, and the version number of the Amazon S3 object that contains the data. |

### DeployAsApplicationConfigurationDescription

- Kind: structure
- The configuration information required to deploy an Amazon Data Analytics Studio notebook as an application with durable state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ContentLocationDescription` | [S3ContentBaseLocationDescription](shapes-1.md#s3contentbaselocationdescription) | yes |  | The location that holds the data required to specify an Amazon Data Analytics application. |

### DeployAsApplicationConfigurationUpdate

- Kind: structure
- Updates to the configuration information required to deploy an Amazon Data Analytics Studio notebook as an application with durable state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ContentLocationUpdate` | [S3ContentBaseLocationUpdate](shapes-1.md#s3contentbaselocationupdate) | no |  | Updates to the location that holds the data required to specify an Amazon Data Analytics application. |

### DestinationSchema

- Kind: structure
- Describes the data format when records are written to the destination in a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatType` | [RecordFormatType](shapes-1.md#recordformattype) | yes |  | Specifies the format of the records on the output stream. |

### EncryptionConfigurationDescription

- Kind: structure
- Describes the encryption configuration of snapshot data for a snapshot operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | The KMS key used for encryption. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | Specifies the type of key used for encryption. |

### EnvironmentProperties

- Kind: structure
- Describes execution properties for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyGroups` | list<[PropertyGroup](shapes-1.md#propertygroup)> | yes | length 0..50 | Describes the execution property groups. |

### EnvironmentPropertyDescriptions

- Kind: structure
- Describes the execution properties for an Apache Flink runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyGroupDescriptions` | list<[PropertyGroup](shapes-1.md#propertygroup)> | no | length 0..50 | Describes the execution property groups. |

### EnvironmentPropertyUpdates

- Kind: structure
- Describes updates to the execution property groups for a Managed Service for Apache Flink application or a Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyGroups` | list<[PropertyGroup](shapes-1.md#propertygroup)> | yes | length 0..50 | Describes updates to the execution property groups. |

### ErrorInfo

- Kind: structure
- A description of the error that caused an operation to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorString` | string | no | length 1..512 |  |

### FlinkApplicationConfiguration

- Kind: structure
- Describes configuration parameters for a Managed Service for Apache Flink application or a Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckpointConfiguration` | [CheckpointConfiguration](shapes-1.md#checkpointconfiguration) | no |  | Describes an application's checkpointing configuration. Checkpointing is the process of persisting application state for fault tolerance. For more information, see [Checkpoints for Fault Tolerance](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/dev/datastream/fault-tolerance/checkpointing/#enabling-and-configuring-checkpointing) in the [Apache Flink Documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/). |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Describes configuration parameters for Amazon CloudWatch logging for an application. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-1.md#parallelismconfiguration) | no |  | Describes parameters for how an application executes multiple tasks simultaneously. |

### FlinkApplicationConfigurationDescription

- Kind: structure
- Describes configuration parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckpointConfigurationDescription` | [CheckpointConfigurationDescription](shapes-1.md#checkpointconfigurationdescription) | no |  | Describes an application's checkpointing configuration. Checkpointing is the process of persisting application state for fault tolerance. |
| `MonitoringConfigurationDescription` | [MonitoringConfigurationDescription](shapes-1.md#monitoringconfigurationdescription) | no |  | Describes configuration parameters for Amazon CloudWatch logging for an application. |
| `ParallelismConfigurationDescription` | [ParallelismConfigurationDescription](shapes-1.md#parallelismconfigurationdescription) | no |  | Describes parameters for how an application executes multiple tasks simultaneously. |
| `JobPlanDescription` | string | no |  | The job plan for an application. For more information about the job plan, see [Jobs and Scheduling](https://nightlies.apache.org/flink/flink-docs-release-2.3/internals/job_scheduling.html) in the [Apache Flink Documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/). To retrieve the job plan for the application, use the DescribeApplicationRequest$IncludeAdditionalDetails parameter of the DescribeApplication operation. |

### FlinkApplicationConfigurationUpdate

- Kind: structure
- Describes updates to the configuration parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckpointConfigurationUpdate` | [CheckpointConfigurationUpdate](shapes-1.md#checkpointconfigurationupdate) | no |  | Describes updates to an application's checkpointing configuration. Checkpointing is the process of persisting application state for fault tolerance. |
| `MonitoringConfigurationUpdate` | [MonitoringConfigurationUpdate](shapes-1.md#monitoringconfigurationupdate) | no |  | Describes updates to the configuration parameters for Amazon CloudWatch logging for an application. |
| `ParallelismConfigurationUpdate` | [ParallelismConfigurationUpdate](shapes-1.md#parallelismconfigurationupdate) | no |  | Describes updates to the parameters for how an application executes multiple tasks simultaneously. |

### FlinkRunConfiguration

- Kind: structure
- Describes the starting parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowNonRestoredState` | boolean | no |  | When restoring from a snapshot, specifies whether the runtime is allowed to skip a state that cannot be mapped to the new program. This will happen if the program is updated between snapshots to remove stateful parameters, and state data in the snapshot no longer corresponds to valid application data. For more information, see [Allowing Non-Restored State](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/ops/state/savepoints/#allowing-non-restored-state) in the [Apache Flink documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/).<br>Note:<br>This value defaults to `false`. If you update your application without specifying this parameter, `AllowNonRestoredState` will be set to `false`, even if it was previously set to `true`. |

### GlueDataCatalogConfiguration

- Kind: structure
- The configuration of the Glue Data Catalog that you use for Apache Flink SQL queries and table API transforms that you write in an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the database. |

### GlueDataCatalogConfigurationDescription

- Kind: structure
- The configuration of the Glue Data Catalog that you use for Apache Flink SQL queries and table API transforms that you write in an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the database. |

### GlueDataCatalogConfigurationUpdate

- Kind: structure
- Updates to the configuration of the Glue Data Catalog that you use for SQL queries that you write in a Managed Service for Apache Flink Studio notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The updated Amazon Resource Name (ARN) of the database. |

### InputLambdaProcessor

- Kind: structure
- An object that contains the Amazon Resource Name (ARN) of the Amazon Lambda function that is used to preprocess records in the stream in a SQL-based Kinesis Data Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the Amazon Lambda function that operates on records in the stream.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see [Example ARNs: Amazon Lambda](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-lambda) |

### InputLambdaProcessorDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, an object that contains the Amazon Resource Name (ARN) of the Amazon Lambda function that is used to preprocess records in the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the Amazon Lambda function that is used to preprocess the records in the stream.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see [Example ARNs: Amazon Lambda](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-lambda) |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that is used to access the Amazon Lambda function.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### InputLambdaProcessorUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, represents an update to the InputLambdaProcessor that is used to preprocess the records in the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the new Amazon Lambda function that is used to preprocess the records in the stream.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see [Example ARNs: Amazon Lambda](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-lambda) |

### InputParallelism

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the number of in-application streams to create for a given streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 1..64 | The number of in-application streams to create. |

### InputParallelismUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides updates to the parallelism count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountUpdate` | integer | yes | range 1..64 | The number of in-application streams to create for the specified streaming source. |

### InputProcessingConfiguration

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes a processor that is used to preprocess the records in the stream before being processed by your application code. Currently, the only input processor available is [Amazon Lambda](https://docs.aws.amazon.com/lambda/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessor` | [InputLambdaProcessor](shapes-1.md#inputlambdaprocessor) | yes |  | The InputLambdaProcessor that is used to preprocess the records in the stream before being processed by your application code. |

### InputProcessingConfigurationDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides the configuration information about an input processor. Currently, the only input processor available is [Amazon Lambda](https://docs.aws.amazon.com/lambda/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessorDescription` | [InputLambdaProcessorDescription](shapes-1.md#inputlambdaprocessordescription) | no |  | Provides configuration information about the associated InputLambdaProcessorDescription |

### InputProcessingConfigurationUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes updates to an InputProcessingConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessorUpdate` | [InputLambdaProcessorUpdate](shapes-1.md#inputlambdaprocessorupdate) | yes |  | Provides update information for an InputLambdaProcessor. |

### InputSchemaUpdate

- Kind: structure
- Describes updates for an SQL-based Kinesis Data Analytics application's input schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatUpdate` | [RecordFormat](shapes-1.md#recordformat) | no |  | Specifies the format of the records on the streaming source. |
| `RecordEncodingUpdate` | string | no | length 5..5; pattern `^UTF-8$` | Specifies the encoding of the records in the streaming source; for example, UTF-8. |
| `RecordColumnUpdates` | list<[RecordColumn](shapes-1.md#recordcolumn)> | no | length 1..1000 | A list of `RecordColumn` objects. Each object describes the mapping of the streaming source element to the corresponding column in the in-application stream. |

### InputStartingPosition

- Kind: enum

| Value | Description |
|---|---|
| `NOW` |  |
| `TRIM_HORIZON` |  |
| `LAST_STOPPED_POINT` |  |

### InputStartingPositionConfiguration

- Kind: structure
- Describes the point at which the application reads from the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputStartingPosition` | [InputStartingPosition](shapes-1.md#inputstartingposition) | no |  | The starting position on the stream.<br>- `NOW` - Start reading just after the most recent record in the stream, and start at the request timestamp that the customer issued.<br>- `TRIM_HORIZON` - Start reading at the last untrimmed record in the stream, which is the oldest record available in the stream. This option is not available for an Amazon Kinesis Data Firehose delivery stream.<br>- `LAST_STOPPED_POINT` - Resume reading from where the application last stopped reading. |

### InputUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes updates to a specific input configuration (identified by the `InputId` of an application).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The input ID of the application input to be updated. |
| `NamePrefixUpdate` | string | no | length 1..32; pattern `^[^-\s<>&]*$` | The name prefix for in-application streams that Kinesis Data Analytics creates for the specific streaming source. |
| `InputProcessingConfigurationUpdate` | [InputProcessingConfigurationUpdate](shapes-1.md#inputprocessingconfigurationupdate) | no |  | Describes updates to an InputProcessingConfiguration. |
| `KinesisStreamsInputUpdate` | [KinesisStreamsInputUpdate](shapes-1.md#kinesisstreamsinputupdate) | no |  | If a Kinesis data stream is the streaming source to be updated, provides an updated stream Amazon Resource Name (ARN). |
| `KinesisFirehoseInputUpdate` | [KinesisFirehoseInputUpdate](shapes-1.md#kinesisfirehoseinputupdate) | no |  | If a Kinesis Data Firehose delivery stream is the streaming source to be updated, provides an updated stream ARN. |
| `InputSchemaUpdate` | [InputSchemaUpdate](shapes-1.md#inputschemaupdate) | no |  | Describes the data format on the streaming source, and how record elements on the streaming source map to columns of the in-application stream that is created. |
| `InputParallelismUpdate` | [InputParallelismUpdate](shapes-1.md#inputparallelismupdate) | no |  | Describes the parallelism updates (the number of in-application streams Kinesis Data Analytics creates for the specific streaming source). |

### InvalidApplicationConfigurationException

- Kind: structure (error, client)
- The user-provided application configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidArgumentException

- Kind: structure (error, client)
- The specified input parameter value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- The request JSON is not valid for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### JSONMappingParameters

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides additional mapping information when JSON is the record format on the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordRowPath` | string | yes | length 1..65535; pattern `^(?=^\$)(?=^\S+$).*$` | The path to the top-level parent that contains the records. |

### KeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KEY` |  |
| `CUSTOMER_MANAGED_KEY` |  |

### KinesisFirehoseInput

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, identifies a Kinesis Data Firehose delivery stream as the streaming source. You provide the delivery stream's Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the delivery stream. |

### KinesisFirehoseInputDescription

- Kind: structure
- Describes the Amazon Kinesis Data Firehose delivery stream that is configured as the streaming source in the application input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the delivery stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics assumes to access the stream.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### KinesisFirehoseInputUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, when updating application input configuration, provides information about a Kinesis Data Firehose delivery stream as the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the input delivery stream to read. |

### KinesisFirehoseOutput

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, when configuring application output, identifies a Kinesis Data Firehose delivery stream as the destination. You provide the stream Amazon Resource Name (ARN) of the delivery stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the destination delivery stream to write to. |

### KinesisFirehoseOutputDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application's output, describes the Kinesis Data Firehose delivery stream that is configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the delivery stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics can assume to access the stream.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### KinesisFirehoseOutputUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, when updating an output configuration using the UpdateApplication operation, provides information about a Kinesis Data Firehose delivery stream that is configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the delivery stream to write to. |

### KinesisStreamsInput

- Kind: structure
- Identifies a Kinesis data stream as the streaming source. You provide the stream's Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the input Kinesis data stream to read. |

### KinesisStreamsInputDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the Kinesis data stream that is configured as the streaming source in the application input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the Kinesis data stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics can assume to access the stream.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### KinesisStreamsInputUpdate

- Kind: structure
- When you update the input configuration for a SQL-based Kinesis Data Analytics application, provides information about a Kinesis stream as the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the input Kinesis data stream to read. |

### KinesisStreamsOutput

- Kind: structure
- When you configure a SQL-based Kinesis Data Analytics application's output, identifies a Kinesis data stream as the destination. You provide the stream Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the destination Kinesis data stream to write to. |

### KinesisStreamsOutputDescription

- Kind: structure
- For an SQL-based Kinesis Data Analytics application's output, describes the Kinesis data stream that is configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the Kinesis data stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics can assume to access the stream.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### KinesisStreamsOutputUpdate

- Kind: structure
- When you update a SQL-based Kinesis Data Analytics application's output configuration using the UpdateApplication operation, provides information about a Kinesis data stream that is configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the Kinesis data stream where you want to write the output. |

### LambdaOutput

- Kind: structure
- When you configure a SQL-based Kinesis Data Analytics application's output, identifies an Amazon Lambda function as the destination. You provide the function Amazon Resource Name (ARN) of the Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the destination Lambda function to write to.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see [Example ARNs: Amazon Lambda](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-lambda) |

### LambdaOutputDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application's output, describes the Amazon Lambda function that is configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the destination Lambda function. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics can assume to write to the destination function.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### LambdaOutputUpdate

- Kind: structure
- When you update an SQL-based Kinesis Data Analytics application's output configuration using the UpdateApplication operation, provides information about an Amazon Lambda function that is configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the destination Amazon Lambda function.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see [Example ARNs: Amazon Lambda](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-lambda) |

### LimitExceededException

- Kind: structure (error, client)
- The number of allowed resources has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |
| `DEBUG` |  |

### MappingParameters

- Kind: structure
- When you configure a SQL-based Kinesis Data Analytics application's input at the time of creating or updating an application, provides additional mapping information specific to the record format (such as JSON, CSV, or record fields delimited by some delimiter) on the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JSONMappingParameters` | [JSONMappingParameters](shapes-1.md#jsonmappingparameters) | no |  | Provides additional mapping information when JSON is the record format on the streaming source. |
| `CSVMappingParameters` | [CSVMappingParameters](shapes-1.md#csvmappingparameters) | no |  | Provides additional mapping information when the record format uses delimiters (for example, CSV). |

### MavenReference

- Kind: structure
- The information required to specify a Maven reference. You can use Maven references to specify dependency JAR files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The group ID of the Maven reference. |
| `ArtifactId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The artifact ID of the Maven reference. |
| `Version` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The version of the Maven reference. |

### MetricsLevel

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION` |  |
| `TASK` |  |
| `OPERATOR` |  |
| `PARALLELISM` |  |

### MonitoringConfiguration

- Kind: structure
- Describes configuration parameters for Amazon CloudWatch logging for an application. For more information about CloudWatch logging, see [Monitoring](https://docs.aws.amazon.com/kinesisanalytics/latest/java/monitoring-overview.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | yes |  | Describes whether to use the default CloudWatch logging configuration for an application. You must set this property to `CUSTOM` in order to set the `LogLevel` or `MetricsLevel` parameters. |
| `MetricsLevel` | [MetricsLevel](shapes-1.md#metricslevel) | no |  | Describes the granularity of the CloudWatch Logs for an application. The `Parallelism` level is not recommended for applications with a Parallelism over 64 due to excessive costs. |
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | no |  | Describes the verbosity of the CloudWatch Logs for an application. |

### MonitoringConfigurationDescription

- Kind: structure
- Describes configuration parameters for CloudWatch logging for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes whether to use the default CloudWatch logging configuration for an application. |
| `MetricsLevel` | [MetricsLevel](shapes-1.md#metricslevel) | no |  | Describes the granularity of the CloudWatch Logs for an application. |
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | no |  | Describes the verbosity of the CloudWatch Logs for an application. |

### MonitoringConfigurationUpdate

- Kind: structure
- Describes updates to configuration parameters for Amazon CloudWatch logging for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationTypeUpdate` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes updates to whether to use the default CloudWatch logging configuration for an application. You must set this property to `CUSTOM` in order to set the `LogLevel` or `MetricsLevel` parameters. |
| `MetricsLevelUpdate` | [MetricsLevel](shapes-1.md#metricslevel) | no |  | Describes updates to the granularity of the CloudWatch Logs for an application. The `Parallelism` level is not recommended for applications with a Parallelism over 64 due to excessive costs. |
| `LogLevelUpdate` | [LogLevel](shapes-1.md#loglevel) | no |  | Describes updates to the verbosity of the CloudWatch Logs for an application. |

### OperationFailureDetails

- Kind: structure
- Provides a description of the operation failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackOperationId` | string | no | length 1..64 | The rollback operation ID of the system-rollback operation that executed due to failure in the current operation. |
| `ErrorInfo` | [ErrorInfo](shapes-1.md#errorinfo) | no |  |  |

### OperationStatus

- Kind: enum
- The status of the operation.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CANCELLED` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |

### Output

- Kind: structure
- Describes a SQL-based Kinesis Data Analytics application's output configuration, in which you identify an in-application stream and a destination where you want the in-application stream data to be written. The destination can be a Kinesis data stream or a Kinesis Data Firehose delivery stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..32; pattern `^[^-\s<>&]*$` | The name of the in-application stream. |
| `KinesisStreamsOutput` | [KinesisStreamsOutput](shapes-1.md#kinesisstreamsoutput) | no |  | Identifies a Kinesis data stream as the destination. |
| `KinesisFirehoseOutput` | [KinesisFirehoseOutput](shapes-1.md#kinesisfirehoseoutput) | no |  | Identifies a Kinesis Data Firehose delivery stream as the destination. |
| `LambdaOutput` | [LambdaOutput](shapes-1.md#lambdaoutput) | no |  | Identifies an Amazon Lambda function as the destination. |
| `DestinationSchema` | [DestinationSchema](shapes-1.md#destinationschema) | yes |  | Describes the data format when records are written to the destination. |

### OutputDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the application output configuration, which includes the in-application stream name and the destination where the stream data is written. The destination can be a Kinesis data stream or a Kinesis Data Firehose delivery stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | A unique identifier for the output configuration. |
| `Name` | string | no | length 1..32; pattern `^[^-\s<>&]*$` | The name of the in-application stream that is configured as output. |
| `KinesisStreamsOutputDescription` | [KinesisStreamsOutputDescription](shapes-1.md#kinesisstreamsoutputdescription) | no |  | Describes the Kinesis data stream that is configured as the destination where output is written. |
| `KinesisFirehoseOutputDescription` | [KinesisFirehoseOutputDescription](shapes-1.md#kinesisfirehoseoutputdescription) | no |  | Describes the Kinesis Data Firehose delivery stream that is configured as the destination where output is written. |
| `LambdaOutputDescription` | [LambdaOutputDescription](shapes-1.md#lambdaoutputdescription) | no |  | Describes the Lambda function that is configured as the destination where output is written. |
| `DestinationSchema` | [DestinationSchema](shapes-1.md#destinationschema) | no |  | The data format used for writing data to the destination. |

### OutputUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes updates to the output configuration identified by the `OutputId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Identifies the specific output configuration that you want to update. |
| `NameUpdate` | string | no | length 1..32; pattern `^[^-\s<>&]*$` | If you want to specify a different in-application stream for this output configuration, use this field to specify the new in-application stream name. |
| `KinesisStreamsOutputUpdate` | [KinesisStreamsOutputUpdate](shapes-1.md#kinesisstreamsoutputupdate) | no |  | Describes a Kinesis data stream as the destination for the output. |
| `KinesisFirehoseOutputUpdate` | [KinesisFirehoseOutputUpdate](shapes-1.md#kinesisfirehoseoutputupdate) | no |  | Describes a Kinesis Data Firehose delivery stream as the destination for the output. |
| `LambdaOutputUpdate` | [LambdaOutputUpdate](shapes-1.md#lambdaoutputupdate) | no |  | Describes an Amazon Lambda function as the destination for the output. |
| `DestinationSchemaUpdate` | [DestinationSchema](shapes-1.md#destinationschema) | no |  | Describes the data format when records are written to the destination. |

### ParallelismConfiguration

- Kind: structure
- Describes parameters for how a Managed Service for Apache Flink application executes multiple tasks simultaneously. For more information about parallelism, see [Parallel Execution](https://nightlies.apache.org/flink/flink-docs-release-2.3/dev/parallel.html) in the [Apache Flink Documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | yes |  | Describes whether the application uses the default parallelism for the Managed Service for Apache Flink service. You must set this property to `CUSTOM` in order to change your application's `AutoScalingEnabled`, `Parallelism`, or `ParallelismPerKPU` properties. |
| `Parallelism` | integer | no | range 1.. | Describes the initial number of parallel tasks that a Managed Service for Apache Flink application can perform. If `AutoScalingEnabled` is set to True, Managed Service for Apache Flink increases the `CurrentParallelism` value in response to application load. The service can increase the `CurrentParallelism` value up to the maximum parallelism, which is `ParalellismPerKPU` times the maximum KPUs for the application. The maximum KPUs for an application is 64 by default, and can be increased by requesting a limit increase. If application load is reduced, the service can reduce the `CurrentParallelism` value down to the `Parallelism` setting. |
| `ParallelismPerKPU` | integer | no | range 1.. | Describes the number of parallel tasks that a Managed Service for Apache Flink application can perform per Kinesis Processing Unit (KPU) used by the application. For more information about KPUs, see [Amazon Managed Service for Apache Flink Pricing](http://aws.amazon.com/kinesis/data-analytics/pricing/). |
| `AutoScalingEnabled` | boolean | no |  | Describes whether the Managed Service for Apache Flink service can increase the parallelism of the application in response to increased throughput. |

### ParallelismConfigurationDescription

- Kind: structure
- Describes parameters for how a Managed Service for Apache Flink application executes multiple tasks simultaneously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes whether the application uses the default parallelism for the Managed Service for Apache Flink service. |
| `Parallelism` | integer | no | range 1.. | Describes the initial number of parallel tasks that a Managed Service for Apache Flink application can perform. If `AutoScalingEnabled` is set to True, then Managed Service for Apache Flink can increase the `CurrentParallelism` value in response to application load. The service can increase `CurrentParallelism` up to the maximum parallelism, which is `ParalellismPerKPU` times the maximum KPUs for the application. The maximum KPUs for an application is 64 by default, and can be increased by requesting a limit increase. If application load is reduced, the service can reduce the `CurrentParallelism` value down to the `Parallelism` setting. |
| `ParallelismPerKPU` | integer | no | range 1.. | Describes the number of parallel tasks that a Managed Service for Apache Flink application can perform per Kinesis Processing Unit (KPU) used by the application. |
| `CurrentParallelism` | integer | no | range 1.. | Describes the current number of parallel tasks that a Managed Service for Apache Flink application can perform. If `AutoScalingEnabled` is set to True, Managed Service for Apache Flink can increase this value in response to application load. The service can increase this value up to the maximum parallelism, which is `ParalellismPerKPU` times the maximum KPUs for the application. The maximum KPUs for an application is 32 by default, and can be increased by requesting a limit increase. If application load is reduced, the service can reduce the `CurrentParallelism` value down to the `Parallelism` setting. |
| `AutoScalingEnabled` | boolean | no |  | Describes whether the Managed Service for Apache Flink service can increase the parallelism of the application in response to increased throughput. |

### ParallelismConfigurationUpdate

- Kind: structure
- Describes updates to parameters for how an application executes multiple tasks simultaneously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationTypeUpdate` | [ConfigurationType](shapes-1.md#configurationtype) | no |  | Describes updates to whether the application uses the default parallelism for the Managed Service for Apache Flink service, or if a custom parallelism is used. You must set this property to `CUSTOM` in order to change your application's `AutoScalingEnabled`, `Parallelism`, or `ParallelismPerKPU` properties. |
| `ParallelismUpdate` | integer | no | range 1.. | Describes updates to the initial number of parallel tasks an application can perform. If `AutoScalingEnabled` is set to True, then Managed Service for Apache Flink can increase the `CurrentParallelism` value in response to application load. The service can increase `CurrentParallelism` up to the maximum parallelism, which is `ParalellismPerKPU` times the maximum KPUs for the application. The maximum KPUs for an application is 32 by default, and can be increased by requesting a limit increase. If application load is reduced, the service will reduce `CurrentParallelism` down to the `Parallelism` setting. |
| `ParallelismPerKPUUpdate` | integer | no | range 1.. | Describes updates to the number of parallel tasks an application can perform per Kinesis Processing Unit (KPU) used by the application. |
| `AutoScalingEnabledUpdate` | boolean | no |  | Describes updates to whether the Managed Service for Apache Flink service can increase the parallelism of a Managed Service for Apache Flink application in response to increased throughput. |

### PropertyGroup

- Kind: structure
- Property key-value pairs passed into an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyGroupId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Describes the key of an application execution property key-value pair. |
| `PropertyMap` | map<string, string> | yes | length 1..50 | Describes the value of an application execution property key-value pair. |

### RecordColumn

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the mapping of each data element in the streaming source to the corresponding column in the in-application stream.<br>Also used to describe the format of the reference data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[^-\s<>&]*$` | The name of the column that is created in the in-application input stream or reference table. |
| `Mapping` | string | no | length 0..65535 | A reference to the data element in the streaming input or the reference data source. |
| `SqlType` | string | yes | length 1..100 | The type of column created in the in-application input stream or reference table. |

### RecordFormat

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the record format and relevant mapping information that should be applied to schematize the records on the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatType` | [RecordFormatType](shapes-1.md#recordformattype) | yes |  | The type of record format. |
| `MappingParameters` | [MappingParameters](shapes-1.md#mappingparameters) | no |  | When you configure application input at the time of creating or updating an application, provides additional mapping information specific to the record format (such as JSON, CSV, or record fields delimited by some delimiter) on the streaming source. |

### RecordFormatType

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `CSV` |  |

### ResourceInUseException

- Kind: structure (error, client)
- The application or snapshot is not available for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified application, snapshot, or snapshot operation can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceProvisionedThroughputExceededException

- Kind: structure (error, client)
- Discovery failed to get a record from the streaming source because of the Kinesis Streams `ProvisionedThroughputExceededException`. For more information, see [GetRecords](http://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html) in the Amazon Kinesis Streams API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RunConfigurationDescription

- Kind: structure
- Describes the starting properties for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationRestoreConfigurationDescription` | [ApplicationRestoreConfiguration](shapes-1.md#applicationrestoreconfiguration) | no |  | Describes the restore behavior of a restarting application. |
| `FlinkRunConfigurationDescription` | [FlinkRunConfiguration](shapes-1.md#flinkrunconfiguration) | no |  |  |

### RunConfigurationUpdate

- Kind: structure
- Describes the updates to the starting parameters for a Managed Service for Apache Flink application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlinkRunConfiguration` | [FlinkRunConfiguration](shapes-1.md#flinkrunconfiguration) | no |  | Describes the starting parameters for a Managed Service for Apache Flink application. |
| `ApplicationRestoreConfiguration` | [ApplicationRestoreConfiguration](shapes-1.md#applicationrestoreconfiguration) | no |  | Describes updates to the restore behavior of a restarting application. |

### RuntimeEnvironment

- Kind: enum

| Value | Description |
|---|---|
| `SQL-1_0` |  |
| `FLINK-1_6` |  |
| `FLINK-1_8` |  |
| `ZEPPELIN-FLINK-1_0` |  |
| `FLINK-1_11` |  |
| `FLINK-1_13` |  |
| `ZEPPELIN-FLINK-2_0` |  |
| `FLINK-1_15` |  |
| `ZEPPELIN-FLINK-3_0` |  |
| `FLINK-1_18` |  |
| `FLINK-1_19` |  |
| `FLINK-1_20` |  |
| `FLINK-2_2` |  |
| `FLINK-2_3` |  |

### S3ApplicationCodeLocationDescription

- Kind: structure
- Describes the location of an application's code stored in an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) for the S3 bucket containing the application code. |
| `FileKey` | string | yes | length 1..1024 | The file key for the object containing the application code. |
| `ObjectVersion` | string | no | length 0..1024 | The version of the object containing the application code. |

### S3Configuration

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides a description of an Amazon S3 data source, including the Amazon Resource Name (ARN) of the S3 bucket and the name of the Amazon S3 object that contains the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the S3 bucket that contains the data. |
| `FileKey` | string | yes | length 1..1024 | The name of the object that contains the data. |

### S3ContentBaseLocation

- Kind: structure
- The S3 bucket that holds the application information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `BasePath` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/!-_.*'()]+$` | The base path for the S3 bucket. |

### S3ContentBaseLocationDescription

- Kind: structure
- The description of the S3 base location that holds the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `BasePath` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/!-_.*'()]+$` | The base path for the S3 bucket. |

### S3ContentBaseLocationUpdate

- Kind: structure
- The information required to update the S3 base location that holds the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARNUpdate` | string | no | length 1..2048; pattern `^arn:` | The updated Amazon Resource Name (ARN) of the S3 bucket. |
| `BasePathUpdate` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/!-_.*'()]+$` | The updated S3 bucket path. |

### S3ContentLocation

- Kind: structure
- For a Managed Service for Apache Flink application provides a description of an Amazon S3 object, including the Amazon Resource Name (ARN) of the S3 bucket, the name of the Amazon S3 object that contains the data, and the version number of the Amazon S3 object that contains the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) for the S3 bucket containing the application code. |
| `FileKey` | string | yes | length 1..1024 | The file key for the object containing the application code. |
| `ObjectVersion` | string | no | length 0..1024 | The version of the object containing the application code. |

### S3ContentLocationUpdate

- Kind: structure
- Describes an update for the Amazon S3 code content location for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARNUpdate` | string | no | length 1..2048; pattern `^arn:` | The new Amazon Resource Name (ARN) for the S3 bucket containing the application code. |
| `FileKeyUpdate` | string | no | length 1..1024 | The new file key for the object containing the application code. |
| `ObjectVersionUpdate` | string | no | length 0..1024 | The new version of the object containing the application code. |

### S3PrefixLocation

- Kind: structure
- Specifies an Amazon S3 bucket and key prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the Amazon S3 bucket. |
| `KeyPrefix` | string | yes | length 1..200 | The key prefix in the Amazon S3 bucket. |

### S3ReferenceDataSource

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, identifies the Amazon S3 bucket and object that contains the reference data.<br>A SQL-based Kinesis Data Analytics application loads reference data only once. If the data changes, you call the UpdateApplication operation to trigger reloading of data into your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | no | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKey` | string | no | length 1..1024 | The object key name containing the reference data. |

### S3ReferenceDataSourceDescription

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, provides the bucket name and object key name that stores the reference data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKey` | string | yes | length 1..1024 | Amazon S3 object key name. |
| `ReferenceRoleARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the IAM role that Kinesis Data Analytics can assume to read the Amazon S3 object on your behalf to populate the in-application reference table.<br>Note:<br>Provided for backward compatibility. Applications that are created with the current API version have an application-level service execution role rather than a resource-level role. |

### S3ReferenceDataSourceUpdate

- Kind: structure
- For a SQL-based Kinesis Data Analytics application, describes the Amazon S3 bucket name and object key name for an in-application reference table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARNUpdate` | string | no | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKeyUpdate` | string | no | length 1..1024 | The object key name. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service cannot complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SnapshotEncryptionConfiguration

- Kind: structure
- Specifies the encryption configuration of snapshot data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | The KMS key used for encryption. `KeyId` is used only when `KeyType` is `CUSTOMER_MANAGED_KEY`. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | Specifies the type of key used for encryption. |

### SnapshotErrorInfo

- Kind: structure
- A description of the error that caused a snapshot operation to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..512 | The error code that identifies the cause of the failure. |
| `ErrorString` | string | no | length 1..512 | An error message that is returned when an operation fails. |

### SnapshotFormat

- Kind: enum

| Value | Description |
|---|---|
| `CANONICAL` |  |

### SnapshotInitiator

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |

### SnapshotInitiatorOperation

- Kind: enum

| Value | Description |
|---|---|
| `CreateSnapshot` |  |
| `ImportSnapshot` |  |
| `SystemCreateSnapshot` |  |

### SnapshotMode

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION_SNAPSHOTS_LEGACY` |  |
| `ENHANCED_SNAPSHOTS` |  |

### SnapshotOperation

- Kind: enum

| Value | Description |
|---|---|
| `CreateSnapshot` |  |
| `DeleteSnapshot` |  |
| `ImportSnapshot` |  |
| `ExportSnapshot` |  |
| `SystemCreateSnapshot` |  |

### SnapshotOperationFailureDetails

- Kind: structure
- Provides a description of the snapshot operation failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorInfo` | [SnapshotErrorInfo](shapes-1.md#snapshoterrorinfo) | no |  | A description of the error that caused the snapshot operation to fail. |

### SnapshotOperationS3PrefixLocation

- Kind: structure
- Describes an Amazon S3 bucket and key prefix for a snapshot operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the Amazon S3 bucket. |
| `KeyPrefix` | string | yes | length 1..200 | The key prefix in the Amazon S3 bucket that you specified in the request. |
| `ExportedPrefix` | string | no | length 1..200 | The full key prefix that the exported snapshot data was written to. This value includes the unique prefix that Managed Service for Apache Flink appends to `KeyPrefix`. This field is present only after an `ExportSnapshot` operation completes successfully. |

### SnapshotOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |
| `CANCELLED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
