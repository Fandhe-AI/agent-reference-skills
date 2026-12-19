---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json
---

# Managed Streaming for Kafka data types (kafka) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kafka`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json#L273-L286 (shape `AssessmentType`, lines 273-286 of the model file, verbatim):

```json
    "com.amazonaws.kafka#AssessmentType": {
      "type": "enum",
      "members": {
        "UPDATE_BROKER_TYPE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "UPDATE_BROKER_TYPE"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The type of assessment to perform.</p>"
      }
    },
```

## Options / Props

### AmazonMskCluster

- Kind: structure
- Details of an Amazon MSK Cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MskClusterArn` | string | yes |  | The Amazon Resource Name (ARN) of an Amazon MSK cluster. |

### ApacheKafkaCluster

- Kind: structure
- Details of an Apache Kafka Cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApacheKafkaClusterId` | string | yes |  | The ID of the Apache Kafka cluster. |
| `BootstrapBrokerString` | string | yes |  | The bootstrap broker string of the Apache Kafka cluster. |

### AssessmentFinding

- Kind: structure
- A single finding from an assessment, describing a specific issue or observation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | [FindingCategory](shapes-1.md#findingcategory) | yes |  | The category of this finding. |
| `FindingId` | string | yes |  | A deterministic content-based identifier for this finding. Generated from hash(category + resource + check_type). The same resource with the same problem always produces the same findingId across assessment runs. |
| `Message` | string | yes |  | Human-readable description of what is wrong, why it matters, and what to do. |
| `Remediation` | [FindingRemediation](shapes-1.md#findingremediation) | no |  | Guidance for resolving this finding. Absent when no specific remediation applies. |
| `Resource` | string | no |  | The specific resource affected (e.g., topic name). Absent for cluster-level findings. |
| `Severity` | [FindingSeverity](shapes-1.md#findingseverity) | yes |  | The severity of this finding. |

### AssessmentInfo

- Kind: structure
- Summary information about an assessment, returned by ListAssessments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the assessment. |
| `AssessmentType` | [AssessmentType](shapes-1.md#assessmenttype) | no |  | The type of assessment. |
| `ClusterArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the cluster that was assessed. |
| `CreationTime` | timestamp | no |  | The time when the assessment was created. |
| `Status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The current status of the assessment. |
| `Tags` | map<string, string> | no |  | The tags attached to the assessment. |

### AssessmentParameters

- Kind: structure
- Type-specific parameters for the assessment. All fields are optional.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetInstanceType` | string | no | length 0..256 | The target instance type to assess against (for example, express.m7g.large). Optional: when omitted, the assessment reports a recommended instance type as a CAPACITY finding. Supply it to assess readiness for a specific instance type. |

### AssessmentStatus

- Kind: enum
- The lifecycle status of an assessment.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `DELETING` |  |

### AssessmentSummary

- Kind: structure
- Summary of assessment findings broken down by category and severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByCategory` | map<string, integer> | no |  | Count of findings grouped by category. |
| `BySeverity` | map<string, integer> | no |  | Count of findings grouped by severity. |
| `FindingsCapped` | boolean | no |  | True when the assessment detected more findings than it stores. Resolve the reported findings and re-run the assessment to surface the remaining ones. |
| `HasBlockingFindings` | boolean | no |  | True when the assessment detected at least one ERROR-severity finding. ERROR findings block the migration until resolved. |
| `TotalFindings` | integer | no |  | The total number of findings detected by the assessment, including any findings beyond the stored-findings cap. |

### AssessmentType

- Kind: enum
- The type of assessment to perform.

| Value | Description |
|---|---|
| `UPDATE_BROKER_TYPE` |  |

### AuthorizerLogs

- Kind: structure
- The authorizer logs configuration for this MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [CloudWatchLogs](shapes-1.md#cloudwatchlogs) | no |  | Details of the CloudWatch Logs destination for authorizer logs. |
| `Firehose` | [Firehose](shapes-1.md#firehose) | no |  | Details of the Kinesis Data Firehose delivery stream that is the destination for authorizer logs. |
| `S3` | [S3](shapes-1.md#s3) | no |  | Details of the Amazon S3 destination for authorizer logs. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### BrokerAZDistribution

- Kind: enum
- The distribution of broker nodes across Availability Zones. This is an optional parameter. If you don't specify it, Amazon MSK gives it the value DEFAULT. You can also explicitly set this parameter to the value DEFAULT. No other values are currently allowed.<br>Amazon MSK distributes the broker nodes evenly across the Availability Zones that correspond to the subnets you provide when you create the cluster.

| Value | Description |
|---|---|
| `DEFAULT` |  |

### BrokerCountUpdateInfo

- Kind: structure
- Information regarding UpdateBrokerCount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedBrokerIds` | list<double> | no |  | Kafka Broker IDs of brokers being created. |
| `DeletedBrokerIds` | list<double> | no |  | Kafka Broker IDs of brokers being deleted. |

### BrokerEBSVolumeInfo

- Kind: structure
- Specifies the EBS volume upgrade information. The broker identifier must be set to the keyword ALL. This means the changes apply to all the brokers in the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KafkaBrokerNodeId` | string | yes |  | The ID of the broker to update. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-1.md#provisionedthroughput) | no |  | EBS volume provisioned throughput information. |
| `VolumeSizeGB` | integer | no |  | Size of the EBS volume to update. |

### BrokerLogs

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [CloudWatchLogs](shapes-1.md#cloudwatchlogs) | no |  |  |
| `Firehose` | [Firehose](shapes-1.md#firehose) | no |  |  |
| `S3` | [S3](shapes-1.md#s3) | no |  |  |

### BrokerNodeInfo

- Kind: structure
- BrokerNodeInfo

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedENIId` | string | no |  | The attached elastic network interface of the broker. |
| `BrokerId` | double | no |  | The ID of the broker. |
| `BrokerNodeType` | [BrokerNodeType](shapes-1.md#brokernodetype) | no |  | Whether this broker is a Standard broker or an Express broker. While an UpdateBrokerType operation upgrades a cluster in place from Standard brokers to Express brokers, the cluster contains brokers of both types and this field tells them apart. |
| `ClientSubnet` | string | no |  | The client subnet to which this broker node belongs. |
| `ClientVpcIpAddress` | string | no |  | The virtual private cloud (VPC) of the client. |
| `CurrentBrokerSoftwareInfo` | [BrokerSoftwareInfo](shapes-1.md#brokersoftwareinfo) | no |  | Information about the version of software currently deployed on the Apache Kafka brokers in the cluster. |
| `Endpoints` | list<string> | no |  | Endpoints for accessing the broker. |

### BrokerNodeType

- Kind: enum
- The broker type of an individual broker node. STANDARD: a Standard broker. EXPRESS: an Express broker. A cluster contains brokers of both types while an UpdateBrokerType operation upgrades it in place from Standard brokers to Express brokers.

| Value | Description |
|---|---|
| `STANDARD` |  |
| `EXPRESS` |  |

### BrokerSoftwareInfo

- Kind: structure
- Information about the current software installed on the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the configuration used for the cluster. This field isn't visible in this preview release. |
| `ConfigurationRevision` | long | no |  | The revision of the configuration to use. This field isn't visible in this preview release. |
| `KafkaVersion` | string | no |  | The version of Apache Kafka. |

### Catalog

- Kind: structure
- Configuration of the AWS Glue Data Catalog and S3 Tables warehouse used by the Apache Iceberg destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogArn` | string | no |  | The Amazon Resource Name (ARN) of the federated AWS Glue Data Catalog that projects the S3 Tables bucket. If omitted, MSK derives the catalog ARN from warehouseLocation. |
| `WarehouseLocation` | string | no |  | The Amazon Resource Name (ARN) of the S3 Tables bucket that backs the Apache Iceberg warehouse. |

### ChannelDestinationType

- Kind: enum
- The type of destination configured for the channel.

| Value | Description |
|---|---|
| `ICEBERG` |  |
| `S3` |  |

### ChannelInfo

- Kind: structure
- Summary information about a channel returned by ListChannels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ChannelName` | string | yes |  | The name of the channel. |
| `Status` | [ChannelStatus](shapes-1.md#channelstatus) | yes |  | The current lifecycle state of the channel. |
| `CreationTime` | timestamp | yes |  | The time when the channel was created. |
| `DestinationType` | [ChannelDestinationType](shapes-1.md#channeldestinationtype) | yes |  | The type of destination configured for the channel. |
| `ClusterOperationArn` | string | no |  | The Amazon Resource Name (ARN) of the in-flight cluster operation. Returned only while the channel is in CREATING, UPDATING, or DELETING. |

### ChannelLoggingInfo

- Kind: structure
- Configuration for the destinations to which the channel publishes operational logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [CloudWatchLogs](shapes-1.md#cloudwatchlogs) | no |  | Details of the CloudWatch Logs destination for Channel logs. |
| `Firehose` | [Firehose](shapes-1.md#firehose) | no |  | Details of the Kinesis Data Firehose delivery stream that is the destination for Channel logs. |
| `S3` | [S3](shapes-1.md#s3) | no |  | Details of the Amazon S3 destination for Channel logs. |

### ChannelStateInfo

- Kind: structure
- Additional context for the current channel state, populated when the channel is in FAILED.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | A short, machine-readable code identifying the failure cause. |
| `Message` | string | no |  | A human-readable message describing the failure. |

### ChannelStatus

- Kind: enum
- The lifecycle state of a channel.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `SUSPENDING` |  |
| `SUSPENDED` |  |

### ClientBroker

- Kind: enum
- Client-broker encryption in transit setting.

| Value | Description |
|---|---|
| `TLS` |  |
| `TLS_PLAINTEXT` |  |
| `PLAINTEXT` |  |

### CloudWatchLogs

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  |  |
| `LogGroup` | string | no |  |  |

### ClusterConnectivityException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### ClusterOperationStep

- Kind: structure
- Step taken during a cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepInfo` | [ClusterOperationStepInfo](shapes-1.md#clusteroperationstepinfo) | no |  | Information about the step and its status. |
| `StepName` | string | no |  | The name of the step. |

### ClusterOperationStepInfo

- Kind: structure
- State information about the operation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepStatus` | string | no |  | The steps current status. |

### ClusterOperationV2Summary

- Kind: structure
- Returns information about a cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no |  | ARN of the cluster. |
| `ClusterType` | [ClusterType](shapes-1.md#clustertype) | no |  | Type of the backend cluster. |
| `StartTime` | timestamp | no |  | The time at which operation was started. |
| `EndTime` | timestamp | no |  | The time at which the operation finished. |
| `OperationArn` | string | no |  | ARN of the cluster operation. |
| `OperationState` | string | no |  | State of the cluster operation. |
| `OperationType` | string | no |  | Type of the cluster operation. |

### ClusterState

- Kind: enum
- The state of the Apache Kafka cluster.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `HEALING` |  |
| `MAINTENANCE` |  |
| `REBOOTING_BROKER` |  |
| `UPDATING` |  |

### ClusterType

- Kind: enum
- The type of cluster.

| Value | Description |
|---|---|
| `PROVISIONED` |  |
| `SERVERLESS` |  |

### CompatibleKafkaVersion

- Kind: structure
- Contains source Apache Kafka versions and compatible target Apache Kafka versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceVersion` | string | no |  | An Apache Kafka version. |
| `TargetVersions` | list<string> | no |  | A list of Apache Kafka versions. |

### Configuration

- Kind: structure
- Represents an MSK Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the configuration. |
| `CreationTime` | timestamp | yes |  | The time when the configuration was created. |
| `Description` | string | yes |  | The description of the configuration. |
| `KafkaVersions` | list<string> | yes |  | An array of the versions of Apache Kafka with which you can use this MSK configuration. You can use this configuration for an MSK cluster only if the Apache Kafka version specified for the cluster appears in this array. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | yes |  | Latest revision of the configuration. |
| `Name` | string | yes |  | The name of the configuration. |
| `State` | [ConfigurationState](shapes-1.md#configurationstate) | yes |  | The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. |

### ConfigurationInfo

- Kind: structure
- Specifies the configuration to use for the brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | ARN of the configuration to use. |
| `Revision` | long | yes |  | The revision of the configuration to use. |

### ConfigurationRevision

- Kind: structure
- Describes a configuration revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The time when the configuration revision was created. |
| `Description` | string | no |  | The description of the configuration revision. |
| `Revision` | long | yes |  | The revision number. |

### ConfigurationState

- Kind: enum
- The state of a configuration.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### ConsumerGroupOffsetSyncMode

- Kind: enum
- The consumer group offset synchronization mode. With LEGACY, offsets are synchronized when producers write to the source cluster. With ENHANCED, consumer offsets are synchronized regardless of producer location. ENHANCED requires a corresponding replicator that replicates data from the target cluster to the source cluster.

| Value | Description |
|---|---|
| `LEGACY` |  |
| `ENHANCED` |  |

### ConsumerGroupReplication

- Kind: structure
- Details about consumer group replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupsToExclude` | list<string> | no |  | List of regular expression patterns indicating the consumer groups that should not be replicated. |
| `ConsumerGroupsToReplicate` | list<string> | yes |  | List of regular expression patterns indicating the consumer groups to copy. |
| `DetectAndCopyNewConsumerGroups` | boolean | no |  | Enables synchronization of consumer groups to target cluster. |
| `SynchroniseConsumerGroupOffsets` | boolean | no |  | Enables synchronization of consumer group offsets to target cluster. The translated offsets will be written to topic \_\_consumer_offsets. |
| `ConsumerGroupOffsetSyncMode` | [ConsumerGroupOffsetSyncMode](shapes-1.md#consumergroupoffsetsyncmode) | no |  | The consumer group offset synchronization mode. With LEGACY, offsets are synchronized when producers write to the source cluster. With ENHANCED, consumer offsets are synchronized regardless of producer location. ENHANCED requires a corresponding replicator that replicates data from the target cluster to the source cluster. |

### ConsumerGroupReplicationUpdate

- Kind: structure
- Details about consumer group replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupsToExclude` | list<string> | yes |  | List of regular expression patterns indicating the consumer groups that should not be replicated. |
| `ConsumerGroupsToReplicate` | list<string> | yes |  | List of regular expression patterns indicating the consumer groups to copy. |
| `DetectAndCopyNewConsumerGroups` | boolean | yes |  | Enables synchronization of consumer groups to target cluster. |
| `SynchroniseConsumerGroupOffsets` | boolean | yes |  | Enables synchronization of consumer group offsets to target cluster. The translated offsets will be written to topic \_\_consumer_offsets. |

### ControllerMovedException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### ControllerNodeInfo

- Kind: structure
- Controller node information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoints` | list<string> | no |  | Endpoints for accessing the Controller. |

### CustomerActionStatus

- Kind: enum
- A type of an action required from the customer.

| Value | Description |
|---|---|
| `CRITICAL_ACTION_REQUIRED` |  |
| `ACTION_RECOMMENDED` |  |
| `NONE` |  |

### DeadLetterQueueS3

- Kind: structure
- Configuration of the Amazon S3 bucket where records that fail to deliver are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | yes |  | The Amazon Resource Name (ARN) of the dead-letter Amazon S3 bucket. |
| `ErrorOutputPrefix` | string | no |  | An optional prefix prepended to every dead-letter Amazon S3 object key. |
| `ExpectedBucketOwner` | string | no |  | Optional 12-digit AWS account ID expected to own the dead-letter Amazon S3 bucket. |

### DestinationTable

- Kind: structure
- Configuration of an Apache Iceberg destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationDatabaseName` | string | no |  | The name of the destination namespace (database) in the AWS Glue Data Catalog. |
| `DestinationTableName` | string | no |  | The name of the destination Apache Iceberg table. |
| `PartitionSpec` | [PartitionSpec](shapes-1.md#partitionspec) | no |  | The partition specification for the destination table. |

### EBSStorageInfo

- Kind: structure
- Contains information about the EBS storage volumes attached to Apache Kafka broker nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-1.md#provisionedthroughput) | no |  | EBS volume provisioned throughput information. |
| `VolumeSize` | integer | no | range 1..16384 | The size in GiB of the EBS volume for the data drive on each broker node. |

### EncryptionAtRest

- Kind: structure
- The data-volume encryption details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataVolumeKMSKeyId` | string | yes |  | The ARN of the AWS KMS key for encrypting data at rest. If you don't specify a KMS key, MSK creates one for you and uses it. |

### EncryptionConfiguration

- Kind: structure
- The AWS KMS encryption configuration applied to data at rest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes |  | The Amazon Resource Name (ARN) of the AWS KMS key used to encrypt the data. |

### EncryptionInTransit

- Kind: structure
- The settings for encrypting data in transit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientBroker` | [ClientBroker](shapes-1.md#clientbroker) | no |  | Indicates the encryption setting for data in transit between clients and brokers. The following are the possible values.<br>TLS means that client-broker communication is enabled with TLS only.<br>TLS_PLAINTEXT means that client-broker communication is enabled for both TLS-encrypted, as well as plaintext data.<br>PLAINTEXT means that client-broker communication is enabled in plaintext only.<br>The default value is TLS_PLAINTEXT. |
| `InCluster` | boolean | no |  | When set to true, it indicates that data communication among the broker nodes of the cluster is encrypted. When set to false, the communication happens in plaintext.<br>The default value is true. |

### EncryptionInfo

- Kind: structure
- Includes encryption-related information, such as the AWS KMS key used for encrypting data at rest and whether you want MSK to encrypt your data in transit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionAtRest` | [EncryptionAtRest](shapes-1.md#encryptionatrest) | no |  | The data-volume encryption details. |
| `EncryptionInTransit` | [EncryptionInTransit](shapes-1.md#encryptionintransit) | no |  | The details for encryption in transit. |

### EnhancedMonitoring

- Kind: enum
- Specifies which metrics are gathered for the MSK cluster. This property has the following possible values: DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION. For a list of the metrics associated with each of these levels of monitoring, see [Monitoring](https://docs.aws.amazon.com/msk/latest/developerguide/monitoring.html).

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `PER_BROKER` |  |
| `PER_TOPIC_PER_BROKER` |  |
| `PER_TOPIC_PER_PARTITION` |  |

### ErrorInfo

- Kind: structure
- Returns information about an error state of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | A number describing the error programmatically. |
| `ErrorString` | string | no |  | An optional field to provide more details about the error. |

### FindingCategory

- Kind: enum
- The category of an assessment finding.

| Value | Description |
|---|---|
| `INFRASTRUCTURE` |  |
| `BROKER_CONFIGURATION` |  |
| `TOPIC_CONFIGURATION` |  |
| `CAPACITY` |  |
| `HEALTH` |  |

### FindingRemediation

- Kind: structure
- Guidance for resolving a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no |  | The recommended action to resolve this finding. |
| `DocumentationUrl` | string | no | length 0..2048 | A link to documentation with more detail about this finding and how to resolve it. |

### FindingSeverity

- Kind: enum
- The severity level of an assessment finding.

| Value | Description |
|---|---|
| `ERROR` |  |
| `WARNING` |  |
| `INFO` |  |

### Firehose

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStream` | string | no |  |  |
| `Enabled` | boolean | yes |  |  |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### GroupSubscribedToTopicException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### Iam

- Kind: structure
- Details for IAM access control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether IAM access control is enabled. |

### IcebergCompressionType

- Kind: enum
- Compression codec for Iceberg table data files. Defaults to ZSTD.

| Value | Description |
|---|---|
| `ZSTD` |  |
| `SNAPPY` |  |

### IcebergDestinationConfiguration

- Kind: structure
- Configuration of an Apache Iceberg destination for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppendOnly` | boolean | yes |  | Whether the destination is append-only. Must be true; updates and deletes are not supported. |
| `Catalog` | [Catalog](shapes-1.md#catalog) | no |  | The AWS Glue Data Catalog and S3 Tables warehouse used by the destination. |
| `DataFreshnessInSeconds` | integer | no |  | The maximum time, in seconds, that records buffer in MSK before being flushed to the destination. Allowed range: 300 to 900. Default: 600. |
| `DeadLetterQueueS3` | [DeadLetterQueueS3](shapes-1.md#deadletterqueues3) | yes |  | The Amazon S3 bucket and prefix where MSK writes records that fail to deliver. |
| `DestinationTableList` | list<[DestinationTable](shapes-1.md#destinationtable)> | yes |  | The destination Iceberg tables. Currently exactly one table must be specified. |
| `SchemaEvolution` | [SchemaEvolution](shapes-1.md#schemaevolution) | yes |  | Configuration controlling whether the destination table's schema is evolved to match incoming records. |
| `ServiceExecutionRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that MSK assumes to access the destination table, the AWS Glue Data Catalog, and the dead-letter Amazon S3 bucket. |
| `TableCreation` | [TableCreation](shapes-1.md#tablecreation) | yes |  | Configuration controlling whether MSK creates the destination table if it does not already exist. |
| `CompressionType` | [IcebergCompressionType](shapes-1.md#icebergcompressiontype) | no |  | The compression codec for Iceberg table data files. Defaults to ZSTD. |

### IcebergDestinationUpdate

- Kind: structure
- Update payload for an Apache Iceberg destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum time, in seconds, that records buffer in MSK before being flushed to the destination. Allowed range: 300 to 900. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### JmxExporter

- Kind: structure
- Indicates whether you want to turn on or turn off the JMX Exporter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledInBroker` | boolean | yes |  | Indicates whether you want to turn on or turn off the JMX Exporter. |

### JmxExporterInfo

- Kind: structure
- Indicates whether you want to turn on or turn off the JMX Exporter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledInBroker` | boolean | yes |  | Indicates whether you want to turn on or turn off the JMX Exporter. |

### JwtSigningAlgorithm

- Kind: enum
- The algorithm used to sign the STS JWT assertion.

| Value | Description |
|---|---|
| `RS256` |  |
| `ES384` |  |

### KafkaCluster

- Kind: structure
- Information about Kafka Cluster to be used as source / target for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonMskCluster` | [AmazonMskCluster](shapes-1.md#amazonmskcluster) | no |  | Details of an Amazon MSK Cluster. |
| `ApacheKafkaCluster` | [ApacheKafkaCluster](shapes-1.md#apachekafkacluster) | no |  | Details of an Apache Kafka Cluster. |
| `VpcConfig` | [KafkaClusterClientVpcConfig](shapes-1.md#kafkaclusterclientvpcconfig) | no |  | Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster. |
| `ClientAuthentication` | [KafkaClusterClientAuthentication](shapes-1.md#kafkaclusterclientauthentication) | no |  | Details of the client authentication used by the Apache Kafka cluster. |
| `EncryptionInTransit` | [KafkaClusterEncryptionInTransit](shapes-1.md#kafkaclusterencryptionintransit) | no |  | Details of encryption in transit to the Apache Kafka cluster. |

### KafkaClusterClientAuthentication

- Kind: structure
- Details of the client authentication used by the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SaslScram` | [KafkaClusterSaslScramAuthentication](shapes-1.md#kafkaclustersaslscramauthentication) | no |  | Details for SASL/SCRAM client authentication. |
| `MTLS` | [KafkaClusterMTLSAuthentication](shapes-1.md#kafkaclustermtlsauthentication) | no |  | Details for mTLS client authentication. |
| `SaslOAuthBearer` | [KafkaClusterSaslOAuthBearerAuthentication](shapes-1.md#kafkaclustersasloauthbearerauthentication) | no |  | Details for SASL/OAUTHBEARER client authentication. |

### KafkaClusterClientVpcConfig

- Kind: structure
- Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | The security groups to attach to the ENIs for the broker nodes. |
| `SubnetIds` | list<string> | yes |  | The list of subnets in the client VPC to connect to. |

### KafkaClusterDescription

- Kind: structure
- Information about Kafka Cluster used as source / target for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonMskCluster` | [AmazonMskCluster](shapes-1.md#amazonmskcluster) | no |  | Details of an Amazon MSK Cluster. |
| `ApacheKafkaCluster` | [ApacheKafkaCluster](shapes-1.md#apachekafkacluster) | no |  | Details of an Apache Kafka Cluster. |
| `KafkaClusterAlias` | string | no |  | The alias of the Kafka cluster. Used to prefix names of replicated topics. |
| `VpcConfig` | [KafkaClusterClientVpcConfig](shapes-1.md#kafkaclusterclientvpcconfig) | no |  | Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster. |
| `ClientAuthentication` | [KafkaClusterClientAuthentication](shapes-1.md#kafkaclusterclientauthentication) | no |  | Details of the client authentication used by the Apache Kafka cluster. |
| `EncryptionInTransit` | [KafkaClusterEncryptionInTransit](shapes-1.md#kafkaclusterencryptionintransit) | no |  | Details of encryption in transit to the Apache Kafka cluster. |

### KafkaClusterEncryptionInTransit

- Kind: structure
- Details of encryption in transit to the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | [KafkaClusterEncryptionInTransitType](shapes-1.md#kafkaclusterencryptionintransittype) | yes |  | The type of encryption in transit to the Apache Kafka cluster. |
| `RootCaCertificate` | string | no |  | The root CA certificate. |

### KafkaClusterEncryptionInTransitType

- Kind: enum
- The type of encryption in transit to the Apache Kafka cluster.

| Value | Description |
|---|---|
| `TLS` |  |

### KafkaClusterMTLSAuthentication

- Kind: structure
- Details for mTLS client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | yes |  | The Amazon Resource Name (ARN) of the Secrets Manager secret. |

### KafkaClusterOAuthClientCredentials

- Kind: structure
- Details for SASL/OAUTHBEARER using standard client_credentials grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenRequestSecretArn` | string | yes |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the OAuth client credentials. |

### KafkaClusterOAuthClientCredentialsAssertion

- Kind: structure
- Details for SASL/OAUTHBEARER using client credentials grant with JWT client assertion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audience` | string | yes |  | The audience for the JWT client assertion. |
| `SigningAlgorithm` | [JwtSigningAlgorithm](shapes-1.md#jwtsigningalgorithm) | yes |  | The signing algorithm for the JWT client assertion. |
| `TokenRequestSecretArn` | string | no |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the signing key. |

### KafkaClusterOAuthIamJwtBearer

- Kind: structure
- Details for SASL/OAUTHBEARER using JWT Bearer assertion grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audience` | string | yes |  | The audience for the JWT Bearer assertion. |
| `SigningAlgorithm` | [JwtSigningAlgorithm](shapes-1.md#jwtsigningalgorithm) | yes |  | The signing algorithm for the JWT Bearer assertion. |
| `TokenRequestSecretArn` | string | no |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the signing key. |

### KafkaClusterSaslOAuthBearerAuthentication

- Kind: structure
- Details for SASL/OAUTHBEARER client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenEndpointUrl` | string | yes |  | The HTTPS URL of the OAuth token endpoint that vends OAuth Bearer tokens per RFC 6749. |
| `ClientCredentials` | [KafkaClusterOAuthClientCredentials](shapes-1.md#kafkaclusteroauthclientcredentials) | no |  | Details for SASL/OAUTHBEARER using standard client_credentials grant. |
| `IamJwtBearer` | [KafkaClusterOAuthIamJwtBearer](shapes-1.md#kafkaclusteroauthiamjwtbearer) | no |  | Details for SASL/OAUTHBEARER using JWT Bearer assertion grant (RFC 7523). |
| `ClientCredentialsAssertion` | [KafkaClusterOAuthClientCredentialsAssertion](shapes-1.md#kafkaclusteroauthclientcredentialsassertion) | no |  | Details for SASL/OAUTHBEARER using client credentials grant with JWT client assertion. |
| `TokenEndpointAuthenticationMethod` | [TokenEndpointAuthenticationMethod](shapes-1.md#tokenendpointauthenticationmethod) | yes |  | How client credentials are sent to the identity provider. Valid values are POST, BASIC, or NONE. |
| `Scope` | string | no |  | OAuth scope to request. |
| `TokenEndpointTlsCertificateArn` | string | no |  | Secrets Manager ARN containing a custom CA certificate for the identity provider. |

### KafkaClusterSaslScramAuthentication

- Kind: structure
- Details for SASL/SCRAM client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mechanism` | [KafkaClusterSaslScramMechanism](shapes-1.md#kafkaclustersaslscrammechanism) | yes |  | The SASL/SCRAM authentication mechanism. |
| `SecretArn` | string | yes |  | The Amazon Resource Name (ARN) of the Secrets Manager secret. |

### KafkaClusterSaslScramMechanism

- Kind: enum
- The SASL/SCRAM authentication mechanism.

| Value | Description |
|---|---|
| `SHA256` |  |
| `SHA512` |  |

### KafkaClusterSummary

- Kind: structure
- Summarized information about Kafka Cluster used as source / target for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonMskCluster` | [AmazonMskCluster](shapes-1.md#amazonmskcluster) | no |  | Details of an Amazon MSK Cluster. |
| `ApacheKafkaCluster` | [ApacheKafkaCluster](shapes-1.md#apachekafkacluster) | no |  | Details of an Apache Kafka Cluster. |
| `KafkaClusterAlias` | string | no |  | The alias of the Kafka cluster. Used to prefix names of replicated topics. |

### KafkaRequestException

- Kind: structure (error, client, HTTP 400)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### KafkaTimeoutException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### KafkaVersion

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no |  |  |
| `Status` | [KafkaVersionStatus](shapes-1.md#kafkaversionstatus) | no |  |  |

### KafkaVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DEPRECATED` |  |

### LogDelivery

- Kind: structure
- Configuration for log delivery to customer destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicatorLogDelivery` | [ReplicatorLogDelivery](shapes-1.md#replicatorlogdelivery) | no |  | Configuration for replicator log delivery. |

### LoggingInfo

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizerLogs` | [AuthorizerLogs](shapes-1.md#authorizerlogs) | no |  | You can configure your MSK cluster to send authorizer logs to different destination types. |
| `BrokerLogs` | [BrokerLogs](shapes-1.md#brokerlogs) | yes |  |  |

### NetworkType

- Kind: enum
- The network type of the cluster, which is IPv4 or DUAL. The DUAL network type uses both IPv4 and IPv6 addresses for your cluster and its resources.<br>By default, a cluster uses the IPv4 network type.

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL` |  |

### NodeExporter

- Kind: structure
- Indicates whether you want to turn on or turn off the Node Exporter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledInBroker` | boolean | yes |  | Indicates whether you want to turn on or turn off the Node Exporter. |

### NodeExporterInfo

- Kind: structure
- Indicates whether you want to turn on or turn off the Node Exporter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledInBroker` | boolean | yes |  | Indicates whether you want to turn on or turn off the Node Exporter. |

### NodeType

- Kind: enum
- The broker or Zookeeper node.

| Value | Description |
|---|---|
| `BROKER` |  |

### NotControllerException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### OpenMonitoring

- Kind: structure
- JMX and Node monitoring for the MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prometheus` | [Prometheus](shapes-1.md#prometheus) | yes |  | Prometheus settings. |

### OpenMonitoringInfo

- Kind: structure
- JMX and Node monitoring for the MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prometheus` | [PrometheusInfo](shapes-1.md#prometheusinfo) | yes |  | Prometheus settings. |

### PartitionSource

- Kind: structure
- A source column used by an Apache Iceberg destination table's partition specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | no |  | Source name. |

### PartitionSpec

- Kind: structure
- Partition specification for an Apache Iceberg destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionStrategy` | [PartitionStrategy](shapes-1.md#partitionstrategy) | yes |  | The partitioning strategy applied to records written to the table. |
| `SourceList` | list<[PartitionSource](shapes-1.md#partitionsource)> | no |  | The source columns used by the partitioning strategy. For TIME_HOUR, must contain exactly one source column whose value is a timestamp. |

### PartitionStrategy

- Kind: enum
- The partitioning strategy used to partition records in the destination Apache Iceberg table.

| Value | Description |
|---|---|
| `TIME_HOUR` |  |

### Prometheus

- Kind: structure
- Prometheus settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JmxExporter` | [JmxExporter](shapes-1.md#jmxexporter) | no |  | Indicates whether you want to turn on or turn off the JMX Exporter. |
| `NodeExporter` | [NodeExporter](shapes-1.md#nodeexporter) | no |  | Indicates whether you want to turn on or turn off the Node Exporter. |

### PrometheusInfo

- Kind: structure
- Prometheus settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JmxExporter` | [JmxExporterInfo](shapes-1.md#jmxexporterinfo) | no |  | Indicates whether you want to turn on or turn off the JMX Exporter. |
| `NodeExporter` | [NodeExporterInfo](shapes-1.md#nodeexporterinfo) | no |  | Indicates whether you want to turn on or turn off the Node Exporter. |

### ProvisionedThroughput

- Kind: structure
- Contains information about provisioned throughput for EBS storage volumes attached to kafka broker nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Provisioned throughput is enabled or not. |
| `VolumeThroughput` | integer | no |  | Throughput value of the EBS volumes for the data drive on each kafka broker node in MiB per second. |

### PublicAccess

- Kind: structure
- Public access control for brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The value DISABLED indicates that public access is turned off. SERVICE_PROVIDED_EIPS indicates that public access is turned on. |

### ReassignmentInProgressException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### Rebalancing

- Kind: structure
- Specifies whether or not intelligent rebalancing is turned on for a newly created MSK Provisioned cluster with Express brokers. Intelligent rebalancing performs automatic partition balancing operations when you scale your clusters up or down. By default, intelligent rebalancing is ACTIVE for all new Express-based clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [RebalancingStatus](shapes-1.md#rebalancingstatus) | no |  | Intelligent rebalancing status. The default intelligent rebalancing status is ACTIVE for all new Express-based clusters. |

### RebalancingStatus

- Kind: enum
- Intelligent rebalancing status. The default intelligent rebalancing status is ACTIVE for all new Express-based clusters.

| Value | Description |
|---|---|
| `PAUSED` |  |
| `ACTIVE` |  |

### RecordSchema

- Kind: structure
- Schema configuration that controls how Apache Kafka record values are validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GsrArn` | string | yes |  | The Amazon Resource Name (ARN) of the AWS Glue Schema Registry schema (not registry) used to validate records for the destination Apache Iceberg table. |

### ReplicationInfoSummary

- Kind: structure
- Summarized information of replication between clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceKafkaClusterAlias` | string | no |  | The alias of the source Kafka cluster. |
| `TargetKafkaClusterAlias` | string | no |  | The alias of the target Kafka cluster. |

### ReplicationStartingPosition

- Kind: structure
- Configuration for specifying the position in the topics to start replicating from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ReplicationStartingPositionType](shapes-1.md#replicationstartingpositiontype) | no |  | The type of replication starting position. |

### ReplicationStartingPositionType

- Kind: enum
- The type of replication starting position.

| Value | Description |
|---|---|
| `LATEST` |  |
| `EARLIEST` |  |

### ReplicationStateInfo

- Kind: structure
- Details about the state of a replicator

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | Code that describes the current state of the replicator. |
| `Message` | string | no |  | Message that describes the state of the replicator. |

### ReplicationTopicNameConfiguration

- Kind: structure
- Configuration for specifying replicated topic names should be the same as their corresponding upstream topics or prefixed with source cluster alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ReplicationTopicNameConfigurationType](shapes-1.md#replicationtopicnameconfigurationtype) | no |  | The type of replicated topic name. |

### ReplicationTopicNameConfigurationType

- Kind: enum
- The type of replicated topic name.

| Value | Description |
|---|---|
| `PREFIXED_WITH_SOURCE_CLUSTER_ALIAS` |  |
| `IDENTICAL` |  |

### ReplicatorCloudWatchLogs

- Kind: structure
- Details about delivering logs to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether log delivery to CloudWatch Logs is enabled. |
| `LogGroup` | string | no |  | The CloudWatch log group that is the destination for log delivery. |

### ReplicatorFirehose

- Kind: structure
- Details about delivering logs to Firehose.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether log delivery to Firehose is enabled. |
| `DeliveryStream` | string | no |  | The Firehose delivery stream that is the destination for log delivery. |

### ReplicatorLogDelivery

- Kind: structure
- Configuration for replicator log delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [ReplicatorCloudWatchLogs](shapes-1.md#replicatorcloudwatchlogs) | no |  | Configuration for CloudWatch Logs delivery. |
| `Firehose` | [ReplicatorFirehose](shapes-1.md#replicatorfirehose) | no |  | Configuration for Firehose delivery. |
| `S3` | [ReplicatorS3](shapes-1.md#replicators3) | no |  | Configuration for S3 delivery. |

### ReplicatorS3

- Kind: structure
- Details about delivering logs to S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether log delivery to S3 is enabled. |
| `Bucket` | string | no |  | The S3 bucket that is the destination for log delivery. |
| `Prefix` | string | no |  | The S3 prefix that is the destination for log delivery. |

### ReplicatorState

- Kind: enum
- The state of a replicator.

| Value | Description |
|---|---|
| `RUNNING` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |

### ReplicatorSummary

- Kind: structure
- Information about a replicator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  | The time the replicator was created. |
| `CurrentVersion` | string | no |  | The current version of the replicator. |
| `IsReplicatorReference` | boolean | no |  | Whether this resource is a replicator reference. |
| `KafkaClustersSummary` | list<[KafkaClusterSummary](shapes-1.md#kafkaclustersummary)> | no |  | Kafka Clusters used in setting up sources / targets for replication. |
| `ReplicationInfoSummaryList` | list<[ReplicationInfoSummary](shapes-1.md#replicationinfosummary)> | no |  | A list of summarized information of replications between clusters. |
| `ReplicatorArn` | string | no |  | The Amazon Resource Name (ARN) of the replicator. |
| `ReplicatorName` | string | no |  | The name of the replicator. |
| `ReplicatorResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the replicator resource in the region where the replicator was created. |
| `ReplicatorState` | [ReplicatorState](shapes-1.md#replicatorstate) | no |  | State of the replicator. |

### S3

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no |  |  |
| `Enabled` | boolean | yes |  |  |
| `Prefix` | string | no |  |  |

### S3CompressionType

- Kind: enum
- The compression codec applied to delivered Amazon S3 objects.

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |
| `ZSTD` |  |

### S3DestinationConfiguration

- Kind: structure
- Configuration of an Amazon S3 destination for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | no |  | The maximum time, in seconds, that records buffer in MSK before being flushed to the destination. Allowed range: 300 to 900. Default: 600. |
| `DeadLetterQueueS3` | [DeadLetterQueueS3](shapes-1.md#deadletterqueues3) | yes |  | The Amazon S3 bucket and prefix where MSK writes records that fail to deliver. |
| `ServiceExecutionRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that MSK assumes to write to the destination Amazon S3 bucket and the dead-letter bucket. |
| `Storage` | [S3Storage](shapes-1.md#s3storage) | yes |  | The Amazon S3 bucket, prefix, and storage class for delivered records. |

### S3DestinationUpdate

- Kind: structure
- Update payload for an Amazon S3 destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum time, in seconds, that records buffer in MSK before being flushed to the destination. Allowed range: 300 to 900. |

### S3Storage

- Kind: structure
- Storage configuration for an Amazon S3 destination bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | yes |  | The Amazon Resource Name (ARN) of the destination Amazon S3 bucket. |
| `CompressionType` | [S3CompressionType](shapes-1.md#s3compressiontype) | yes |  | The compression codec applied to delivered Amazon S3 objects. |
| `OutputPrefix` | string | no |  | An optional prefix prepended to every Amazon S3 object key written by the channel. |
| `OutputKeyTemplate` | string | no |  | An optional template that controls the Amazon S3 object key for each delivered record. Supports the placeholders !{partition-id}, !{sequence-number}, and !{kafka-offset}. |
| `StorageClass` | [S3StorageClass](shapes-1.md#s3storageclass) | yes |  | The Amazon S3 storage class for delivered objects. |
| `ExpectedBucketOwner` | string | no |  | Optional 12-digit AWS account ID expected to own the Amazon S3 bucket. |

### S3StorageClass

- Kind: enum
- The Amazon S3 storage class applied to delivered objects.

| Value | Description |
|---|---|
| `STANDARD` |  |
| `INTELLIGENT_TIERING` |  |
| `GLACIER_IR` |  |

### Sasl

- Kind: structure
- Details for client authentication using SASL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scram` | [Scram](shapes-1.md#scram) | no |  | Details for SASL/SCRAM client authentication. |
| `Iam` | [Iam](shapes-1.md#iam) | no |  | Indicates whether IAM access control is enabled. |

### SchemaEvolution

- Kind: structure
- Configuration controlling whether the Apache Iceberg destination table's schema is evolved as incoming records change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableSchemaEvolution` | boolean | no |  | Whether to allow MSK to evolve the destination table's schema. Must be false for the current release. |

### Scram

- Kind: structure
- Details for SASL/SCRAM client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | SASL/SCRAM authentication is enabled or not. |

### ServerlessClientAuthentication

- Kind: structure
- Includes all client authentication information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sasl` | [ServerlessSasl](shapes-1.md#serverlesssasl) | no |  | Details for ClientAuthentication using SASL. |

### ServerlessConnectivityInfo

- Kind: structure
- Describes the cluster's connectivity information, such as its network type, which is IPv4 or DUAL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the cluster, which is IPv4 or DUAL. The DUAL network type uses both IPv4 and IPv6 addresses for your cluster and its resources.<br>By default, a cluster uses the IPv4 network type. |

### ServerlessSasl

- Kind: structure
- Details for client authentication using SASL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iam` | [Iam](shapes-1.md#iam) | no |  | Indicates whether IAM access control is enabled. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### StateInfo

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### StorageInfo

- Kind: structure
- Contains information about storage volumes attached to MSK broker nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsStorageInfo` | [EBSStorageInfo](shapes-1.md#ebsstorageinfo) | no |  | EBS volume information. |

### StorageMode

- Kind: enum
- Controls storage mode for various supported storage tiers.

| Value | Description |
|---|---|
| `LOCAL` |  |
| `TIERED` |  |

### TableCreation

- Kind: structure
- Configuration controlling whether MSK creates the destination Apache Iceberg table if it does not already exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableTableCreation` | boolean | no |  | Whether MSK creates the destination table on the customer's behalf. Must be true for the current release. |

### TargetCompressionType

- Kind: enum
- The type of compression to use producing records to the target cluster.

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |
| `SNAPPY` |  |
| `LZ4` |  |
| `ZSTD` |  |

### Tls

- Kind: structure
- Details for client authentication using TLS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArnList` | list<string> | no |  | List of ACM Certificate Authority ARNs. |
| `Enabled` | boolean | no |  | Specifies whether you want to turn on or turn off TLS authentication. |

### TokenEndpointAuthenticationMethod

- Kind: enum
- How client credentials are sent to the identity provider's token endpoint.

| Value | Description |
|---|---|
| `POST` |  |
| `BASIC` |  |
| `NONE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
