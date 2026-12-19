---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis/service/2013-12-02/kinesis-2013-12-02.json
---

# Amazon Kinesis data types (kinesis)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kinesis`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis/service/2013-12-02/kinesis-2013-12-02.json#L620-L630 (shape `ChannelEncryptionType`, lines 620-630 of the model file, verbatim):

```json
    "com.amazonaws.kinesis#ChannelEncryptionType": {
      "type": "enum",
      "members": {
        "KMS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "KMS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- Specifies that you do not have the permissions required to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AcknowledgeDeadLetterQueueRecordsErrorEntry

- Kind: structure
- A dead-letter record that was not acknowledged, and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was not acknowledged. |
| `ErrorCode` | string | yes |  | A code identifying the type of failure. One of `ResourceNotFoundException`, `InvalidArgumentException`, `ThrottlingException`, or `InternalFailureException`. |
| `ErrorMessage` | string | no |  | A description of the cause of the failure. |

### AcknowledgeDeadLetterQueueRecordsRequestEntry

- Kind: structure
- A dead-letter record to acknowledge, identified by its receipt handle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record to acknowledge, as returned by ReceiveDeadLetterQueueRecords. |

### AcknowledgeDeadLetterQueueRecordsResultEntry

- Kind: structure
- A dead-letter record that was acknowledged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was acknowledged. |

### AcknowledgeQueueRecordsErrorEntry

- Kind: structure
- A record that was not acknowledged, and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was not acknowledged. |
| `ErrorCode` | string | yes |  | A code identifying the type of failure. One of `ResourceNotFoundException`, `InvalidArgumentException`, `ThrottlingException`, or `InternalFailureException`. |
| `ErrorMessage` | string | no |  | A description of the cause of the failure. |

### AcknowledgeQueueRecordsRequestEntry

- Kind: structure
- A record to acknowledge, identified by its receipt handle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record to acknowledge, as returned by ReceiveQueueRecords. |

### AcknowledgeQueueRecordsResultEntry

- Kind: structure
- A record that was acknowledged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was acknowledged. |

### ChannelDescription

- Kind: structure
- Describes the configuration and current status of a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the channel. |
| `ChannelARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:channel/\S+$` | The Amazon Resource Name (ARN) of the channel. |
| `ChannelId` | string | yes | length 1..64 | The unique identifier of the channel. |
| `ChannelStatus` | [ChannelStatus](shapes-1.md#channelstatus) | yes |  | The current status of the channel. Valid values:<br>- `CREATING` - The channel is being created.<br>- `ACTIVE` - The channel is ready to deliver records.<br>- `UPDATING` - The channel configuration is being updated.<br>- `DELETING` - The channel is being deleted.<br>- `FAILED` - See `ChannelStatusReason` for the failure cause. |
| `ChannelStatusReason` | string | no | length 1..2048 | A message describing the reason for a `FAILED` status. |
| `ChannelCreationTimestamp` | timestamp | yes |  | The time at which the channel was created. |
| `ServiceExecutionRoleARN` | string | yes | length 1..512; pattern `^arn:aws[-a-z0-9]*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that Amazon Kinesis Data Streams assumes to write records to the destination. |
| `StreamConfigurationList` | list<[ChannelStreamDescription](shapes-1.md#channelstreamdescription)> | yes | length 1..10000 | The source stream configuration for the channel. |
| `S3DestinationConfiguration` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | The configuration for delivery to a general purpose Amazon S3 bucket. Present only when the channel destination is a general purpose Amazon S3 bucket. |
| `S3TablesDestinationConfiguration` | [S3TablesDestinationDescription](shapes-1.md#s3tablesdestinationdescription) | no |  | The configuration for delivery to streaming tables on Apache Iceberg in Amazon S3 Tables. Present only when the channel destination is a streaming table. |
| `EncryptionConfiguration` | [ChannelEncryptionConfiguration](shapes-1.md#channelencryptionconfiguration) | no |  | The Amazon Web Services KMS key configuration that Amazon Kinesis Data Streams uses to encrypt data delivered to the channel's destination. |
| `LoggingConfiguration` | [ChannelLoggingConfiguration](shapes-1.md#channelloggingconfiguration) | yes |  | The Amazon CloudWatch Logs configuration for the channel. |

### ChannelDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `S3_TABLES` |  |

### ChannelEncryptionConfiguration

- Kind: structure
- Specifies the Amazon Web Services KMS key that Amazon Kinesis Data Streams uses to encrypt data delivered to the channel's destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | [ChannelEncryptionType](shapes-1.md#channelencryptiontype) | yes |  | The encryption type. The only valid value is `KMS`. |
| `KeyId` | string | yes | length 1..2048 | The identifier of the customer managed Amazon Web Services KMS key. You cannot use the Amazon Kinesis Data Streams service key (`aws/kinesis`). |

### ChannelEncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `KMS` |  |

### ChannelLoggingConfiguration

- Kind: structure
- The Amazon CloudWatch Logs configuration for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [CloudWatchLogs](shapes-1.md#cloudwatchlogs) | yes |  | The Amazon CloudWatch Logs settings for the channel. |

### ChannelLoggingUpdateInput

- Kind: structure
- The updated Amazon CloudWatch Logs configuration for a channel. Used in UpdateChannel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [CloudWatchLogsUpdateInput](shapes-1.md#cloudwatchlogsupdateinput) | yes |  | The updated Amazon CloudWatch Logs settings, including whether logging is enabled and the target log group and log stream. |

### ChannelStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |

### ChannelStreamConfiguration

- Kind: structure
- Specifies the source stream and record configuration when creating a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the source Kinesis data stream. |
| `RecordConfiguration` | [RecordConfiguration](shapes-1.md#recordconfiguration) | yes |  | The record format configuration for the source stream. |

### ChannelStreamDescription

- Kind: structure
- Describes the source stream of a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the source Kinesis data stream. |
| `StreamCreationTimestamp` | timestamp | yes |  | The time at which the source stream was created. |
| `RecordConfiguration` | [RecordConfiguration](shapes-1.md#recordconfiguration) | yes |  | The record format configuration for the source stream. |

### ChannelStreamIdentifier

- Kind: structure
- Identifies a source stream associated with a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the source Kinesis data stream. |
| `StreamCreationTimestamp` | timestamp | yes |  | The time at which the source stream was created. |

### ChannelSummary

- Kind: structure
- A summary of a channel, returned by ListChannels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the channel. |
| `ChannelARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:channel/\S+$` | The Amazon Resource Name (ARN) of the channel. |
| `ChannelId` | string | yes | length 1..64 | The unique identifier of the channel. |
| `ChannelStatus` | [ChannelStatus](shapes-1.md#channelstatus) | yes |  | The current status of the channel. Valid values:<br>- `CREATING` - The channel is being created.<br>- `ACTIVE` - The channel is ready to deliver records.<br>- `UPDATING` - The channel configuration is being updated.<br>- `DELETING` - The channel is being deleted.<br>- `FAILED` - See `ChannelStatusReason` for the failure cause. |
| `ChannelStatusReason` | string | no | length 1..2048 | A message describing the reason for a `FAILED` status. |
| `ChannelCreationTimestamp` | timestamp | yes |  | The time at which the channel was created. |
| `ChannelDestinationType` | [ChannelDestinationType](shapes-1.md#channeldestinationtype) | yes |  | The destination type of the channel. Valid values:<br>- `S3` - Delivery to a general purpose Amazon S3 bucket.<br>- `S3_TABLES` - Delivery to streaming tables on Apache Iceberg. |
| `Streams` | list<[ChannelStreamIdentifier](shapes-1.md#channelstreamidentifier)> | yes | length 1..10000 | The source streams associated with the channel. |

### ChildShard

- Kind: structure
- Output parameter of the GetRecords API. The existing child shard of the current shard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the existing child shard of the current shard. |
| `ParentShards` | list<string> | yes |  | The current shard that is the parent of the existing child shard. |
| `HashKeyRange` | [HashKeyRange](shapes-1.md#hashkeyrange) | yes |  |  |

### CloudWatchLogs

- Kind: structure
- The Amazon CloudWatch Logs settings for channel logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specifies whether logging to Amazon CloudWatch Logs is enabled. |
| `LogGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the Amazon CloudWatch Logs log group. Defaults to `/aws/kinesis/{channelName}/{channelId}`. |
| `LogStreamName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the Amazon CloudWatch Logs log stream. Defaults to `DestinationDelivery`. |

### CloudWatchLogsUpdateInput

- Kind: structure
- The updated Amazon CloudWatch Logs settings for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specifies whether logging to Amazon CloudWatch Logs is enabled. |
| `LogGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the Amazon CloudWatch Logs log group. |
| `LogStreamName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the Amazon CloudWatch Logs log stream. |

### Consumer

- Kind: structure
- An object that represents the details of the consumer you registered. This type of object is returned by RegisterStreamConsumer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the consumer is something you choose when you register the consumer. |
| `ConsumerARN` | string | yes | length 1..2048; pattern `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+$` | When you register a consumer, Kinesis Data Streams generates an ARN for it. You need this ARN to be able to call SubscribeToShard.<br>If you delete a consumer and then create a new one with the same name, it won't have the same ARN. That's because consumer ARNs contain the creation timestamp. This is important to keep in mind if you have IAM policies that reference consumer ARNs. |
| `ConsumerStatus` | [ConsumerStatus](shapes-1.md#consumerstatus) | yes |  | A consumer can't read data while in the `CREATING` or `DELETING` states. |
| `ConsumerCreationTimestamp` | timestamp | yes |  |  |

### ConsumerDescription

- Kind: structure
- An object that represents the details of a registered consumer. This type of object is returned by DescribeStreamConsumer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the consumer is something you choose when you register the consumer. |
| `ConsumerARN` | string | yes | length 1..2048; pattern `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+$` | When you register a consumer, Kinesis Data Streams generates an ARN for it. You need this ARN to be able to call SubscribeToShard.<br>If you delete a consumer and then create a new one with the same name, it won't have the same ARN. That's because consumer ARNs contain the creation timestamp. This is important to keep in mind if you have IAM policies that reference consumer ARNs. |
| `ConsumerStatus` | [ConsumerStatus](shapes-1.md#consumerstatus) | yes |  | A consumer can't read data while in the `CREATING` or `DELETING` states. |
| `ConsumerCreationTimestamp` | timestamp | yes |  |  |
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream with which you registered the consumer. |

### ConsumerStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |

### DeadLetterConfiguration

- Kind: structure
- The dead-letter handling configuration for a queue. Each queue has built-in dead-letter handling. When a record has been received `MaxReceiveCount` times without being acknowledged, it becomes a dead-letter record, and ReceiveQueueRecords no longer returns it. The dead-letter record stays in the same queue, and you work with it through ReceiveDeadLetterQueueRecords, AcknowledgeDeadLetterQueueRecords, UpdateDeadLetterQueueRecordsVisibility, and RestoreDeadLetterQueueRecords, which use the same queue ARN.<br>Dead-letter handling is enabled by default, with a `MaxReceiveCount` of 6. To use a different value, or to turn dead-letter handling off, specify this configuration in `QueueAttributes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [TargetType](shapes-1.md#targettype) | yes |  | Whether dead-letter handling is enabled for the queue. `BUILT_IN` enables it: when a record has been received `MaxReceiveCount` times without being acknowledged, it becomes a dead-letter record and ReceiveQueueRecords no longer returns it. `NONE` disables it, and an unacknowledged record continues to be redelivered until it is acknowledged or its retention period ends. |
| `MaxReceiveCount` | integer | no | range 1..1000 | The number of times a record can be received without being acknowledged before it becomes a dead-letter record. Required when `TargetType` is `BUILT_IN`. A queue that you create without `DeadLetterConfiguration` gets a `MaxReceiveCount` of 6. |

### DeadLetterQueueS3Configuration

- Kind: structure
- The Amazon S3 dead-letter queue configuration for records that cannot be delivered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:s3:::[a-z0-9._-]{3,63}$` | The Amazon Resource Name (ARN) of the dead-letter queue Amazon S3 bucket. |
| `ExpectedBucketOwner` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the expected owner of the dead-letter queue bucket. |
| `ErrorOutputPrefix` | string | no | length 1..512; pattern `^[0-9A-Za-z!\-_'.*()\/]+$` | The Amazon S3 key prefix for error records. |

### DryRunOperationException

- Kind: structure (error, client)
- The request was rejected because the DryRun parameter was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `KMS` |  |

### EnhancedMetrics

- Kind: structure
- Represents enhanced metrics types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | no | length 1..7 | List of shard-level metrics.<br>The following are the valid shard-level metrics. The value "`ALL`" enhances every metric.<br>- `IncomingBytes`<br>- `IncomingRecords`<br>- `OutgoingBytes`<br>- `OutgoingRecords`<br>- `WriteProvisionedThroughputExceeded`<br>- `ReadProvisionedThroughputExceeded`<br>- `IteratorAgeMilliseconds`<br>- `ALL`<br>For more information, see [Monitoring the Amazon Kinesis Data Streams Service with Amazon CloudWatch](https://docs.aws.amazon.com/kinesis/latest/dev/monitoring-with-cloudwatch.html) in the Amazon Kinesis Data Streams Developer Guide. |

### ExpiredIteratorException

- Kind: structure (error, client)
- The provided iterator exceeds the maximum age allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### ExpiredNextTokenException

- Kind: structure (error, client)
- The pagination token passed to the operation is expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HashKeyRange

- Kind: structure
- The range of possible hash key values for the shard, which is a set of ordered contiguous positive integers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartingHashKey` | string | yes | pattern `^(0\|([1-9]\d{0,38}))$` | The starting hash key of the hash key range. |
| `EndingHashKey` | string | yes | pattern `^(0\|([1-9]\d{0,38}))$` | The ending hash key of the hash key range. |

### InternalFailureException

- Kind: structure (error, server)
- The processing of the request failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidArgumentException

- Kind: structure (error, client)
- A specified parameter exceeds its restrictions, is not supported, or can't be used. For more information, see the returned message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSAccessDeniedException

- Kind: structure (error, client)
- The ciphertext references a key that doesn't exist or that you don't have access to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSDisabledException

- Kind: structure (error, client)
- The request was rejected because the specified KMS key isn't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSInvalidStateException

- Kind: structure (error, client)
- The request was rejected because the state of the specified resource isn't valid for this request. For more information, see [How Key State Affects Use of a Customer Master Key](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Amazon Web Services Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSNotFoundException

- Kind: structure (error, client)
- The request was rejected because the specified entity or resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSOptInRequired

- Kind: structure (error, client)
- The Amazon Web Services access key ID needs a subscription for the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### KMSThrottlingException

- Kind: structure (error, client)
- The request was denied due to request throttling. For more information about throttling, see [Limits](https://docs.aws.amazon.com/kms/latest/developerguide/limits.html#requests-per-second) in the Amazon Web Services Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### LimitExceededException

- Kind: structure (error, client)
- The requested resource exceeds the maximum number allowed, or the number of concurrent stream requests exceeds the maximum number allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### MetricsName

- Kind: enum

| Value | Description |
|---|---|
| `IncomingBytes` |  |
| `IncomingRecords` |  |
| `OutgoingBytes` |  |
| `OutgoingRecords` |  |
| `WriteProvisionedThroughputExceeded` |  |
| `ReadProvisionedThroughputExceeded` |  |
| `IteratorAgeMilliseconds` |  |
| `ALL` |  |

### MinimumThroughputBillingCommitmentInput

- Kind: structure
- Represents the request parameters for configuring minimum throughput billing commitment.<br>Note:<br>- Minimum throughput billing commitments provide cost savings on on-demand data streams in exchange for committing to a minimum level of throughput usage.<br>- Commitments have a minimum duration of 24 hours that must be honored before they can be disabled.<br>- If you attempt to disable a commitment before the minimum commitment period ends, the commitment will be scheduled for automatic disable at the earliest allowed end time.<br>- You can cancel a pending disable by enabling the commitment again before the earliest allowed end time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MinimumThroughputBillingCommitmentInputStatus](shapes-1.md#minimumthroughputbillingcommitmentinputstatus) | yes |  | The desired status of the minimum throughput billing commitment. |

### MinimumThroughputBillingCommitmentInputStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### MinimumThroughputBillingCommitmentOutput

- Kind: structure
- Represents the current status of minimum throughput billing commitment for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MinimumThroughputBillingCommitmentOutputStatus](shapes-1.md#minimumthroughputbillingcommitmentoutputstatus) | yes |  | The current status of the minimum throughput billing commitment. |
| `StartedAt` | timestamp | no |  | The timestamp when the commitment was started. |
| `EndedAt` | timestamp | no |  | The timestamp when the commitment was ended. |
| `EarliestAllowedEndAt` | timestamp | no |  | The earliest timestamp when the commitment can be ended. |

### MinimumThroughputBillingCommitmentOutputStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLED_UNTIL_EARLIEST_ALLOWED_END` |  |

### PartitionField

- Kind: structure
- Specifies a single partition field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transform` | [PartitionTransform](shapes-1.md#partitiontransform) | yes |  | The partition transform to apply. The only valid value is `TIME_HOUR`. |
| `SourceName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\.\_]+$` | The name of the source column used for partitioning. This column must be of the `timestamptz` type. |

### PartitionSpec

- Kind: structure
- Specifies how the destination table is partitioned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionFields` | list<[PartitionField](shapes-1.md#partitionfield)> | yes | length 1..10 | The list of partition fields. |

### PartitionTransform

- Kind: enum

| Value | Description |
|---|---|
| `TIME_HOUR` |  |

### ProvisionedThroughputExceededException

- Kind: structure (error, client)
- The request rate for the stream is too high, or the requested data is too large for the available throughput. Reduce the frequency or size of your requests. For more information, see [Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide, and [Error Retries and Exponential Backoff in Amazon Web Services](https://docs.aws.amazon.com/general/latest/gr/api-retries.html) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### PutRecordsRequestEntry

- Kind: structure
- Represents the output for `PutRecords`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes | length 0..10485760 | The data blob to put into the record, which is base64-encoded when the blob is serialized. When the data blob (the payload before base64-encoding) is added to the partition key size, the total size must not exceed the maximum record size (10 MiB). |
| `ExplicitHashKey` | string | no | pattern `^(0\|([1-9]\d{0,38}))$` | The hash value used to determine explicitly the shard that the data record is assigned to by overriding the partition key hash. |
| `PartitionKey` | string | no | length 1..256 | Determines which shard in the stream the data record is assigned to. Partition keys are Unicode strings with a maximum length limit of 256 characters for each key. Amazon Kinesis Data Streams uses the partition key as input to a hash function that maps the partition key and associated data to a specific shard. Specifically, an MD5 hash function is used to map partition keys to 128-bit integer values and to map associated data records to shards. As a result of this hashing mechanism, all data records with the same partition key map to the same shard within the stream.<br>If the stream uses the `USER_PARTITION_KEY` record distribution strategy (the default), a partition key is required for each record. If the stream uses the `AUTO` record distribution strategy, the partition key is optional and any value you provide is ignored, along with any `ExplicitHashKey` you provide. In that case, Amazon Kinesis Data Streams distributes records across shards using service-managed algorithms. For more information, see `UpdateStreamRecordDistributionStrategy`. |

### PutRecordsResultEntry

- Kind: structure
- Represents the result of an individual record from a `PutRecords` request. A record that is successfully added to a stream includes `SequenceNumber` and `ShardId` in the result. A record that fails to be added to the stream includes `ErrorCode` and `ErrorMessage` in the result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SequenceNumber` | string | no | pattern `^(0\|([1-9]\d{0,128}))$` | The sequence number for an individual record result. |
| `ShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID for an individual record result. |
| `ErrorCode` | string | no |  | The error code for an individual record result. `ErrorCodes` can be either `ProvisionedThroughputExceededException` or `InternalFailure`. |
| `ErrorMessage` | string | no |  | The error message for an individual record result. An `ErrorCode` value of `ProvisionedThroughputExceededException` has an error message that includes the account ID, stream name, and shard ID. An `ErrorCode` value of `InternalFailure` has the error message `"Internal Service Failure"`. |

### QueueAttributes

- Kind: structure
- The configuration attributes for a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisibilityTimeoutSeconds` | integer | no | range 0..43200 | The duration, in seconds, that a record is in flight and not visible to any consumer instance after it is received. A record that is not acknowledged before this duration elapses becomes visible in the queue again and can be received by any consumer instance. If you omit this attribute when you create a queue, the queue uses 30 seconds. |
| `DeadLetterConfiguration` | [DeadLetterConfiguration](shapes-1.md#deadletterconfiguration) | no |  | The dead-letter handling configuration for the queue. If you omit this attribute, dead-letter handling is enabled with a `MaxReceiveCount` of 6. If you specify it with a `TargetType` of `BUILT_IN`, you must also specify `MaxReceiveCount`. |

### QueueDescription

- Kind: structure
- A description of a queue. Returned by CreateQueue, UpdateQueue, and DescribeQueue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the queue. |
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue. The resource identifier in the ARN is generated when the queue is created and is not derived from `QueueName`. Use the returned `QueueARN` to identify the queue in subsequent requests. |
| `QueueStatus` | [QueueStatus](shapes-1.md#queuestatus) | yes |  | The current status of the queue. |
| `QueueCreationTimestamp` | timestamp | yes |  | The time the queue was created. |
| `StreamConfigurationList` | list<[QueueStreamConfiguration](shapes-1.md#queuestreamconfiguration)> | yes | length 1..10000 | The data stream the queue delivers records from, and the position in that stream where delivery begins. The list contains exactly one entry, because a queue delivers records from a single data stream. |
| `QueueAttributes` | [QueueAttributes](shapes-1.md#queueattributes) | no |  | The configuration attributes of the queue. |

### QueueRecord

- Kind: structure
- A data stream record, as delivered through a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The identifier you use to acknowledge this record, change its visibility, or restore it after it becomes a dead-letter record. A new receipt handle is issued each time the record is received. |
| `RecordId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the record. This value stays the same across every delivery of the record, and it is the same in every queue on the stream that delivers the record. To identify a single delivery, use `ReceiptHandle` instead. |
| `PartitionKey` | string | no | length 1..256 | The partition key the record was written to the data stream with. |
| `Data` | blob | yes | length 0..10485760 | The data blob of the record. Amazon Kinesis Data Streams does not inspect, interpret, or change the data. |
| `ApproximateArrivalTimestamp` | timestamp | yes |  | The approximate time the record arrived in the data stream. The difference between this value and the current time is how long the record took to reach your queue consumer. |
| `FirstReceiveTimestamp` | timestamp | yes |  | The approximate time the record was first received from the queue. |
| `ReceiveCount` | integer | yes | range 0.. | The number of times this record has been received without being acknowledged. |

### QueueStartingPosition

- Kind: structure
- The position in a data stream from which a queue begins delivering records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [QueueStartingPositionType](shapes-1.md#queuestartingpositiontype) | yes |  | You can set the starting position to one of the following values:<br>`LATEST`: Delivers records that arrive after you create the queue. This is the default.<br>`TRIM_HORIZON`: Start delivering at the last untrimmed record in the stream, which is the oldest record the stream still retains.<br>`AT_TIMESTAMP`: Delivers records that arrive at or after a time stamp that you provide. |
| `Timestamp` | timestamp | no |  | The approximate time from which the queue begins delivering records. Records that arrive at approximately this time or later are delivered.<br>In a request, specify this value only when `Type` is `AT_TIMESTAMP`. It is required in that case, and specifying it for any other type returns a `ValidationException`.<br>In a response, this value is approximate and reflects the queue's effective starting position. While the queue is `CREATING`, the response echoes what you configured: for `AT_TIMESTAMP`, the timestamp you provided, and for `TRIM_HORIZON` and `LATEST`, this member is absent because the effective position is not yet determined. Once the queue is `ACTIVE`, the response always includes this member. For `AT_TIMESTAMP`, it is the timestamp you provided or the earliest time the stream can be read from, whichever is later. |

### QueueStartingPositionType

- Kind: enum

| Value | Description |
|---|---|
| `TRIM_HORIZON` |  |
| `LATEST` |  |
| `AT_TIMESTAMP` |  |

### QueueStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |

### QueueStreamConfiguration

- Kind: structure
- The data stream a queue delivers records from, and the position in that stream where delivery begins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the data stream. |
| `StartingPosition` | [QueueStartingPosition](shapes-1.md#queuestartingposition) | no |  | The position in the stream from which the queue begins delivering records. The default is `LATEST`. |

### QueueStreamFilter

- Kind: structure
- Filters the queues returned by ListQueues to those created on a particular data stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the data stream to filter on. |
| `StreamCreationTimestamp` | timestamp | no |  | The time the data stream was created. Specify this value to distinguish between a deleted stream and a stream that was recreated with the same name. |

### QueueStreamIdentifier

- Kind: structure
- Identifies a data stream associated with a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the data stream. |
| `StreamCreationTimestamp` | timestamp | yes |  | The time the data stream was created. |

### QueueSummary

- Kind: structure
- A summary of a queue. Returned by ListQueues. To retrieve a queue's configuration attributes, use DescribeQueue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the queue. |
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue. |
| `QueueStatus` | [QueueStatus](shapes-1.md#queuestatus) | yes |  | The current status of the queue. |
| `QueueCreationTimestamp` | timestamp | yes |  | The time the queue was created. |
| `Streams` | list<[QueueStreamIdentifier](shapes-1.md#queuestreamidentifier)> | yes | length 1..10000 | The data stream the queue delivers records from. |

### Record

- Kind: structure
- The unit of data of the Kinesis data stream, which is composed of a sequence number, a partition key, and a data blob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SequenceNumber` | string | yes | pattern `^(0\|([1-9]\d{0,128}))$` | The unique identifier of the record within its shard. |
| `ApproximateArrivalTimestamp` | timestamp | no |  | The approximate time that the record was inserted into the stream. |
| `Data` | blob | yes | length 0..10485760 | The data blob. The data in the blob is both opaque and immutable to Kinesis Data Streams, which does not inspect, interpret, or change the data in the blob in any way. When the data blob (the payload before base64-encoding) is added to the partition key size, the total size must not exceed the maximum record size (10 MiB). |
| `PartitionKey` | string | no | length 1..256 | Identifies which shard in the stream the data record is assigned to.<br>For a stream that uses the `AUTO` record distribution strategy, this value is not returned if the producer did not provide a partition key when writing the record. If the producer provided a partition key, the original value is returned even though it was not used to determine shard placement. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The encryption type used on the record. This parameter can be one of the following values:<br>- `NONE`: Do not encrypt the records in the stream.<br>- `KMS`: Use server-side encryption on the records in the stream using a customer-managed Amazon Web Services KMS key. |

### RecordConfiguration

- Kind: structure
- Specifies the format of records read from the source stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatType` | [RecordFormatType](shapes-1.md#recordformattype) | yes |  | The format of records on the source stream. Valid values:<br>- `GSR_JSON` - Supported only for streaming table (Amazon S3 Tables) destinations.<br>- `JSON` - Supported for both general purpose Amazon S3 and streaming table destinations.<br>- `STRING` - Supported only for general purpose Amazon S3 destinations.<br>- `BYTE_ARRAY` - Supported only for general purpose Amazon S3 destinations. |
| `GSRSchemaARN` | string | no | length 1..512; pattern `^arn:aws[-a-z0-9]*:glue:[-a-z0-9]+:\d{12}:schema/[-a-zA-Z0-9_$#.]+/[-a-zA-Z0-9_$#.]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Glue Schema Registry schema used to validate records. Required when the channel destination is a streaming table. |

### RecordDistributionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `USER_PARTITION_KEY` |  |

### RecordFormatType

- Kind: enum

| Value | Description |
|---|---|
| `GSR_JSON` |  |
| `JSON` |  |
| `STRING` |  |
| `BYTE_ARRAY` |  |

### ResourceInUseException

- Kind: structure (error, client)
- The resource is not available for this operation. For successful operation, the resource must be in the `ACTIVE` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The requested resource could not be found. The stream might not be specified correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### RestoreDeadLetterQueueRecordsErrorEntry

- Kind: structure
- A dead-letter record that was not restored, and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was not restored. |
| `ErrorCode` | string | yes |  | A code identifying the type of failure. One of `ResourceNotFoundException`, `InvalidArgumentException`, `ThrottlingException`, or `InternalFailureException`. |
| `ErrorMessage` | string | no |  | A description of the cause of the failure. |

### RestoreDeadLetterQueueRecordsRequestEntry

- Kind: structure
- A dead-letter record to restore, identified by its receipt handle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record to restore, as returned by ReceiveDeadLetterQueueRecords. |

### RestoreDeadLetterQueueRecordsResultEntry

- Kind: structure
- A dead-letter record that was restored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record that was restored. |

### S3CompressionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |
| `ZSTD` |  |

### S3DestinationConfiguration

- Kind: structure
- The configuration for delivery to a general purpose Amazon S3 bucket. Used in CreateChannel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | no |  | The maximum age, in seconds, of undelivered data before the channel delivers it to the destination. The default value is 300 seconds. |
| `DeadLetterQueueS3Configuration` | [DeadLetterQueueS3Configuration](shapes-1.md#deadletterqueues3configuration) | no |  | The dead-letter queue configuration for records that cannot be delivered. Optional for general purpose Amazon S3 destinations. If not specified, it defaults to the destination bucket with an error prefix. |
| `StorageConfiguration` | [S3StorageConfiguration](shapes-1.md#s3storageconfiguration) | yes |  | The Amazon S3 storage configuration for the channel. |

### S3DestinationDescription

- Kind: structure
- The configuration for delivery to a general purpose Amazon S3 bucket. Returned in ChannelDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum age, in seconds, of undelivered data. |
| `DeadLetterQueueS3Configuration` | [DeadLetterQueueS3Configuration](shapes-1.md#deadletterqueues3configuration) | yes |  | The dead-letter queue configuration for records that cannot be delivered. |
| `StorageConfiguration` | [S3StorageConfiguration](shapes-1.md#s3storageconfiguration) | yes |  | The Amazon S3 storage configuration for the channel. |

### S3DestinationUpdateInput

- Kind: structure
- The updated configuration for a general purpose Amazon S3 destination. Used in UpdateChannel. Only `DataFreshnessInSeconds` can be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum age, in seconds, of undelivered data before the channel delivers it to the destination. |

### S3StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `INTELLIGENT_TIERING` |  |
| `GLACIER_IR` |  |

### S3StorageConfiguration

- Kind: structure
- The Amazon S3 storage settings for a general purpose Amazon S3 destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:s3:::[a-z0-9._-]{3,63}$` | The Amazon Resource Name (ARN) of the destination Amazon S3 bucket. |
| `ExpectedBucketOwner` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the expected owner of the destination bucket. This value helps prevent delivery to an unintended bucket if ownership changes. |
| `OutputKeyTemplate` | string | no | length 1..1024; pattern `^[0-9A-Za-z!\-_'.*()\/=:{}]+$` | The template used to construct the Amazon S3 object key for delivered objects. If not specified, a default template is used. |
| `StorageClass` | [S3StorageClass](shapes-1.md#s3storageclass) | no |  | The Amazon S3 storage class for delivered objects. Valid values:<br>- `STANDARD` - The default storage class, for frequently accessed data.<br>- `INTELLIGENT_TIERING` - Automatically moves objects to the most cost-effective access tier based on usage patterns.<br>- `GLACIER_IR` - Low-cost storage for rarely accessed data that requires millisecond retrieval. |
| `CompressionType` | [S3CompressionType](shapes-1.md#s3compressiontype) | yes |  | The compression applied to delivered objects. Valid values:<br>- `NONE` - No compression.<br>- `GZIP` - gzip compression.<br>- `ZSTD` - Zstandard compression. |

### S3TablesCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ZSTD` |  |
| `SNAPPY` |  |

### S3TablesConfiguration

- Kind: structure
- Specifies a destination streaming table on Apache Iceberg.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketARN` | string | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:s3tables:[-a-z0-9]+:\d{12}:bucket/[a-z0-9_-]{3,63}$` | The Amazon Resource Name (ARN) of the Amazon S3 table bucket. |
| `Namespace` | string | yes | length 1..255; pattern `^[0-9a-z_]+$` | The namespace (database) of the destination table. |
| `TableName` | string | yes | length 1..255; pattern `^[0-9a-z_]+$` | The name of the destination table. Amazon Kinesis Data Streams creates this table in the specified table bucket. |
| `CompressionType` | [S3TablesCompressionType](shapes-1.md#s3tablescompressiontype) | yes |  | The compression applied to Parquet data files. Valid values:<br>- `NONE` - No compression.<br>- `ZSTD` - Zstandard compression.<br>- `SNAPPY` - Snappy compression. |
| `PartitionSpec` | [PartitionSpec](shapes-1.md#partitionspec) | no |  | The partitioning specification for the destination table. |

### S3TablesDestinationConfiguration

- Kind: structure
- The configuration for delivery to streaming tables on Apache Iceberg. Used in CreateChannel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | no |  | The maximum age, in seconds, of undelivered data before the channel delivers it to the destination. The default value is 300 seconds. |
| `DeadLetterQueueS3Configuration` | [DeadLetterQueueS3Configuration](shapes-1.md#deadletterqueues3configuration) | yes |  | The dead-letter queue configuration for records that cannot be delivered. Required for streaming table destinations. |
| `S3TablesConfigurationList` | list<[S3TablesConfiguration](shapes-1.md#s3tablesconfiguration)> | yes | length 1..10000 | The list of streaming table configurations. Currently, one table is supported per channel. |

### S3TablesDestinationDescription

- Kind: structure
- The configuration for delivery to streaming tables on Apache Iceberg. Returned in ChannelDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum age, in seconds, of undelivered data. |
| `DeadLetterQueueS3Configuration` | [DeadLetterQueueS3Configuration](shapes-1.md#deadletterqueues3configuration) | yes |  | The dead-letter queue configuration for records that cannot be delivered. |
| `S3TablesConfigurationList` | list<[S3TablesConfiguration](shapes-1.md#s3tablesconfiguration)> | yes | length 1..10000 | The list of streaming table configurations. |

### S3TablesDestinationUpdateInput

- Kind: structure
- The updated configuration for a streaming table destination. Used in UpdateChannel. Only `DataFreshnessInSeconds` can be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFreshnessInSeconds` | integer | yes |  | The maximum age, in seconds, of undelivered data before the channel delivers it to the destination. |

### ScalingType

- Kind: enum

| Value | Description |
|---|---|
| `UNIFORM_SCALING` |  |

### SequenceNumberRange

- Kind: structure
- The range of possible sequence numbers for the shard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartingSequenceNumber` | string | yes | pattern `^(0\|([1-9]\d{0,128}))$` | The starting sequence number for the range. |
| `EndingSequenceNumber` | string | no | pattern `^(0\|([1-9]\d{0,128}))$` | The ending sequence number for the range. Shards that are in the OPEN state have an ending sequence number of `null`. |

### Shard

- Kind: structure
- A uniquely identified group of data records in a Kinesis data stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the shard within the stream. |
| `ParentShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard's parent. |
| `AdjacentParentShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard adjacent to the shard's parent. |
| `HashKeyRange` | [HashKeyRange](shapes-1.md#hashkeyrange) | yes |  | The range of possible hash key values for the shard, which is a set of ordered contiguous positive integers. |
| `SequenceNumberRange` | [SequenceNumberRange](shapes-1.md#sequencenumberrange) | yes |  | The range of possible sequence numbers for the shard. |

### ShardFilter

- Kind: structure
- The request parameter used to filter out the response of the `ListShards` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ShardFilterType](shapes-1.md#shardfiltertype) | yes |  | The shard type specified in the `ShardFilter` parameter. This is a required property of the `ShardFilter` parameter.<br>You can specify the following valid values:<br>- `AFTER_SHARD_ID` - the response includes all the shards, starting with the shard whose ID immediately follows the `ShardId` that you provided.<br>- `AT_TRIM_HORIZON` - the response includes all the shards that were open at `TRIM_HORIZON`.<br>- `FROM_TRIM_HORIZON` - (default), the response includes all the shards within the retention period of the data stream (trim to tip).<br>- `AT_LATEST` - the response includes only the currently open shards of the data stream.<br>- `AT_TIMESTAMP` - the response includes all shards whose start timestamp is less than or equal to the given timestamp and end timestamp is greater than or equal to the given timestamp or still open.<br>- `FROM_TIMESTAMP` - the response incldues all closed shards whose end timestamp is greater than or equal to the given timestamp and also all open shards. Corrected to `TRIM_HORIZON` of the data stream if `FROM_TIMESTAMP` is less than the `TRIM_HORIZON` value. |
| `ShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The exclusive start `shardID` speified in the `ShardFilter` parameter. This property can only be used if the `AFTER_SHARD_ID` shard type is specified. |
| `Timestamp` | timestamp | no |  | The timestamps specified in the `ShardFilter` parameter. A timestamp is a Unix epoch date with precision in milliseconds. For example, 2016-04-04T19:58:46.480-00:00 or 1459799926.480. This property can only be used if `FROM_TIMESTAMP` or `AT_TIMESTAMP` shard types are specified. |

### ShardFilterType

- Kind: enum

| Value | Description |
|---|---|
| `AFTER_SHARD_ID` |  |
| `AT_TRIM_HORIZON` |  |
| `FROM_TRIM_HORIZON` |  |
| `AT_LATEST` |  |
| `AT_TIMESTAMP` |  |
| `FROM_TIMESTAMP` |  |

### ShardIteratorType

- Kind: enum

| Value | Description |
|---|---|
| `AT_SEQUENCE_NUMBER` |  |
| `AFTER_SEQUENCE_NUMBER` |  |
| `TRIM_HORIZON` |  |
| `LATEST` |  |
| `AT_TIMESTAMP` |  |

### StartingPosition

- Kind: structure
- The starting position in the data stream from which to start streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ShardIteratorType](shapes-1.md#sharditeratortype) | yes |  | You can set the starting position to one of the following values:<br>`AT_SEQUENCE_NUMBER`: Start streaming from the position denoted by the sequence number specified in the `SequenceNumber` field.<br>`AFTER_SEQUENCE_NUMBER`: Start streaming right after the position denoted by the sequence number specified in the `SequenceNumber` field.<br>`AT_TIMESTAMP`: Start streaming from the position denoted by the time stamp specified in the `Timestamp` field.<br>`TRIM_HORIZON`: Start streaming at the last untrimmed record in the shard, which is the oldest data record in the shard.<br>`LATEST`: Start streaming just after the most recent record in the shard, so that you always read the most recent data in the shard. |
| `SequenceNumber` | string | no | pattern `^(0\|([1-9]\d{0,128}))$` | The sequence number of the data record in the shard from which to start streaming. To specify a sequence number, set `StartingPosition` to `AT_SEQUENCE_NUMBER` or `AFTER_SEQUENCE_NUMBER`. |
| `Timestamp` | timestamp | no |  | The time stamp of the data record from which to start reading. To specify a time stamp, set `StartingPosition` to `Type AT_TIMESTAMP`. A time stamp is the Unix epoch date with precision in milliseconds. For example, `2016-04-04T19:58:46.480-00:00` or `1459799926.480`. If a record with this exact time stamp does not exist, records will be streamed from the next (later) record. If the time stamp is older than the current trim horizon, records will be streamed from the oldest untrimmed data record (`TRIM_HORIZON`). |

### StreamDescription

- Kind: structure
- Represents the output for DescribeStream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream being described. |
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) for the stream being described. |
| `StreamStatus` | [StreamStatus](shapes-1.md#streamstatus) | yes |  | The current status of the stream being described. The stream status is one of the following states:<br>- `CREATING` - The stream is being created. Kinesis Data Streams immediately returns and sets `StreamStatus` to `CREATING`.<br>- `DELETING` - The stream is being deleted. The specified stream is in the `DELETING` state until Kinesis Data Streams completes the deletion.<br>- `ACTIVE` - The stream exists and is ready for read and write operations or deletion. You should perform read and write operations only on an `ACTIVE` stream.<br>- `UPDATING` - Shards in the stream are being merged or split. Read and write operations continue to work while the stream is in the `UPDATING` state. |
| `StreamModeDetails` | [StreamModeDetails](shapes-1.md#streammodedetails) | no |  | Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. |
| `Shards` | list<[Shard](shapes-1.md#shard)> | yes |  | The shards that comprise the stream. |
| `HasMoreShards` | boolean | yes |  | If set to `true`, more shards in the stream are available to describe. |
| `RetentionPeriodHours` | integer | yes |  | The current retention period, in hours. Minimum value of 24. Maximum value of 168. |
| `StreamCreationTimestamp` | timestamp | yes |  | The approximate time that the stream was created. |
| `EnhancedMonitoring` | list<[EnhancedMetrics](shapes-1.md#enhancedmetrics)> | yes |  | Represents the current enhanced monitoring settings of the stream. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The server-side encryption type used on the stream. This parameter can be one of the following values:<br>- `NONE`: Do not encrypt the records in the stream.<br>- `KMS`: Use server-side encryption on the records in the stream using a customer-managed Amazon Web Services KMS key. |
| `KeyId` | string | no | length 1..2048 | The GUID for the customer-managed Amazon Web Services KMS key to use for encryption. This value can be a globally unique identifier, a fully specified ARN to either an alias or a key, or an alias name prefixed by "alias/".You can also use a master key owned by Kinesis Data Streams by specifying the alias `aws/kinesis`.<br>- Key ARN example: `arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- Alias ARN example: `arn:aws:kms:us-east-1:123456789012:alias/MyAliasName`<br>- Globally unique key ID example: `12345678-1234-1234-1234-123456789012`<br>- Alias name example: `alias/MyAliasName`<br>- Master key owned by Kinesis Data Streams: `alias/aws/kinesis` |

### StreamDescriptionSummary

- Kind: structure
- Represents the output for DescribeStreamSummary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream being described. |
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) for the stream being described. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `StreamStatus` | [StreamStatus](shapes-1.md#streamstatus) | yes |  | The current status of the stream being described. The stream status is one of the following states:<br>- `CREATING` - The stream is being created. Kinesis Data Streams immediately returns and sets `StreamStatus` to `CREATING`.<br>- `DELETING` - The stream is being deleted. The specified stream is in the `DELETING` state until Kinesis Data Streams completes the deletion.<br>- `ACTIVE` - The stream exists and is ready for read and write operations or deletion. You should perform read and write operations only on an `ACTIVE` stream.<br>- `UPDATING` - Shards in the stream are being merged or split. Read and write operations continue to work while the stream is in the `UPDATING` state. |
| `StreamModeDetails` | [StreamModeDetails](shapes-1.md#streammodedetails) | no |  | Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. |
| `RetentionPeriodHours` | integer | yes |  | The current retention period, in hours. |
| `StreamCreationTimestamp` | timestamp | yes |  | The approximate time that the stream was created. |
| `EnhancedMonitoring` | list<[EnhancedMetrics](shapes-1.md#enhancedmetrics)> | yes |  | Represents the current enhanced monitoring settings of the stream. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The encryption type used. This value is one of the following:<br>- `KMS`<br>- `NONE` |
| `KeyId` | string | no | length 1..2048 | The GUID for the customer-managed Amazon Web Services KMS key to use for encryption. This value can be a globally unique identifier, a fully specified ARN to either an alias or a key, or an alias name prefixed by "alias/".You can also use a master key owned by Kinesis Data Streams by specifying the alias `aws/kinesis`.<br>- Key ARN example: `arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- Alias ARN example: `arn:aws:kms:us-east-1:123456789012:alias/MyAliasName`<br>- Globally unique key ID example: `12345678-1234-1234-1234-123456789012`<br>- Alias name example: `alias/MyAliasName`<br>- Master key owned by Kinesis Data Streams: `alias/aws/kinesis` |
| `OpenShardCount` | integer | yes | range 0..1000000 | The number of open shards in the stream. |
| `ConsumerCount` | integer | no | range 0..1000000 | The number of enhanced fan-out consumers registered with the stream. Queues are not included in this count, even though they share the stream's registered consumer limit with enhanced fan-out consumers. `QueueCount` reports the number of queues. |
| `WarmThroughput` | [WarmThroughputObject](shapes-1.md#warmthroughputobject) | no |  | The warm throughput in MB/s for the stream. This represents the throughput capacity that will be immediately available for write operations. |
| `MaxRecordSizeInKiB` | integer | no | range 1024..10240 | The maximum record size of a single record in kibibyte (KiB) that you can write to, and read from a stream. |
| `ChannelCount` | integer | no | range 0..1000000 | The number of channels associated with the stream. |
| `RecordDistributionStrategy` | [RecordDistributionStrategy](shapes-1.md#recorddistributionstrategy) | no |  | The record distribution strategy that the stream currently uses. A value of `AUTO` indicates that Amazon Kinesis Data Streams distributes records across shards using service-managed algorithms. A value of `USER_PARTITION_KEY` indicates that shard placement is determined by the partition key that producers supply. This field is only present for streams that use the on-demand capacity mode. |
| `QueueCount` | integer | no | range 0..1000000 | The number of queues created on the data stream. |

### StreamFilter

- Kind: structure
- Filters ListChannels results by source stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the source stream to filter by. |
| `StreamCreationTimestamp` | timestamp | no |  | The creation timestamp of the source stream. |

### StreamMode

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONED` |  |
| `ON_DEMAND` |  |

### StreamModeDetails

- Kind: structure
- Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamMode` | [StreamMode](shapes-1.md#streammode) | yes |  | Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. |

### StreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |

### StreamSummary

- Kind: structure
- The summary of a stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of a stream. |
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamStatus` | [StreamStatus](shapes-1.md#streamstatus) | yes |  | The status of the stream. |
| `StreamModeDetails` | [StreamModeDetails](shapes-1.md#streammodedetails) | no |  |  |
| `StreamCreationTimestamp` | timestamp | no |  | The timestamp at which the stream was created. |

### SubscribeToShardEvent

- Kind: structure
- After you call SubscribeToShard, Kinesis Data Streams sends events of this type over an HTTP/2 connection to your consumer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> | yes |  |  |
| `ContinuationSequenceNumber` | string | yes | pattern `^(0\|([1-9]\d{0,128}))$` | Use this as `SequenceNumber` in the next call to SubscribeToShard, with `StartingPosition` set to `AT_SEQUENCE_NUMBER` or `AFTER_SEQUENCE_NUMBER`. Use `ContinuationSequenceNumber` for checkpointing because it captures your shard progress even when no data is written to the shard. |
| `MillisBehindLatest` | long | yes | range 0.. | The number of milliseconds the read records are from the tip of the stream, indicating how far behind current time the consumer is. A value of zero indicates that record processing is caught up, and there are no new records to process at this moment. |
| `ChildShards` | list<[ChildShard](shapes-1.md#childshard)> | no |  | The list of the child shards of the current shard, returned only at the end of the current shard. |

### SubscribeToShardEventStream

- Kind: union
- This is a tagged union for all of the types of events an enhanced fan-out consumer can receive over HTTP/2 after a call to SubscribeToShard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscribeToShardEvent` | [SubscribeToShardEvent](shapes-1.md#subscribetoshardevent) | no |  | After you call SubscribeToShard, Kinesis Data Streams sends events of this type to your consumer. For an example of how to handle these events, see Develop enhanced fan-out consumers with the Amazon Web Services SDK for Java. |
| `ResourceNotFoundException` | [ResourceNotFoundException](shapes-1.md#resourcenotfoundexception) | no |  |  |
| `ResourceInUseException` | [ResourceInUseException](shapes-1.md#resourceinuseexception) | no |  |  |
| `KMSDisabledException` | [KMSDisabledException](shapes-1.md#kmsdisabledexception) | no |  |  |
| `KMSInvalidStateException` | [KMSInvalidStateException](shapes-1.md#kmsinvalidstateexception) | no |  |  |
| `KMSAccessDeniedException` | [KMSAccessDeniedException](shapes-1.md#kmsaccessdeniedexception) | no |  |  |
| `KMSNotFoundException` | [KMSNotFoundException](shapes-1.md#kmsnotfoundexception) | no |  |  |
| `KMSOptInRequired` | [KMSOptInRequired](shapes-1.md#kmsoptinrequired) | no |  |  |
| `KMSThrottlingException` | [KMSThrottlingException](shapes-1.md#kmsthrottlingexception) | no |  |  |
| `InternalFailureException` | [InternalFailureException](shapes-1.md#internalfailureexception) | no |  | The processing of the request failed because of an unknown error, exception, or failure. |

### Tag

- Kind: structure
- Metadata assigned to the stream or consumer, consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A unique identifier for the tag. Maximum length: 128 characters. Valid characters: Unicode letters, digits, white space, \_ . / = + - % @ |
| `Value` | string | no | length 0..256 | An optional string, typically used to describe or define the tag. Maximum length: 256 characters. Valid characters: Unicode letters, digits, white space, \_ . / = + - % @ |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `BUILT_IN` |  |
| `NONE` |  |

### ThrottlingException

- Kind: structure (error, client)
- The request was denied because the request rate is too high. Reduce the frequency of your requests, and retry them with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### UpdateDeadLetterQueueRecordsVisibilityErrorEntry

- Kind: structure
- A dead-letter record whose visibility timeout was not changed, and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record whose visibility timeout was not changed. |
| `ErrorCode` | string | yes |  | A code identifying the type of failure. One of `ResourceNotFoundException`, `InvalidArgumentException`, `ThrottlingException`, or `InternalFailureException`. |
| `ErrorMessage` | string | no |  | A description of the cause of the failure. |

### UpdateDeadLetterQueueRecordsVisibilityRequestEntry

- Kind: structure
- A dead-letter record whose visibility timeout is changed, and the new visibility timeout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record, as returned by ReceiveDeadLetterQueueRecords. |
| `VisibilityTimeoutSeconds` | integer | yes | range 0..43200 | The new duration, in seconds, that the record is in flight and not visible to any consumer instance, measured from when this request is processed. Specify `0` to make the record visible immediately. |

### UpdateDeadLetterQueueRecordsVisibilityResultEntry

- Kind: structure
- A dead-letter record whose visibility timeout was changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record whose visibility timeout was changed. |

### UpdateQueueRecordsVisibilityErrorEntry

- Kind: structure
- A record whose visibility timeout was not changed, and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record whose visibility timeout was not changed. |
| `ErrorCode` | string | yes |  | A code identifying the type of failure. One of `ResourceNotFoundException`, `InvalidArgumentException`, `ThrottlingException`, or `InternalFailureException`. |
| `ErrorMessage` | string | no |  | A description of the cause of the failure. |

### UpdateQueueRecordsVisibilityRequestEntry

- Kind: structure
- A record whose visibility timeout is changed, and the new visibility timeout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record, as returned by ReceiveQueueRecords. |
| `VisibilityTimeoutSeconds` | integer | yes | range 0..43200 | The new duration, in seconds, that the record is in flight and not visible to any consumer instance, measured from when this request is processed. Specify `0` to make the record visible in the queue immediately. |

### UpdateQueueRecordsVisibilityResultEntry

- Kind: structure
- A record whose visibility timeout was changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceiptHandle` | string | yes | length 1..1024 | The receipt handle of the record whose visibility timeout was changed. |

### ValidationException

- Kind: structure (error, client)
- The request failed validation. For example, a parameter value is not valid, a combination of parameters is not supported, or the operation is not supported for the stream's capacity mode. The error message describes the specific reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WarmThroughputObject

- Kind: structure
- Represents the warm throughput configuration on the stream. This is only present for On-Demand Kinesis Data Streams in accounts that have `MinimumThroughputBillingCommitment` enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetMiBps` | integer | no | range 0.. | The target warm throughput value on the stream. This indicates that the stream is currently scaling towards this target value. |
| `CurrentMiBps` | integer | no | range 0.. | The current warm throughput value on the stream. This is the write throughput in MiBps that the stream is currently scaled to handle. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis/service/2013-12-02/kinesis-2013-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
