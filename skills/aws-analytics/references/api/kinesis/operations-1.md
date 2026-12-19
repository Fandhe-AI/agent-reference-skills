---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis/service/2013-12-02/kinesis-2013-12-02.json
---

# Amazon Kinesis operations (kinesis)

## Signature / Usage

Operations of `kinesis` (sdkId `Kinesis`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcknowledgeDeadLetterQueueRecords`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Kinesis_20131202.AcknowledgeDeadLetterQueueRecords
```

## Options / Props

### `AcknowledgeDeadLetterQueueRecords`

- Acknowledges up to 10 dead-letter records in the specified queue, so the queue doesn't return them again. The result for each entry is reported individually in the response.<br>Acknowledging a record does not affect the record in the data stream. That record remains available to stream consumers and to other queues on the same stream for the rest of its retention period.<br>Because the request can result in a combination of successful and unsuccessful entries, check the `Failed` list even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.AcknowledgeDeadLetterQueueRecords`
- CLI: `aws kinesis acknowledge-dead-letter-queue-records`
- boto3: `acknowledge_dead_letter_queue_records` (client `kinesis`)
- IAM actions: `kinesis:AcknowledgeDeadLetterQueueRecords`

Request (`AcknowledgeDeadLetterQueueRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue whose dead-letter records are acknowledged. |
| `Entries` | list<[AcknowledgeDeadLetterQueueRecordsRequestEntry](shapes-1.md#acknowledgedeadletterqueuerecordsrequestentry)> | yes | length 1..10 | The dead-letter records to acknowledge, identified by their receipt handles. |

Response (`AcknowledgeDeadLetterQueueRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[AcknowledgeDeadLetterQueueRecordsResultEntry](shapes-1.md#acknowledgedeadletterqueuerecordsresultentry)> |  | The records that were acknowledged. |
| `Failed` | list<[AcknowledgeDeadLetterQueueRecordsErrorEntry](shapes-1.md#acknowledgedeadletterqueuerecordserrorentry)> |  | The records that were not acknowledged, each with the reason the entry failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `AcknowledgeQueueRecords`

- Acknowledges up to 10 records from the specified queue. After a record is acknowledged, the queue does not deliver it again. The result for each entry is reported individually in the response.<br>Acknowledging a record does not affect the record in the data stream. That record remains available to stream consumers and to other queues on the same stream for the rest of its retention period.<br>Because the request can result in a combination of successful and unsuccessful entries, check the `Failed` list even when the call returns an HTTP status code of `200`.<br>On rare occasions, you can receive a record again after you acknowledge it. Design your queue consumer to be idempotent, so that processing the same record more than once is safe.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.AcknowledgeQueueRecords`
- CLI: `aws kinesis acknowledge-queue-records`
- boto3: `acknowledge_queue_records` (client `kinesis`)
- IAM actions: `kinesis:AcknowledgeQueueRecords`

Request (`AcknowledgeQueueRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue the records were received from. |
| `Entries` | list<[AcknowledgeQueueRecordsRequestEntry](shapes-1.md#acknowledgequeuerecordsrequestentry)> | yes | length 1..10 | The records to acknowledge, identified by their receipt handles. |

Response (`AcknowledgeQueueRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[AcknowledgeQueueRecordsResultEntry](shapes-1.md#acknowledgequeuerecordsresultentry)> |  | The records that were acknowledged. |
| `Failed` | list<[AcknowledgeQueueRecordsErrorEntry](shapes-1.md#acknowledgequeuerecordserrorentry)> |  | The records that were not acknowledged, each with the reason the entry failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `AddTagsToStream`

- Adds or updates tags for the specified Kinesis data stream. You can assign up to 50 tags to a data stream.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>If tags have already been assigned to the stream, `AddTagsToStream` overwrites any existing tags that correspond to the specified tag keys.<br>AddTagsToStream has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.AddTagsToStream`
- CLI: `aws kinesis add-tags-to-stream`
- boto3: `add_tags_to_stream` (client `kinesis`)
- IAM actions: `kinesis:AddTagsToStream`

Request (`AddTagsToStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream. |
| `Tags` | map<string, string> | yes | length 1..200 | A set of up to 50 key-value pairs to use to create the tags. A tag consists of a required key and an optional value. You can add up to 50 tags per resource. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateChannel`

- Creates a channel that delivers records from a Kinesis data stream to a destination. A channel reads records from the specified stream and writes them to streaming tables on Apache Iceberg (Amazon S3 Tables) or to a general purpose Amazon S3 bucket.<br>You must specify either `S3DestinationConfiguration` or `S3TablesDestinationConfiguration`, but not both.<br>To use this operation, you must have permission to pass the specified service execution IAM role to Amazon Kinesis Data Streams (the `iam:PassRole` permission on that role).<br>Creating a channel is an asynchronous operation. Upon receiving the request, Amazon Kinesis Data Streams returns immediately with the channel in the `CREATING` state. After provisioning is complete, Amazon Kinesis Data Streams sets the state to `ACTIVE`. You can use DescribeChannel to check the current state.<br>This operation is only supported for data streams with the on-demand capacity mode.<br>This operation has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. Exceeding 5 TPS results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.CreateChannel`
- CLI: `aws kinesis create-channel`
- boto3: `create_channel` (client `kinesis`)
- IAM actions: `kinesis:AssociateStreamsWithChannel`, `kinesis:CreateChannel`, `kinesis:TagResource`, `iam:PassRole`

Request (`CreateChannelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the channel. The name is unique within your Amazon Web Services account and Amazon Web Services Region. |
| `ServiceExecutionRoleARN` | string | yes | length 1..512; pattern `^arn:aws[-a-z0-9]*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that Amazon Kinesis Data Streams assumes to write records to the destination. |
| `StreamConfigurationList` | list<[ChannelStreamConfiguration](shapes-1.md#channelstreamconfiguration)> | yes | length 1..10000 | The source stream configuration for the channel. Currently, one stream is supported per channel. |
| `S3DestinationConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | no |  | The configuration for delivery to a general purpose Amazon S3 bucket. Specify this parameter when `S3TablesDestinationConfiguration` is not specified. |
| `S3TablesDestinationConfiguration` | [S3TablesDestinationConfiguration](shapes-1.md#s3tablesdestinationconfiguration) | no |  | The configuration for delivery to streaming tables on Apache Iceberg in Amazon S3 Tables. Specify this parameter when `S3DestinationConfiguration` is not specified. |
| `EncryptionConfiguration` | [ChannelEncryptionConfiguration](shapes-1.md#channelencryptionconfiguration) | no |  | The server-side encryption configuration that uses an Amazon Web Services KMS key to encrypt data delivered to the destination. |
| `Tags` | map<string, string> | no | length 1..200 | A set of key-value pairs to assign to the channel. A tag consists of a required key and an optional value. |
| `LoggingConfiguration` | [ChannelLoggingConfiguration](shapes-1.md#channelloggingconfiguration) | no |  | The Amazon CloudWatch Logs configuration for the channel. |

Response (`CreateChannelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelDescription` | [ChannelDescription](shapes-1.md#channeldescription) |  | The configuration and current status of the channel, including its ARN, destination configuration, and lifecycle state. Immediately after creation, the state is `CREATING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateQueue`

- Creates a queue on the specified data stream. A queue delivers records from the stream to a queue consumer, tracks the delivery state of each record, and redelivers any record that is not acknowledged before its visibility timeout expires.<br>A queue does not extend how long the stream keeps a record. When a record reaches the end of the data stream's retention period, the queue stops delivering it.<br>Your queue consumer calls ReceiveQueueRecords to receive up to 10 records at a time. After it processes records, it calls AcknowledgeQueueRecords so the queue does not deliver them again.<br>Queues are supported only on data streams in on-demand capacity mode.<br>Creating a queue does not change how producers write to the stream, and it does not change how existing stream consumers read from it. A queue counts as a registered consumer on the stream and shares the stream's registered consumer limit with enhanced fan-out consumers: 20 on On-demand Standard and 50 on On-demand Advantage.<br>Use `StartingPosition` to set the position in the stream where delivery begins. The default is `LATEST`.<br>`CreateQueue` is an asynchronous operation. Upon receiving a `CreateQueue` request, Amazon Kinesis Data Streams immediately returns a queue description with a `QueueStatus` of `CREATING`. After the queue is created, Kinesis Data Streams sets the `QueueStatus` to `ACTIVE`. You can begin receiving records after the queue is `ACTIVE`. Use DescribeQueue to check the status of the queue.<br>Each queue has built-in dead-letter handling. When a record has been received `MaxReceiveCount` times without being acknowledged, it becomes a dead-letter record, and ReceiveQueueRecords no longer returns it. You work with dead-letter records through a separate set of operations that use the same queue ARN: ReceiveDeadLetterQueueRecords, AcknowledgeDeadLetterQueueRecords, UpdateDeadLetterQueueRecordsVisibility, and RestoreDeadLetterQueueRecords.<br>Dead-letter handling is enabled by default, with a `MaxReceiveCount` of 6. To use a different value, or to turn dead-letter handling off, specify `DeadLetterConfiguration` in `QueueAttributes`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.CreateQueue`
- CLI: `aws kinesis create-queue`
- boto3: `create_queue` (client `kinesis`)
- IAM actions: `kinesis:AssociateStreamsWithQueue`, `kinesis:CreateQueue`, `kinesis:TagResource`

Request (`CreateQueueInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | A name for the queue. The name is scoped to the Amazon Web Services account and Region used by the request, so two queues in different accounts, or in the same account and different Regions, can have the same name. |
| `StreamConfigurationList` | list<[QueueStreamConfiguration](shapes-1.md#queuestreamconfiguration)> | yes | length 1..10000 | The data stream the queue delivers records from, and the position in that stream where delivery begins. The list must contain exactly one entry, because a queue delivers records from a single data stream. |
| `QueueAttributes` | [QueueAttributes](shapes-1.md#queueattributes) | no |  | The configuration attributes for the queue, including its visibility timeout and its dead-letter handling configuration. |
| `Tags` | map<string, string> | no | length 1..200 | A set of up to 50 key-value pairs to apply to the queue. You can also add, change, and remove tags after the queue is created with TagResource and UntagResource. |

Response (`CreateQueueOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueDescription` | [QueueDescription](shapes-1.md#queuedescription) |  | A description of the queue that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateStream`

- Creates a Kinesis data stream. A stream captures and transports data records that are continuously emitted from different data sources or producers. Scale-out within a stream is explicitly supported by means of shards, which are uniquely identified groups of data records in a stream.<br>You can create your data stream using either on-demand or provisioned capacity mode. Data streams with an on-demand mode require no capacity planning and automatically scale to handle gigabytes of write and read throughput per minute. With the on-demand mode, Kinesis Data Streams automatically manages the shards in order to provide the necessary throughput.<br>If you'd still like to proactively scale your on-demand data stream’s capacity, you can unlock the warm throughput feature for on-demand data streams by enabling `MinimumThroughputBillingCommitment` for your account. Once your account has `MinimumThroughputBillingCommitment` enabled, you can specify the warm throughput in MiB per second that your stream can support in writes.<br>For the data streams with a provisioned mode, you must specify the number of shards for the data stream. Each shard can support reads up to five transactions per second, up to a maximum data read total of 2 MiB per second. Each shard can support writes up to 1,000 records per second, up to a maximum data write total of 1 MiB per second. If the amount of data input increases or decreases, you can add or remove shards.<br>The stream name identifies the stream. The name is scoped to the Amazon Web Services account used by the application. It is also scoped by Amazon Web Services Region. That is, two streams in two different accounts can have the same name, and two streams in the same account, but in two different Regions, can have the same name.<br>`CreateStream` is an asynchronous operation. Upon receiving a `CreateStream` request, Kinesis Data Streams immediately returns and sets the stream status to `CREATING`. After the stream is created, Kinesis Data Streams sets the stream status to `ACTIVE`. You should perform read and write operations only on an `ACTIVE` stream.<br>You receive a `LimitExceededException` when making a `CreateStream` request when you try to do one of the following:<br>- Have more than five streams in the `CREATING` state at any point in time.<br>- Create more shards than are authorized for your account.<br>For the default shard or on-demand throughput limits for an Amazon Web Services account, see [Amazon Kinesis Data Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide. To increase this limit, [contact Amazon Web Services Support](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html).<br>You can use DescribeStreamSummary to check the stream status, which is returned in `StreamStatus`.<br>CreateStream has a limit of five transactions per second per account.<br>You can add tags to the stream when making a `CreateStream` request by setting the `Tags` parameter. If you pass the `Tags` parameter, in addition to having the `kinesis:CreateStream` permission, you must also have the `kinesis:AddTagsToStream` permission for the stream that will be created. The `kinesis:TagResource` permission won’t work to tag streams on creation. Tags will take effect from the `CREATING` status of the stream, but you can't make any updates to the tags until the stream is in `ACTIVE` state.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.CreateStream`
- CLI: `aws kinesis create-stream`
- boto3: `create_stream` (client `kinesis`)
- IAM actions: `kinesis:AddTagsToStream`, `kinesis:CreateStream`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kinesis:TagResource`

Request (`CreateStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | A name to identify the stream. The stream name is scoped to the Amazon Web Services account used by the application that creates the stream. It is also scoped by Amazon Web Services Region. That is, two streams in two different Amazon Web Services accounts can have the same name. Two streams in the same Amazon Web Services account but in two different Regions can also have the same name. |
| `ShardCount` | integer | no | range 1.. | The number of shards that the stream will use. The throughput of the stream is a function of the number of shards; more shards are required for greater provisioned throughput. |
| `StreamModeDetails` | [StreamModeDetails](shapes-1.md#streammodedetails) | no |  | Indicates the capacity mode of the data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. |
| `Tags` | map<string, string> | no | length 1..200 | A set of up to 50 key-value pairs to use to create the tags. A tag consists of a required key and an optional value. |
| `WarmThroughputMiBps` | integer | no | range 0.. | The target warm throughput in MB/s that the stream should be scaled to handle. This represents the throughput capacity that will be immediately available for write operations. |
| `MaxRecordSizeInKiB` | integer | no | range 1024..10240 | The maximum record size of a single record in kibibyte (KiB) that you can write to, and read from a stream. |
| `RecordDistributionStrategy` | [RecordDistributionStrategy](shapes-1.md#recorddistributionstrategy) | no |  | The record distribution strategy for the stream, which determines how Amazon Kinesis Data Streams distributes records across shards. Specify one of the following values:<br>- `AUTO` – Amazon Kinesis Data Streams distributes records evenly across shards and ignores any partition key and `ExplicitHashKey` that producers supply. Use this value for stateless workloads that do not require partition-key ordering.<br>- `USER_PARTITION_KEY` – Producers must supply a partition key, which Amazon Kinesis Data Streams uses to determine shard placement. This is the default.<br>The record distribution strategy is only supported for streams that use the on-demand capacity mode. If you do not specify this parameter, the stream uses `USER_PARTITION_KEY`. |

Response: none

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ValidationException`](shapes-1.md#validationexception)

### `DecreaseStreamRetentionPeriod`

- Decreases the Kinesis data stream's retention period, which is the length of time data records are accessible after they are added to the stream. The minimum value of a stream's retention period is 24 hours.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>This operation may result in lost data. For example, if the stream's retention period is 48 hours and is decreased to 24 hours, any data already in the stream that is older than 24 hours is inaccessible.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DecreaseStreamRetentionPeriod`
- CLI: `aws kinesis decrease-stream-retention-period`
- boto3: `decrease_stream_retention_period` (client `kinesis`)
- IAM actions: `kinesis:DecreaseStreamRetentionPeriod`

Request (`DecreaseStreamRetentionPeriodInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to modify. |
| `RetentionPeriodHours` | integer | yes |  | The new retention period of the stream, in hours. Must be less than the current retention period. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteChannel`

- Deletes the specified channel. Deleting a channel stops delivery from the source stream to the destination. Data already delivered to the destination is not deleted.<br>A stream cannot be deleted while it has active channels. Use ListChannels with a stream filter to find the channels attached to a stream before deleting it.<br>This operation has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. Exceeding 5 TPS results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DeleteChannel`
- CLI: `aws kinesis delete-channel`
- boto3: `delete_channel` (client `kinesis`)
- IAM actions: `kinesis:DeleteChannel`

Request (`DeleteChannelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:channel/\S+$` | The Amazon Resource Name (ARN) of the channel to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteQueue`

- Deletes the specified queue. Records that are in flight when you delete the queue are not delivered again, and receipt handles issued by the queue stop being valid.<br>Deleting a queue does not delete the data stream the queue was created on, and does not delete any records in that stream. Those records remain available to stream consumers and to other queues on the same stream for the rest of their retention period.<br>`DeleteQueue` is an asynchronous operation. Upon receiving a `DeleteQueue` request, Amazon Kinesis Data Streams sets the `QueueStatus` to `DELETING`. The queue is deleted when the operation completes. A queue in the `DELETING` state does not deliver records.<br>You must delete every queue on a data stream before you can delete the stream, or switch it from on-demand to provisioned capacity mode.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DeleteQueue`
- CLI: `aws kinesis delete-queue`
- boto3: `delete_queue` (client `kinesis`)
- IAM actions: `kinesis:DeleteQueue`

Request (`DeleteQueueInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Delete a policy for the specified data stream, consumer, or queue. Request patterns can be one of the following:<br>- Data stream pattern: `arn:aws.*:kinesis:.*:\d{12}:.*stream/\S+`<br>- Consumer pattern: `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+`<br>- Queue pattern: `arn:aws.*:kinesis:.*:\d{12}:queue/\S+`
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DeleteResourcePolicy`
- CLI: `aws kinesis delete-resource-policy`
- boto3: `delete_resource_policy` (client `kinesis`)
- IAM actions: `kinesis:DeleteResourcePolicy`

Request (`DeleteResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of a data stream, a queue, or an enhanced fan-out consumer. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteStream`

- Deletes a Kinesis data stream and all its shards and data. You must shut down any applications that are operating on the stream before you delete the stream. If an application attempts to operate on a deleted stream, it receives the exception `ResourceNotFoundException`.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>If the stream is in the `ACTIVE` state, you can delete it. After a `DeleteStream` request, the specified stream is in the `DELETING` state until Kinesis Data Streams completes the deletion.<br>Note: Kinesis Data Streams might continue to accept data read and write operations, such as PutRecord, PutRecords, and GetRecords, on a stream in the `DELETING` state until the stream deletion is complete.<br>When you delete a stream, any shards in that stream are also deleted, and any tags are dissociated from the stream.<br>Before you can delete a data stream that has queues, you must delete every queue on the stream with DeleteQueue.<br>You can use the DescribeStreamSummary operation to check the state of the stream, which is returned in `StreamStatus`.<br>DeleteStream has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DeleteStream`
- CLI: `aws kinesis delete-stream`
- boto3: `delete_stream` (client `kinesis`)
- IAM actions: `kinesis:DeleteStream`

Request (`DeleteStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to delete. |
| `EnforceConsumerDeletion` | boolean | no |  | If this parameter is unset (`null`) or if you set it to `false`, and the stream has registered enhanced fan-out consumers, the call to `DeleteStream` fails with a `ResourceInUseException`.<br>If you set it to `true`, `DeleteStream` deletes the stream and every consumer registered with it.<br>This parameter does not apply to queues. A stream that has queues cannot be deleted until every queue on it is deleted with DeleteQueue, whatever this parameter is set to. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeregisterStreamConsumer`

- To deregister a consumer, provide its ARN. Alternatively, you can provide the ARN of the data stream and the name you gave the consumer when you registered it. You may also provide all three parameters, as long as they don't conflict with each other. If you don't know the name or ARN of the consumer that you want to deregister, you can use the ListStreamConsumers operation to get a list of the descriptions of all the consumers that are currently registered with a given data stream. The description of a consumer contains its name and ARN.<br>This operation has a limit of five transactions per second per stream.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DeregisterStreamConsumer`
- CLI: `aws kinesis deregister-stream-consumer`
- boto3: `deregister_stream_consumer` (client `kinesis`)
- IAM actions: `kinesis:DeregisterStreamConsumer`

Request (`DeregisterStreamConsumerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the Kinesis data stream that the consumer is registered with. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `ConsumerName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name that you gave to the consumer. |
| `ConsumerARN` | string | no | length 1..2048; pattern `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+$` | The ARN returned by Kinesis Data Streams when you registered the consumer. If you don't know the ARN of the consumer that you want to deregister, you can use the ListStreamConsumers operation to get a list of the descriptions of all the consumers that are currently registered with a given data stream. The description of a consumer contains its ARN. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAccountSettings`

- Describes the account-level settings for Amazon Kinesis Data Streams. This operation returns information about the minimum throughput billing commitments and other account-level configurations.<br>This API has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. TPS over 5 will initiate the `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeAccountSettings`
- CLI: `aws kinesis describe-account-settings`
- boto3: `describe_account_settings` (client `kinesis`)
- IAM actions: `kinesis:DescribeAccountSettings`

Request (`DescribeAccountSettingsInput`):

(no members)

Response (`DescribeAccountSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MinimumThroughputBillingCommitment` | [MinimumThroughputBillingCommitmentOutput](shapes-1.md#minimumthroughputbillingcommitmentoutput) |  | The current configuration of the minimum throughput billing commitment for your Amazon Web Services account. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DescribeChannel`

- Describes the specified channel, including its configuration and current status.<br>Use this operation to verify that a channel reached the `ACTIVE` state after creation, or to diagnose a channel in the `FAILED` state by reading the `ChannelStatusReason`.<br>This operation has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. Exceeding 5 TPS results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeChannel`
- CLI: `aws kinesis describe-channel`
- boto3: `describe_channel` (client `kinesis`)
- IAM actions: `kinesis:DescribeChannel`
- Read-only

Request (`DescribeChannelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:channel/\S+$` | The Amazon Resource Name (ARN) of the channel to describe. |

Response (`DescribeChannelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelDescription` | [ChannelDescription](shapes-1.md#channeldescription) |  | The configuration and current status of the channel, including its ARN, source stream, destination configuration, and lifecycle state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLimits`

- Describes the shard limits and usage for the account.<br>If you update your account limits, the old limits might be returned for a few minutes.<br>This operation has a limit of one transaction per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeLimits`
- CLI: `aws kinesis describe-limits`
- boto3: `describe_limits` (client `kinesis`)
- IAM actions: `kinesis:DescribeLimits`

Request (`DescribeLimitsInput`):

(no members)

Response (`DescribeLimitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ShardLimit` | integer | range 0..1000000 | The maximum number of shards. |
| `OpenShardCount` | integer | range 0..1000000 | The number of open shards. |
| `OnDemandStreamCount` | integer | range 0..1000000 | Indicates the number of data streams with the on-demand capacity mode. |
| `OnDemandStreamCountLimit` | integer | range 0..1000000 | The maximum number of data streams with the on-demand capacity mode. |
| `ChannelCount` | integer | range 0..1000000 | The number of channels in the account. |
| `ChannelCountLimit` | integer | range 0..1000000 | The maximum number of channels allowed in the account. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DescribeQueue`

- Returns a description of the specified queue, including its status, the data stream it delivers records from, and its configuration attributes.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeQueue`
- CLI: `aws kinesis describe-queue`
- boto3: `describe_queue` (client `kinesis`)
- IAM actions: `kinesis:DescribeQueue`

Request (`DescribeQueueInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue to describe. |

Response (`DescribeQueueOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueDescription` | [QueueDescription](shapes-1.md#queuedescription) |  | A description of the queue. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeStream`

- Describes the specified Kinesis data stream.<br>Note:<br>This API has been revised. It's highly recommended that you use the DescribeStreamSummary API to get a summarized description of the specified Kinesis data stream and the ListShards API to list the shards in a specified data stream and obtain information about each shard.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>The information returned includes the stream name, Amazon Resource Name (ARN), creation time, enhanced metric configuration, and shard map. The shard map is an array of shard objects. For each shard object, there is the hash key and sequence number ranges that the shard spans, and the IDs of any earlier shards that played in a role in creating the shard. Every record ingested in the stream is identified by a sequence number, which is assigned when the record is put into the stream.<br>You can limit the number of shards returned by each call. For more information, see [Retrieving Shards from a Stream](https://docs.aws.amazon.com/kinesis/latest/dev/kinesis-using-sdk-java-retrieve-shards.html) in the Amazon Kinesis Data Streams Developer Guide.<br>There are no guarantees about the chronological order shards returned. To process shards in chronological order, use the ID of the parent shard to track the lineage to the oldest shard.<br>This operation has a limit of 10 transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeStream`
- CLI: `aws kinesis describe-stream`
- boto3: `describe_stream` (client `kinesis`)
- IAM actions: `kinesis:DescribeStream`

Request (`DescribeStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to describe. |
| `Limit` | integer | no | range 1..10000 | The maximum number of shards to return in a single call. The default value is 100. If you specify a value greater than 100, at most 100 results are returned. |
| `ExclusiveStartShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard to start with.<br>Specify this parameter to indicate that you want to describe the stream starting with the shard whose ID immediately follows `ExclusiveStartShardId`.<br>If you don't specify this parameter, the default behavior for `DescribeStream` is to describe the stream starting with the first shard in the stream. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`DescribeStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamDescription` | [StreamDescription](shapes-1.md#streamdescription) |  | The current status of the stream, the stream Amazon Resource Name (ARN), an array of shard objects that comprise the stream, and whether there are more shards available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeStreamConsumer`

- To get the description of a registered consumer, provide the ARN of the consumer. Alternatively, you can provide the ARN of the data stream and the name you gave the consumer when you registered it. You may also provide all three parameters, as long as they don't conflict with each other. If you don't know the name or ARN of the consumer that you want to describe, you can use the ListStreamConsumers operation to get a list of the descriptions of all the consumers that are currently registered with a given data stream.<br>This operation has a limit of 20 transactions per second per stream.<br>Note:<br>When making a cross-account call with `DescribeStreamConsumer`, make sure to provide the ARN of the consumer.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeStreamConsumer`
- CLI: `aws kinesis describe-stream-consumer`
- boto3: `describe_stream_consumer` (client `kinesis`)
- IAM actions: `kinesis:DescribeStreamConsumer`

Request (`DescribeStreamConsumerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the Kinesis data stream that the consumer is registered with. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `ConsumerName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name that you gave to the consumer. |
| `ConsumerARN` | string | no | length 1..2048; pattern `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+$` | The ARN returned by Kinesis Data Streams when you registered the consumer. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`DescribeStreamConsumerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConsumerDescription` | [ConsumerDescription](shapes-1.md#consumerdescription) |  | An object that represents the details of the consumer. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeStreamSummary`

- Provides a summarized description of the specified Kinesis data stream without the shard list.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>The information returned includes the stream name, Amazon Resource Name (ARN), status, record retention period, approximate creation time, monitoring, encryption details, and open shard count.<br>DescribeStreamSummary has a limit of 20 transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DescribeStreamSummary`
- CLI: `aws kinesis describe-stream-summary`
- boto3: `describe_stream_summary` (client `kinesis`)
- IAM actions: `kinesis:DescribeStreamSummary`

Request (`DescribeStreamSummaryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to describe. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`DescribeStreamSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamDescriptionSummary` | [StreamDescriptionSummary](shapes-1.md#streamdescriptionsummary) |  | A StreamDescriptionSummary containing information about the stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisableEnhancedMonitoring`

- Disables enhanced monitoring.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.DisableEnhancedMonitoring`
- CLI: `aws kinesis disable-enhanced-monitoring`
- boto3: `disable_enhanced_monitoring` (client `kinesis`)
- IAM actions: `kinesis:DisableEnhancedMonitoring`

Request (`DisableEnhancedMonitoringInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Kinesis data stream for which to disable enhanced monitoring. |
| `ShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | yes | length 1..7 | List of shard-level metrics to disable.<br>The following are the valid shard-level metrics. The value "`ALL`" disables every metric.<br>- `IncomingBytes`<br>- `IncomingRecords`<br>- `OutgoingBytes`<br>- `OutgoingRecords`<br>- `WriteProvisionedThroughputExceeded`<br>- `ReadProvisionedThroughputExceeded`<br>- `IteratorAgeMilliseconds`<br>- `ALL`<br>For more information, see [Monitoring the Amazon Kinesis Data Streams Service with Amazon CloudWatch](https://docs.aws.amazon.com/kinesis/latest/dev/monitoring-with-cloudwatch.html) in the Amazon Kinesis Data Streams Developer Guide. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`EnhancedMonitoringOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamName` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Kinesis data stream. |
| `CurrentShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | length 1..7 | Represents the current state of the metrics that are in the enhanced state before the operation. |
| `DesiredShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | length 1..7 | Represents the list of all the metrics that would be in the enhanced state after the operation. |
| `StreamARN` | string | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `EnableEnhancedMonitoring`

- Enables enhanced Kinesis data stream monitoring for shard-level metrics.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.EnableEnhancedMonitoring`
- CLI: `aws kinesis enable-enhanced-monitoring`
- boto3: `enable_enhanced_monitoring` (client `kinesis`)
- IAM actions: `kinesis:EnableEnhancedMonitoring`

Request (`EnableEnhancedMonitoringInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream for which to enable enhanced monitoring. |
| `ShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | yes | length 1..7 | List of shard-level metrics to enable.<br>The following are the valid shard-level metrics. The value "`ALL`" enables every metric.<br>- `IncomingBytes`<br>- `IncomingRecords`<br>- `OutgoingBytes`<br>- `OutgoingRecords`<br>- `WriteProvisionedThroughputExceeded`<br>- `ReadProvisionedThroughputExceeded`<br>- `IteratorAgeMilliseconds`<br>- `ALL`<br>For more information, see [Monitoring the Amazon Kinesis Data Streams Service with Amazon CloudWatch](https://docs.aws.amazon.com/kinesis/latest/dev/monitoring-with-cloudwatch.html) in the Amazon Kinesis Data Streams Developer Guide. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`EnhancedMonitoringOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamName` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Kinesis data stream. |
| `CurrentShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | length 1..7 | Represents the current state of the metrics that are in the enhanced state before the operation. |
| `DesiredShardLevelMetrics` | list<[MetricsName](shapes-1.md#metricsname)> | length 1..7 | Represents the list of all the metrics that would be in the enhanced state after the operation. |
| `StreamARN` | string | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetRecords`

- Gets data records from a Kinesis data stream's shard.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Specify a shard iterator using the `ShardIterator` parameter. The shard iterator specifies the position in the shard from which you want to start reading data records sequentially. If there are no records available in the portion of the shard that the iterator points to, GetRecords returns an empty list. It might take multiple calls to get to a portion of the shard that contains records.<br>You can scale by provisioning multiple shards per stream while considering service limits (for more information, see [Amazon Kinesis Data Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide). Your application should have one thread per shard, each reading continuously from its stream. To read from a stream continually, call GetRecords in a loop. Use GetShardIterator to get the shard iterator to specify in the first GetRecords call. GetRecords returns a new shard iterator in `NextShardIterator`. Specify the shard iterator returned in `NextShardIterator` in subsequent calls to GetRecords. If the shard has been closed, the shard iterator can't return more data and GetRecords returns `null` in `NextShardIterator`. You can terminate the loop when the shard is closed, or when the shard iterator reaches the record with the sequence number or other attribute that marks it as the last record to process.<br>Each data record can be up to 1 MiB in size by default. Amazon Kinesis Data Streams supports large records up to 10 MiB in size, but the average throughput for your stream cannot exceed 1 MiB per second. For more information about how large records are handled, see [Large records](https://docs.aws.amazon.com/streams/latest/dev/large-records.html). Each shard can read up to 2 MiB per second. You can ensure that your calls don't exceed the maximum supported size or throughput by using the `Limit` parameter to specify the maximum number of records that GetRecords can return. Consider your average record size when determining this limit. The maximum number of records that can be returned per call is 10,000.<br>The size of the data returned by GetRecords varies depending on the utilization of the shard. It is recommended that consumer applications retrieve records via the `GetRecords` command using the 5 TPS limit to remain caught up. Retrieving records less frequently can lead to consumer applications falling behind. The maximum size of data that GetRecords can return is 10 MiB. If a call returns this amount of data, subsequent calls made within the next 5 seconds throw `ProvisionedThroughputExceededException`. If there is insufficient provisioned throughput on the stream, subsequent calls made within the next 1 second throw `ProvisionedThroughputExceededException`. GetRecords doesn't return any data when it throws an exception. For this reason, we recommend that you wait 1 second between calls to GetRecords. However, it's possible that the application will get exceptions for longer than 1 second.<br>To detect whether the application is falling behind in processing, you can use the `MillisBehindLatest` response attribute. You can also monitor the stream using CloudWatch metrics and other mechanisms (see [Monitoring](https://docs.aws.amazon.com/kinesis/latest/dev/monitoring.html) in the Amazon Kinesis Data Streams Developer Guide).<br>Each Amazon Kinesis record includes a value, `ApproximateArrivalTimestamp`, that is set when a stream successfully receives and stores a record. This is commonly referred to as a server-side time stamp, whereas a client-side time stamp is set when a data producer creates or sends the record to a stream (a data producer is any data source putting data records into a stream, for example with PutRecords). The time stamp has millisecond precision. There are no guarantees about the time stamp accuracy, or that the time stamp is always increasing. For example, records in a shard or across a stream might have time stamps that are out of order.<br>This operation has a limit of five transactions per second per shard.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.GetRecords`
- CLI: `aws kinesis get-records`
- boto3: `get_records` (client `kinesis`)
- IAM actions: `kinesis:GetRecords`

Request (`GetRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardIterator` | string | yes | length 1..512 | The position in the shard from which you want to start sequentially reading data records. A shard iterator specifies this position using the sequence number of a data record in the shard. |
| `Limit` | integer | no | range 1..10000 | The maximum number of records to return. Specify a value of up to 10,000. If you specify a value that is greater than 10,000, GetRecords throws `InvalidArgumentException`. The default value is 10,000. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter. |

Response (`GetRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> |  | The data records retrieved from the shard. |
| `NextShardIterator` | string | length 1..512 | The next position in the shard from which to start sequentially reading data records. If set to `null`, the shard has been closed and the requested iterator does not return any more data. |
| `MillisBehindLatest` | long | range 0.. | The number of milliseconds the GetRecords response is from the tip of the stream, indicating how far behind current time the consumer is. A value of zero indicates that record processing is caught up, and there are no new records to process at this moment. |
| `ChildShards` | list<[ChildShard](shapes-1.md#childshard)> |  | The list of the current shard's child shards, returned in the `GetRecords` API's response only when the end of the current shard is reached. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ExpiredIteratorException`](shapes-1.md#expirediteratorexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetResourcePolicy`

- Returns a policy attached to the specified data stream, consumer, or queue. Request patterns can be one of the following:<br>- Data stream pattern: `arn:aws.*:kinesis:.*:\d{12}:.*stream/\S+`<br>- Consumer pattern: `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+`<br>- Queue pattern: `arn:aws.*:kinesis:.*:\d{12}:queue/\S+`
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.GetResourcePolicy`
- CLI: `aws kinesis get-resource-policy`
- boto3: `get_resource_policy` (client `kinesis`)
- IAM actions: `kinesis:GetResourcePolicy`

Request (`GetResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of a data stream, a queue, or an enhanced fan-out consumer. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`GetResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string |  | Details of the resource policy. This is formatted as a JSON string. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetShardIterator`

- Gets an Amazon Kinesis shard iterator. A shard iterator expires 5 minutes after it is returned to the requester.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>A shard iterator specifies the shard position from which to start reading data records sequentially. The position is specified using the sequence number of a data record in a shard. A sequence number is the identifier associated with every record ingested in the stream, and is assigned when a record is put into the stream. Each stream has one or more shards.<br>You must specify the shard iterator type. For example, you can set the `ShardIteratorType` parameter to read exactly from the position denoted by a specific sequence number by using the `AT_SEQUENCE_NUMBER` shard iterator type. Alternatively, the parameter can read right after the sequence number by using the `AFTER_SEQUENCE_NUMBER` shard iterator type, using sequence numbers returned by earlier calls to PutRecord, PutRecords, GetRecords, or DescribeStream. In the request, you can specify the shard iterator type `AT_TIMESTAMP` to read records from an arbitrary point in time, `TRIM_HORIZON` to cause `ShardIterator` to point to the last untrimmed record in the shard in the system (the oldest data record in the shard), or `LATEST` so that you always read the most recent data in the shard.<br>When you read repeatedly from a stream, use a GetShardIterator request to get the first shard iterator for use in your first GetRecords request and for subsequent reads use the shard iterator returned by the GetRecords request in `NextShardIterator`. A new shard iterator is returned by every GetRecords request in `NextShardIterator`, which you use in the `ShardIterator` parameter of the next GetRecords request.<br>If a GetShardIterator request is made too often, you receive a `ProvisionedThroughputExceededException`. For more information about throughput limits, see GetRecords, and [Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide.<br>If the shard is closed, GetShardIterator returns a valid iterator for the last sequence number of the shard. A shard can be closed as a result of using SplitShard or MergeShards.<br>GetShardIterator has a limit of five transactions per second per account per open shard.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.GetShardIterator`
- CLI: `aws kinesis get-shard-iterator`
- boto3: `get_shard_iterator` (client `kinesis`)
- IAM actions: `kinesis:GetShardIterator`

Request (`GetShardIteratorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Amazon Kinesis data stream. |
| `ShardId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the Kinesis Data Streams shard to get the iterator for. |
| `ShardIteratorType` | [ShardIteratorType](shapes-1.md#sharditeratortype) | yes |  | Determines how the shard iterator is used to start reading data records from the shard.<br>The following are the valid Amazon Kinesis shard iterator types:<br>- AT_SEQUENCE_NUMBER - Start reading from the position denoted by a specific sequence number, provided in the value `StartingSequenceNumber`.<br>- AFTER_SEQUENCE_NUMBER - Start reading right after the position denoted by a specific sequence number, provided in the value `StartingSequenceNumber`.<br>- AT_TIMESTAMP - Start reading from the position denoted by a specific time stamp, provided in the value `Timestamp`.<br>- TRIM_HORIZON - Start reading at the last untrimmed record in the shard in the system, which is the oldest data record in the shard.<br>- LATEST - Start reading just after the most recent record in the shard, so that you always read the most recent data in the shard. |
| `StartingSequenceNumber` | string | no | pattern `^(0\|([1-9]\d{0,128}))$` | The sequence number of the data record in the shard from which to start reading. Used with shard iterator type AT_SEQUENCE_NUMBER and AFTER_SEQUENCE_NUMBER. |
| `Timestamp` | timestamp | no |  | The time stamp of the data record from which to start reading. Used with shard iterator type AT_TIMESTAMP. A time stamp is the Unix epoch date with precision in milliseconds. For example, `2016-04-04T19:58:46.480-00:00` or `1459799926.480`. If a record with this exact time stamp does not exist, the iterator returned is for the next (later) record. If the time stamp is older than the current trim horizon, the iterator returned is for the oldest untrimmed data record (TRIM_HORIZON). |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter. |

Response (`GetShardIteratorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ShardIterator` | string | length 1..512 | The position in the shard from which to start reading data records sequentially. A shard iterator specifies this position using the sequence number of a data record in a shard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `IncreaseStreamRetentionPeriod`

- Increases the Kinesis data stream's retention period, which is the length of time data records are accessible after they are added to the stream. The maximum value of a stream's retention period is 8760 hours (365 days).<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>If you choose a longer stream retention period, this operation increases the time period during which records that have not yet expired are accessible. However, it does not make previous, expired data (older than the stream's previous retention period) accessible after the operation has been called. For example, if a stream's retention period is set to 24 hours and is increased to 168 hours, any data that is older than 24 hours remains inaccessible to consumer applications.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.IncreaseStreamRetentionPeriod`
- CLI: `aws kinesis increase-stream-retention-period`
- boto3: `increase_stream_retention_period` (client `kinesis`)
- IAM actions: `kinesis:IncreaseStreamRetentionPeriod`

Request (`IncreaseStreamRetentionPeriodInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to modify. |
| `RetentionPeriodHours` | integer | yes |  | The new retention period of the stream, in hours. Must be more than the current retention period. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListChannels`

- Lists the channels in your account. You can filter the results by source stream. The results are paginated. Use the `NextToken` value returned in the response to retrieve additional results.<br>Use this operation to find channels before deleting a stream, or to audit the channels configured in an Amazon Web Services Region.<br>This operation has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. Exceeding 5 TPS results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListChannels`
- CLI: `aws kinesis list-channels`
- boto3: `list_channels` (client `kinesis`)
- IAM actions: `kinesis:ListChannels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ChannelSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListChannelsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamFilter` | list<[StreamFilter](shapes-1.md#streamfilter)> | no | length 1..10000 | Filters the results to channels associated with the specified streams. |
| `MaxResults` | integer | no | range 1..10000 | The maximum number of channels to return in a single call. The default value is 100. If you specify a value greater than 100, at most 100 results are returned. |
| `NextToken` | string | no | length 1..1048576 | The pagination token returned by a previous call. Specify this token to retrieve the next page of results. |

Response (`ListChannelsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelSummaries` | list<[ChannelSummary](shapes-1.md#channelsummary)> |  | A list of channel summaries. |
| `NextToken` | string | length 1..1048576 | The pagination token to use in a subsequent call to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQueues`

- Returns a summary of each queue in the Amazon Web Services account and Region used by the request. Use `StreamFilter` to list only the queues on a particular data stream.<br>If the response contains a `NextToken`, more queues are available. Call `ListQueues` again with that value to retrieve the next page.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListQueues`
- CLI: `aws kinesis list-queues`
- boto3: `list_queues` (client `kinesis`)
- IAM actions: `kinesis:ListQueues`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `QueueSummaries`, pageSize `MaxResults`

Request (`ListQueuesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..10000 | The maximum number of queue summaries to return in one response. The response might contain fewer summaries than this value, and might contain a `NextToken` even when it contains fewer. |
| `NextToken` | string | no | length 1..1048576 | The `NextToken` returned by a previous `ListQueues` request. Use it to retrieve the next page of queue summaries. |
| `StreamFilter` | list<[QueueStreamFilter](shapes-1.md#queuestreamfilter)> | no | length 1..10000 | Lists only the queues created on the specified data stream. |

Response (`ListQueuesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueSummaries` | list<[QueueSummary](shapes-1.md#queuesummary)> |  | A summary of each queue that matched the request. |
| `NextToken` | string | length 1..1048576 | The token to pass to the next `ListQueues` request to retrieve the next page of queue summaries. This member is absent when no more queues are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListShards`

- Lists the shards in a stream and provides information about each shard. This operation has a limit of 1000 transactions per second per data stream.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>This action does not list expired shards. For information about expired shards, see [Data Routing, Data Persistence, and Shard State after a Reshard](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-after-resharding.html#kinesis-using-sdk-java-resharding-data-routing).<br>Important:<br>This API is a new operation that is used by the Amazon Kinesis Client Library (KCL). If you have a fine-grained IAM policy that only allows specific operations, you must update your policy to allow calls to this API. For more information, see [Controlling Access to Amazon Kinesis Data Streams Resources Using IAM](https://docs.aws.amazon.com/streams/latest/dev/controlling-access.html).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListShards`
- CLI: `aws kinesis list-shards`
- boto3: `list_shards` (client `kinesis`)
- IAM actions: `kinesis:ListShards`

Request (`ListShardsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the data stream whose shards you want to list.<br>You cannot specify this parameter if you specify the `NextToken` parameter. |
| `NextToken` | string | no | length 1..1048576 | When the number of shards in the data stream is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of shards in the data stream, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListShards` to list the next set of shards.<br>Don't specify `StreamName` or `StreamCreationTimestamp` if you specify `NextToken` because the latter unambiguously identifies the stream.<br>You can optionally specify a value for the `MaxResults` parameter when you specify `NextToken`. If you specify a `MaxResults` value that is less than the number of shards that the operation returns if you don't specify `MaxResults`, the response will contain a new `NextToken` value. You can use the new `NextToken` value in a subsequent call to the `ListShards` operation.<br>Important:<br>Tokens expire after 300 seconds. When you obtain a value for `NextToken` in the response to a call to `ListShards`, you have 300 seconds to use that value. If you specify an expired token in a call to `ListShards`, you get `ExpiredNextTokenException`. |
| `ExclusiveStartShardId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Specify this parameter to indicate that you want to list the shards starting with the shard whose ID immediately follows `ExclusiveStartShardId`.<br>If you don't specify this parameter, the default behavior is for `ListShards` to list the shards starting with the first one in the stream.<br>You cannot specify this parameter if you specify `NextToken`. |
| `MaxResults` | integer | no | range 1..10000 | The maximum number of shards to return in a single call to `ListShards`. The maximum number of shards to return in a single call. The default value is 1000. If you specify a value greater than 1000, at most 1000 results are returned.<br>When the number of shards to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListShards` to list the next set of shards. |
| `StreamCreationTimestamp` | timestamp | no |  | Specify this input parameter to distinguish data streams that have the same name. For example, if you create a data stream and then delete it, and you later create another data stream with the same name, you can use this input parameter to specify which of the two streams you want to list the shards for.<br>You cannot specify this parameter if you specify the `NextToken` parameter. |
| `ShardFilter` | [ShardFilter](shapes-1.md#shardfilter) | no |  | Enables you to filter out the response of the `ListShards` API. You can only specify one filter at a time.<br>If you use the `ShardFilter` parameter when invoking the ListShards API, the `Type` is the required property and must be specified. If you specify the `AT_TRIM_HORIZON`, `FROM_TRIM_HORIZON`, or `AT_LATEST` types, you do not need to specify either the `ShardId` or the `Timestamp` optional properties.<br>If you specify the `AFTER_SHARD_ID` type, you must also provide the value for the optional `ShardId` property. The `ShardId` property is identical in fuctionality to the `ExclusiveStartShardId` parameter of the `ListShards` API. When `ShardId` property is specified, the response includes the shards starting with the shard whose ID immediately follows the `ShardId` that you provided.<br>If you specify the `AT_TIMESTAMP` or `FROM_TIMESTAMP_ID` type, you must also provide the value for the optional `Timestamp` property. If you specify the AT_TIMESTAMP type, then all shards that were open at the provided timestamp are returned. If you specify the FROM_TIMESTAMP type, then all shards starting from the provided timestamp to TIP are returned. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`ListShardsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Shards` | list<[Shard](shapes-1.md#shard)> |  | An array of JSON objects. Each object represents one shard and specifies the IDs of the shard, the shard's parent, and the shard that's adjacent to the shard's parent. Each object also contains the starting and ending hash keys and the starting and ending sequence numbers for the shard. |
| `NextToken` | string | length 1..1048576 | When the number of shards in the data stream is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of shards in the data stream, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListShards` to list the next set of shards. For more information about the use of this pagination token when calling the `ListShards` operation, see ListShardsInput$NextToken.<br>Important:<br>Tokens expire after 300 seconds. When you obtain a value for `NextToken` in the response to a call to `ListShards`, you have 300 seconds to use that value. If you specify an expired token in a call to `ListShards`, you get `ExpiredNextTokenException`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListStreamConsumers`

- Lists the consumers registered to receive data from a stream using enhanced fan-out, and provides information about each consumer.<br>This operation has a limit of 5 transactions per second per stream.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListStreamConsumers`
- CLI: `aws kinesis list-stream-consumers`
- boto3: `list_stream_consumers` (client `kinesis`)
- IAM actions: `kinesis:ListStreamConsumers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListStreamConsumersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the Kinesis data stream for which you want to list the registered consumers. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `NextToken` | string | no | length 1..1048576 | When the number of consumers that are registered with the data stream is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of consumers that are registered with the data stream, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListStreamConsumers` to list the next set of registered consumers.<br>Don't specify `StreamName` or `StreamCreationTimestamp` if you specify `NextToken` because the latter unambiguously identifies the stream.<br>You can optionally specify a value for the `MaxResults` parameter when you specify `NextToken`. If you specify a `MaxResults` value that is less than the number of consumers that the operation returns if you don't specify `MaxResults`, the response will contain a new `NextToken` value. You can use the new `NextToken` value in a subsequent call to the `ListStreamConsumers` operation to list the next set of consumers.<br>Important:<br>Tokens expire after 300 seconds. When you obtain a value for `NextToken` in the response to a call to `ListStreamConsumers`, you have 300 seconds to use that value. If you specify an expired token in a call to `ListStreamConsumers`, you get `ExpiredNextTokenException`. |
| `MaxResults` | integer | no | range 1..10000 | The maximum number of consumers that you want a single call of `ListStreamConsumers` to return. The default value is 100. If you specify a value greater than 100, at most 100 results are returned. |
| `StreamCreationTimestamp` | timestamp | no |  | Specify this input parameter to distinguish data streams that have the same name. For example, if you create a data stream and then delete it, and you later create another data stream with the same name, you can use this input parameter to specify which of the two streams you want to list the consumers for.<br>You can't specify this parameter if you specify the NextToken parameter. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`ListStreamConsumersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Consumers` | list<[Consumer](shapes-1.md#consumer)> |  | An array of JSON objects. Each object represents one registered consumer. |
| `NextToken` | string | length 1..1048576 | When the number of consumers that are registered with the data stream is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of registered consumers, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListStreamConsumers` to list the next set of registered consumers. For more information about the use of this pagination token when calling the `ListStreamConsumers` operation, see ListStreamConsumersInput$NextToken.<br>Important:<br>Tokens expire after 300 seconds. When you obtain a value for `NextToken` in the response to a call to `ListStreamConsumers`, you have 300 seconds to use that value. If you specify an expired token in a call to `ListStreamConsumers`, you get `ExpiredNextTokenException`. |

Errors: [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListStreams`

- Lists your Kinesis data streams.<br>The number of streams may be too large to return from a single call to `ListStreams`. You can limit the number of returned streams using the `Limit` parameter. If you do not specify a value for the `Limit` parameter, Kinesis Data Streams uses the default limit, which is currently 100.<br>You can detect if there are more streams available to list by using the `HasMoreStreams` flag from the returned output. If there are more streams available, you can request more streams by using the name of the last stream returned by the `ListStreams` request in the `ExclusiveStartStreamName` parameter in a subsequent request to `ListStreams`. The group of stream names returned by the subsequent request is then added to the list. You can continue this process until all the stream names have been collected in the list.<br>ListStreams has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListStreams`
- CLI: `aws kinesis list-streams`
- boto3: `list_streams` (client `kinesis`)
- IAM actions: `kinesis:ListStreams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`ListStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..10000 | The maximum number of streams to list. The default value is 100. If you specify a value greater than 100, at most 100 results are returned. |
| `ExclusiveStartStreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to start the list with. |
| `NextToken` | string | no | length 1..1048576 |  |

Response (`ListStreamsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamNames` | list<string> |  | The names of the streams that are associated with the Amazon Web Services account making the `ListStreams` request. |
| `HasMoreStreams` | boolean |  | If set to `true`, there are more streams available to list. |
| `NextToken` | string | length 1..1048576 |  |
| `StreamSummaries` | list<[StreamSummary](shapes-1.md#streamsummary)> |  |  |

Errors: [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTagsForResource`

- List all tags added to the specified Kinesis resource. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources.<br>The Kinesis resource can be a data stream, a queue, or an enhanced fan-out consumer.<br>For more information about tagging Kinesis resources, see [Tag your Amazon Kinesis Data Streams resources](https://docs.aws.amazon.com/streams/latest/dev/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListTagsForResource`
- CLI: `aws kinesis list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kinesis`)
- IAM actions: `kinesis:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of the Kinesis resource for which to list tags. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | An array of tags associated with the specified Kinesis resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForStream`

- Lists the tags for the specified Kinesis data stream. This operation has a limit of five transactions per second per account.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ListTagsForStream`
- CLI: `aws kinesis list-tags-for-stream`
- boto3: `list_tags_for_stream` (client `kinesis`)
- IAM actions: `kinesis:ListTagsForStream`

Request (`ListTagsForStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream. |
| `ExclusiveStartTagKey` | string | no | length 1..128 | The key to use as the starting point for the list of tags. If this parameter is set, `ListTagsForStream` gets all tags that occur after `ExclusiveStartTagKey`. |
| `Limit` | integer | no | range 1..50 | The number of tags to return. If this number is less than the total number of tags associated with the stream, `HasMoreTags` is set to `true`. To list additional tags, set `ExclusiveStartTagKey` to the last key in the response. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`ListTagsForStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tags associated with `StreamName`, starting with the first tag after `ExclusiveStartTagKey` and up to the specified `Limit`. |
| `HasMoreTags` | boolean |  | If set to `true`, more tags are available. To request additional tags, set `ExclusiveStartTagKey` to the key of the last tag returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `MergeShards`

- Merges two adjacent shards in a Kinesis data stream and combines them into a single shard to reduce the stream's capacity to ingest and transport data. This API is only supported for the data streams with the provisioned capacity mode. Two shards are considered adjacent if the union of the hash key ranges for the two shards form a contiguous set with no gaps. For example, if you have two shards, one with a hash key range of 276...381 and the other with a hash key range of 382...454, then you could merge these two shards into a single shard that would have a hash key range of 276...454. After the merge, the single child shard receives data for all hash key values covered by the two parent shards.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>`MergeShards` is called when there is a need to reduce the overall capacity of a stream because of excess capacity that is not being used. You must specify the shard to be merged and the adjacent shard for a stream. For more information about merging shards, see [Merge Two Shards](https://docs.aws.amazon.com/kinesis/latest/dev/kinesis-using-sdk-java-resharding-merge.html) in the Amazon Kinesis Data Streams Developer Guide.<br>If the stream is in the `ACTIVE` state, you can call `MergeShards`. If a stream is in the `CREATING`, `UPDATING`, or `DELETING` state, `MergeShards` returns a `ResourceInUseException`. If the specified stream does not exist, `MergeShards` returns a `ResourceNotFoundException`.<br>You can use DescribeStreamSummary to check the state of the stream, which is returned in `StreamStatus`.<br>`MergeShards` is an asynchronous operation. Upon receiving a `MergeShards` request, Amazon Kinesis Data Streams immediately returns a response and sets the `StreamStatus` to `UPDATING`. After the operation is completed, Kinesis Data Streams sets the `StreamStatus` to `ACTIVE`. Read and write operations continue to work while the stream is in the `UPDATING` state.<br>You use DescribeStreamSummary and the ListShards APIs to determine the shard IDs that are specified in the `MergeShards` request.<br>If you try to operate on too many streams in parallel using CreateStream, DeleteStream, `MergeShards`, or SplitShard, you receive a `LimitExceededException`.<br>`MergeShards` has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.MergeShards`
- CLI: `aws kinesis merge-shards`
- boto3: `merge_shards` (client `kinesis`)
- IAM actions: `kinesis:MergeShards`

Request (`MergeShardsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream for the merge. |
| `ShardToMerge` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard to combine with the adjacent shard for the merge. |
| `AdjacentShardToMerge` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the adjacent shard for the merge. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRecord`

- Writes a single data record into an Amazon Kinesis data stream. Call `PutRecord` to send data into the stream for real-time ingestion and subsequent processing, one record at a time. Each shard can support writes up to 1,000 records per second, up to a maximum data write total of 10 MiB per second.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>You must specify the name of the stream that captures, stores, and transports the data; a partition key; and the data blob itself.<br>The data blob can be any type of data; for example, a segment from a log file, geographic/location data, website clickstream data, and so on.<br>The partition key is used by Kinesis Data Streams to distribute data across shards. Kinesis Data Streams segregates the data records that belong to a stream into multiple shards, using the partition key associated with each data record to determine the shard to which a given data record belongs.<br>Partition keys are Unicode strings, with a maximum length limit of 256 characters for each key. An MD5 hash function is used to map partition keys to 128-bit integer values and to map associated data records to shards using the hash key ranges of the shards. You can override hashing the partition key to determine the shard by explicitly specifying a hash value using the `ExplicitHashKey` parameter. For more information, see [Adding Data to a Stream](https://docs.aws.amazon.com/kinesis/latest/dev/developing-producers-with-sdk.html#kinesis-using-sdk-java-add-data-to-stream) in the Amazon Kinesis Data Streams Developer Guide.<br>`PutRecord` returns the shard ID of where the data record was placed and the sequence number that was assigned to the data record.<br>Sequence numbers increase over time and are specific to a shard within a stream, not across all shards within a stream. To guarantee strictly increasing ordering, write serially to a shard and use the `SequenceNumberForOrdering` parameter. For more information, see [Adding Data to a Stream](https://docs.aws.amazon.com/kinesis/latest/dev/developing-producers-with-sdk.html#kinesis-using-sdk-java-add-data-to-stream) in the Amazon Kinesis Data Streams Developer Guide.<br>Important:<br>After you write a record to a stream, you cannot modify that record or its order within the stream.<br>If a `PutRecord` request cannot be processed because of insufficient provisioned throughput on the shard involved in the request, `PutRecord` throws `ProvisionedThroughputExceededException`.<br>By default, data records are accessible for 24 hours from the time that they are added to a stream. You can use IncreaseStreamRetentionPeriod or DecreaseStreamRetentionPeriod to modify this retention period.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.PutRecord`
- CLI: `aws kinesis put-record`
- boto3: `put_record` (client `kinesis`)
- IAM actions: `kinesis:PutRecord`

Request (`PutRecordInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to put the data record into. |
| `Data` | blob | yes | length 0..10485760 | The data blob to put into the record, which is base64-encoded when the blob is serialized. When the data blob (the payload before base64-encoding) is added to the partition key size, the total size must not exceed the maximum record size (10 MiB). |
| `PartitionKey` | string | no | length 1..256 | Determines which shard in the stream the data record is assigned to. Partition keys are Unicode strings with a maximum length limit of 256 characters for each key. Amazon Kinesis Data Streams uses the partition key as input to a hash function that maps the partition key and associated data to a specific shard. Specifically, an MD5 hash function is used to map partition keys to 128-bit integer values and to map associated data records to shards. As a result of this hashing mechanism, all data records with the same partition key map to the same shard within the stream.<br>If the stream uses the `USER_PARTITION_KEY` record distribution strategy (the default), a partition key is required. If the stream uses the `AUTO` record distribution strategy, the partition key is optional and any value you provide is ignored, along with any `ExplicitHashKey` you provide. In that case, Amazon Kinesis Data Streams distributes the record across shards using service-managed algorithms. For more information, see `UpdateStreamRecordDistributionStrategy`. |
| `ExplicitHashKey` | string | no | pattern `^(0\|([1-9]\d{0,38}))$` | The hash value used to explicitly determine the shard the data record is assigned to by overriding the partition key hash. |
| `SequenceNumberForOrdering` | string | no | pattern `^(0\|([1-9]\d{0,128}))$` | Guarantees strictly increasing sequence numbers, for puts from the same client and to the same partition key. Usage: set the `SequenceNumberForOrdering` of record n to the sequence number of record n-1 (as returned in the result when putting record n-1). If this parameter is not set, records are coarsely ordered based on arrival time. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter. |

Response (`PutRecordOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ShardId` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard where the data record was placed. |
| `SequenceNumber` | string | pattern `^(0\|([1-9]\d{0,128}))$` | The sequence number identifier that was assigned to the put data record. The sequence number for the record is unique across all records in the stream. A sequence number is the identifier associated with every record put into the stream. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) |  | The encryption type to use on the record. This parameter can be one of the following values:<br>- `NONE`: Do not encrypt the records in the stream.<br>- `KMS`: Use server-side encryption on the records in the stream using a customer-managed Amazon Web Services KMS key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutRecords`

- Writes multiple data records into a Kinesis data stream in a single call (also referred to as a `PutRecords` request). Use this operation to send data into the stream for data ingestion and processing.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Each `PutRecords` request can support up to 500 records. Each record in the request can be as large as 10 MiB, up to a limit of 10 MiB for the entire request, including partition keys. Each shard can support writes up to 1,000 records per second, up to a maximum data write total of 1 MB per second.<br>You must specify the name of the stream that captures, stores, and transports the data; and an array of request `Records`, with each record in the array requiring a partition key and data blob. The record size limit applies to the total size of the partition key and data blob.<br>The data blob can be any type of data; for example, a segment from a log file, geographic/location data, website clickstream data, and so on.<br>The partition key is used by Kinesis Data Streams as input to a hash function that maps the partition key and associated data to a specific shard. An MD5 hash function is used to map partition keys to 128-bit integer values and to map associated data records to shards. As a result of this hashing mechanism, all data records with the same partition key map to the same shard within the stream. For more information, see [Adding Data to a Stream](https://docs.aws.amazon.com/kinesis/latest/dev/developing-producers-with-sdk.html#kinesis-using-sdk-java-add-data-to-stream) in the Amazon Kinesis Data Streams Developer Guide.<br>Each record in the `Records` array may include an optional parameter, `ExplicitHashKey`, which overrides the partition key to shard mapping. This parameter allows a data producer to determine explicitly the shard where the record is stored. For more information, see [Adding Multiple Records with PutRecords](https://docs.aws.amazon.com/kinesis/latest/dev/developing-producers-with-sdk.html#kinesis-using-sdk-java-putrecords) in the Amazon Kinesis Data Streams Developer Guide.<br>The `PutRecords` response includes an array of response `Records`. Each record in the response array directly correlates with a record in the request array using natural ordering, from the top to the bottom of the request and response. The response `Records` array always includes the same number of records as the request array.<br>The response `Records` array includes both successfully and unsuccessfully processed records. Kinesis Data Streams attempts to process all records in each `PutRecords` request. A single record failure does not stop the processing of subsequent records. As a result, PutRecords doesn't guarantee the ordering of records. If you need to read records in the same order they are written to the stream, use PutRecord instead of `PutRecords`, and write to the same shard.<br>A successfully processed record includes `ShardId` and `SequenceNumber` values. The `ShardId` parameter identifies the shard in the stream where the record is stored. The `SequenceNumber` parameter is an identifier assigned to the put record, unique to all records in the stream.<br>An unsuccessfully processed record includes `ErrorCode` and `ErrorMessage` values. `ErrorCode` reflects the type of error and can be one of the following values: `ProvisionedThroughputExceededException` or `InternalFailure`. `ErrorMessage` provides more detailed information about the `ProvisionedThroughputExceededException` exception including the account ID, stream name, and shard ID of the record that was throttled. For more information about partially successful responses, see [Adding Multiple Records with PutRecords](https://docs.aws.amazon.com/kinesis/latest/dev/kinesis-using-sdk-java-add-data-to-stream.html#kinesis-using-sdk-java-putrecords) in the Amazon Kinesis Data Streams Developer Guide.<br>Important:<br>After you write a record to a stream, you cannot modify that record or its order within the stream.<br>By default, data records are accessible for 24 hours from the time that they are added to a stream. You can use IncreaseStreamRetentionPeriod or DecreaseStreamRetentionPeriod to modify this retention period.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.PutRecords`
- CLI: `aws kinesis put-records`
- boto3: `put_records` (client `kinesis`)
- IAM actions: `kinesis:PutRecords`

Request (`PutRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[PutRecordsRequestEntry](shapes-1.md#putrecordsrequestentry)> | yes | length 1..500 | The records associated with the request. |
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The stream name associated with the request. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter. |

Response (`PutRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedRecordCount` | integer | range 1.. | The number of unsuccessfully processed records in a `PutRecords` request. |
| `Records` | list<[PutRecordsResultEntry](shapes-1.md#putrecordsresultentry)> | length 1..500 | An array of successfully and unsuccessfully processed record results. A record that is successfully added to a stream includes `SequenceNumber` and `ShardId` in the result. A record that fails to be added to a stream includes `ErrorCode` and `ErrorMessage` in the result. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) |  | The encryption type used on the records. This parameter can be one of the following values:<br>- `NONE`: Do not encrypt the records.<br>- `KMS`: Use server-side encryption on the records using a customer-managed Amazon Web Services KMS key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutResourcePolicy`

- Attaches a resource-based policy to a data stream, a queue, or an enhanced fan-out consumer. If you are using an identity other than the root user of the Amazon Web Services account that owns the resource, the calling identity must have the `PutResourcePolicy` permissions on the specified Kinesis Data Streams resource and belong to the owner's account in order to use this operation. If you don't have `PutResourcePolicy` permissions, Amazon Kinesis Data Streams returns a `403 Access Denied error`. If you receive a `ResourceNotFoundException`, check to see if you passed a valid stream or consumer resource.<br>Request patterns can be one of the following:<br>- Data stream pattern: `arn:aws.*:kinesis:.*:\d{12}:.*stream/\S+`<br>- Consumer pattern: `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+`<br>- Queue pattern: `arn:aws.*:kinesis:.*:\d{12}:queue/\S+`<br>For more information, see [Controlling Access to Amazon Kinesis Data Streams Resources Using IAM](https://docs.aws.amazon.com/streams/latest/dev/controlling-access.html).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.PutResourcePolicy`
- CLI: `aws kinesis put-resource-policy`
- boto3: `put_resource_policy` (client `kinesis`)
- IAM actions: `kinesis:PutResourcePolicy`

Request (`PutResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of a data stream, a queue, or an enhanced fan-out consumer. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `Policy` | string | yes |  | Details of the resource policy. It must include the identity of the principal and the actions allowed on this resource. This is formatted as a JSON string. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReceiveDeadLetterQueueRecords`

- Receives up to 10 dead-letter records from the specified queue. Each queue has built-in dead-letter handling: when a record has been received `MaxReceiveCount` times without being acknowledged, it becomes a dead-letter record, which usually means your queue consumer could not process it. The dead-letter record stays in the same queue, and ReceiveQueueRecords no longer returns it.<br>Dead-letter records carry the same data and partition key as when they were first delivered, and are returned with a receipt handle. Use the receipt handle to acknowledge the record with AcknowledgeDeadLetterQueueRecords, which discards it, to change its visibility with UpdateDeadLetterQueueRecordsVisibility, or to restore it with RestoreDeadLetterQueueRecords, which returns it to the normal receive path so that ReceiveQueueRecords can return it again.<br>Use this operation to inspect the records your queue consumer could not process, so you can correct the cause and then either acknowledge or restore them.<br>A queue delivers dead-letter records while it is in the `ACTIVE` state.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ReceiveDeadLetterQueueRecords`
- CLI: `aws kinesis receive-dead-letter-queue-records`
- boto3: `receive_dead_letter_queue_records` (client `kinesis`)
- IAM actions: `kinesis:ReceiveDeadLetterQueueRecords`

Request (`ReceiveDeadLetterQueueRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue whose dead-letter records are received. |
| `Limit` | integer | no | range 1..10 | The maximum number of records to return. The queue never returns more dead-letter records than this value, and might return fewer. The default is 10. |
| `WaitTimeSeconds` | integer | no | range 1..20 | The duration, in seconds, that the call waits for a record to become visible before returning. The default is 9. |
| `VisibilityTimeoutSeconds` | integer | no | range 0..43200 | The duration, in seconds, that the records returned by this request are in flight and not visible to any consumer instance. If you do not specify this value, the queue's visibility timeout is used. |

Response (`ReceiveDeadLetterQueueRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueRecords` | list<[QueueRecord](shapes-1.md#queuerecord)> |  | The dead-letter records received from the queue. This list is empty when no dead-letter records are visible. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ReceiveQueueRecords`

- Receives up to 10 records from the specified queue. Each record is returned with a receipt handle, which is the identifier you use to acknowledge the record or change its visibility.<br>A record returned by `ReceiveQueueRecords` becomes in flight: it is not visible to any consumer instance for the duration of its visibility timeout, so subsequent receive requests do not return it while your queue consumer processes it. Acknowledge the record with AcknowledgeQueueRecords when you finish processing it. A record that is not acknowledged before its visibility timeout expires becomes visible in the queue again and can be received by any consumer instance.<br>Use `WaitTimeSeconds` to control how long the call waits for a record to become visible before returning. If a record becomes visible sooner, the call returns sooner. If the wait time expires and no records are visible, the call returns an empty list of records.<br>Records are not necessarily received in the order they were written to the data stream.<br>A queue delivers records while it is in the `ACTIVE` state.<br>On rare occasions, a queue can deliver a record more than once. Design your queue consumer to be idempotent, so that processing the same record more than once is safe.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.ReceiveQueueRecords`
- CLI: `aws kinesis receive-queue-records`
- boto3: `receive_queue_records` (client `kinesis`)
- IAM actions: `kinesis:ReceiveQueueRecords`

Request (`ReceiveQueueRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue to receive records from. |
| `Limit` | integer | no | range 1..10 | The maximum number of records to return. The queue never returns more records than this value, and might return fewer. The default is 10. |
| `WaitTimeSeconds` | integer | no | range 1..20 | The duration, in seconds, that the call waits for a record to become visible before returning. The default is 9. |
| `VisibilityTimeoutSeconds` | integer | no | range 0..43200 | The duration, in seconds, that the records returned by this request are in flight and not visible to any consumer instance. If you do not specify this value, the queue's visibility timeout is used. |

Response (`ReceiveQueueRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueRecords` | list<[QueueRecord](shapes-1.md#queuerecord)> |  | The records received from the queue. This list is empty when no records are visible. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `RegisterStreamConsumer`

- Registers a consumer with a Kinesis data stream. When you use this operation, the consumer you register can then call SubscribeToShard to receive data from the stream using enhanced fan-out, at a rate of up to 2 MiB per second for every shard you subscribe to. This rate is unaffected by the total number of consumers that read from the same stream.<br>You can add tags to the registered consumer when making a `RegisterStreamConsumer` request by setting the `Tags` parameter. If you pass the `Tags` parameter, in addition to having the `kinesis:RegisterStreamConsumer` permission, you must also have the `kinesis:TagResource` permission for the consumer that will be registered. Tags will take effect from the `CREATING` status of the consumer.<br>With On-demand Advantage streams, you can register up to 50 consumers per stream to use enhanced fan-out. With On-demand Standard and Provisioned streams, you can register up to 20 consumers per stream to use enhanced fan-out. Queues share this limit with enhanced fan-out consumers: both count as registered consumers on the stream. A given consumer can only be registered with one stream at a time.<br>For an example of how to use this operation, see [Develop enhanced fan-out consumers with the Amazon Web Services SDK for Java](https://docs.aws.amazon.com/streams/latest/dev/building-enhanced-consumers-api.html).<br>The use of this operation has a limit of five transactions per second per account. Also, only 5 consumers can be created simultaneously. In other words, you cannot have more than 5 consumers in a `CREATING` status at the same time. Registering a 6th consumer while there are 5 in a `CREATING` status results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.RegisterStreamConsumer`
- CLI: `aws kinesis register-stream-consumer`
- boto3: `register_stream_consumer` (client `kinesis`)
- IAM actions: `kinesis:RegisterStreamConsumer`, `kinesis:TagResource`

Request (`RegisterStreamConsumerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the Kinesis data stream that you want to register the consumer with. For more info, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `ConsumerName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | For a given Kinesis data stream, each consumer must have a unique name. However, consumer names don't have to be unique across data streams. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `Tags` | map<string, string> | no | length 1..200 | A set of up to 50 key-value pairs. A tag consists of a required key and an optional value. |

Response (`RegisterStreamConsumerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Consumer` | [Consumer](shapes-1.md#consumer) |  | An object that represents the details of the consumer you registered. When you register a consumer, it gets an ARN that is generated by Kinesis Data Streams. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RemoveTagsFromStream`

- Removes tags from the specified Kinesis data stream. Removed tags are deleted and cannot be recovered after this operation successfully completes.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>If you specify a tag that does not exist, it is ignored.<br>RemoveTagsFromStream has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.RemoveTagsFromStream`
- CLI: `aws kinesis remove-tags-from-stream`
- boto3: `remove_tags_from_stream` (client `kinesis`)
- IAM actions: `kinesis:RemoveTagsFromStream`

Request (`RemoveTagsFromStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream. |
| `TagKeys` | list<string> | yes | length 1..50 | A list of tag keys. Each corresponding tag is removed from the stream. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RestoreDeadLetterQueueRecords`

- Restores up to 10 dead-letter records in the specified queue. Restoring a record clears its dead-letter state and resets its receive count, so ReceiveQueueRecords can return it again, up to `MaxReceiveCount` times before it becomes a dead-letter record again. The result for each entry is reported individually in the response.<br>Restore records after you have corrected the condition that prevented your queue consumer from processing them.<br>Because the request can result in a combination of successful and unsuccessful entries, check the `Failed` list even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.RestoreDeadLetterQueueRecords`
- CLI: `aws kinesis restore-dead-letter-queue-records`
- boto3: `restore_dead_letter_queue_records` (client `kinesis`)
- IAM actions: `kinesis:RestoreDeadLetterQueueRecords`

Request (`RestoreDeadLetterQueueRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue whose dead-letter records are restored. |
| `Entries` | list<[RestoreDeadLetterQueueRecordsRequestEntry](shapes-1.md#restoredeadletterqueuerecordsrequestentry)> | yes | length 1..10 | The dead-letter records to restore, identified by their receipt handles. |

Response (`RestoreDeadLetterQueueRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[RestoreDeadLetterQueueRecordsResultEntry](shapes-1.md#restoredeadletterqueuerecordsresultentry)> |  | The records that were restored. |
| `Failed` | list<[RestoreDeadLetterQueueRecordsErrorEntry](shapes-1.md#restoredeadletterqueuerecordserrorentry)> |  | The records that were not restored, each with the reason the entry failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `SplitShard`

- Splits a shard into two new shards in the Kinesis data stream, to increase the stream's capacity to ingest and transport data. `SplitShard` is called when there is a need to increase the overall capacity of a stream because of an expected increase in the volume of data records being ingested. This API is only supported for the data streams with the provisioned capacity mode.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>You can also use `SplitShard` when a shard appears to be approaching its maximum utilization; for example, the producers sending data into the specific shard are suddenly sending more than previously anticipated. You can also call `SplitShard` to increase stream capacity, so that more Kinesis Data Streams applications can simultaneously read data from the stream for real-time processing.<br>You must specify the shard to be split and the new hash key, which is the position in the shard where the shard gets split in two. In many cases, the new hash key might be the average of the beginning and ending hash key, but it can be any hash key value in the range being mapped into the shard. For more information, see [Split a Shard](https://docs.aws.amazon.com/kinesis/latest/dev/kinesis-using-sdk-java-resharding-split.html) in the Amazon Kinesis Data Streams Developer Guide.<br>You can use DescribeStreamSummary and the ListShards APIs to determine the shard ID and hash key values for the `ShardToSplit` and `NewStartingHashKey` parameters that are specified in the `SplitShard` request.<br>`SplitShard` is an asynchronous operation. Upon receiving a `SplitShard` request, Kinesis Data Streams immediately returns a response and sets the stream status to `UPDATING`. After the operation is completed, Kinesis Data Streams sets the stream status to `ACTIVE`. Read and write operations continue to work while the stream is in the `UPDATING` state.<br>You can use DescribeStreamSummary to check the status of the stream, which is returned in `StreamStatus`. If the stream is in the `ACTIVE` state, you can call `SplitShard`.<br>If the specified stream does not exist, DescribeStreamSummary returns a `ResourceNotFoundException`. If you try to create more shards than are authorized for your account, you receive a `LimitExceededException`.<br>For the default shard limit for an Amazon Web Services account, see [Kinesis Data Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide. To increase this limit, [contact Amazon Web Services Support](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html).<br>If you try to operate on too many streams simultaneously using CreateStream, DeleteStream, MergeShards, and/or SplitShard, you receive a `LimitExceededException`.<br>`SplitShard` has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.SplitShard`
- CLI: `aws kinesis split-shard`
- boto3: `split_shard` (client `kinesis`)
- IAM actions: `kinesis:SplitShard`

Request (`SplitShardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream for the shard split. |
| `ShardToSplit` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The shard ID of the shard to split. |
| `NewStartingHashKey` | string | yes | pattern `^(0\|([1-9]\d{0,38}))$` | A hash key value for the starting hash key of one of the child shards created by the split. The hash key range for a given shard constitutes a set of ordered contiguous positive integers. The value for `NewStartingHashKey` must be in the range of hash keys being mapped into the shard. The `NewStartingHashKey` hash key value and all higher hash key values in hash key range are distributed to one of the child shards. All the lower hash key values in the range are distributed to the other child shard. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartStreamEncryption`

- Enables or updates server-side encryption using an Amazon Web Services KMS key for a specified stream.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Starting encryption is an asynchronous operation. Upon receiving the request, Kinesis Data Streams returns immediately and sets the status of the stream to `UPDATING`. After the update is complete, Kinesis Data Streams sets the status of the stream back to `ACTIVE`. Updating or applying encryption normally takes a few seconds to complete, but it can take minutes. You can continue to read and write data to your stream while its status is `UPDATING`. Once the status of the stream is `ACTIVE`, encryption begins for records written to the stream.<br>API Limits: You can successfully apply a new Amazon Web Services KMS key for server-side encryption 25 times in a rolling 24-hour period.<br>Note: It can take up to 5 seconds after the stream is in an `ACTIVE` status before all records written to the stream are encrypted. After you enable encryption, you can verify that encryption is applied by inspecting the API response from `PutRecord` or `PutRecords`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.StartStreamEncryption`
- CLI: `aws kinesis start-stream-encryption`
- boto3: `start_stream_encryption` (client `kinesis`)
- IAM actions: `kinesis:StartStreamEncryption`

Request (`StartStreamEncryptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream for which to start encrypting records. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The encryption type to use. The only valid value is `KMS`. |
| `KeyId` | string | yes | length 1..2048 | The GUID for the customer-managed Amazon Web Services KMS key to use for encryption. This value can be a globally unique identifier, a fully specified Amazon Resource Name (ARN) to either an alias or a key, or an alias name prefixed by "alias/".You can also use a master key owned by Kinesis Data Streams by specifying the alias `aws/kinesis`.<br>- Key ARN example: `arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- Alias ARN example: `arn:aws:kms:us-east-1:123456789012:alias/MyAliasName`<br>- Globally unique key ID example: `12345678-1234-1234-1234-123456789012`<br>- Alias name example: `alias/MyAliasName`<br>- Master key owned by Kinesis Data Streams: `alias/aws/kinesis` |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopStreamEncryption`

- Disables server-side encryption for a specified stream.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Stopping encryption is an asynchronous operation. Upon receiving the request, Kinesis Data Streams returns immediately and sets the status of the stream to `UPDATING`. After the update is complete, Kinesis Data Streams sets the status of the stream back to `ACTIVE`. Stopping encryption normally takes a few seconds to complete, but it can take minutes. You can continue to read and write data to your stream while its status is `UPDATING`. Once the status of the stream is `ACTIVE`, records written to the stream are no longer encrypted by Kinesis Data Streams.<br>API Limits: You can successfully disable server-side encryption 25 times in a rolling 24-hour period.<br>Note: It can take up to 5 seconds after the stream is in an `ACTIVE` status before all records written to the stream are no longer subject to encryption. After you disabled encryption, you can verify that encryption is not applied by inspecting the API response from `PutRecord` or `PutRecords`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.StopStreamEncryption`
- CLI: `aws kinesis stop-stream-encryption`
- boto3: `stop_stream_encryption` (client `kinesis`)
- IAM actions: `kinesis:StopStreamEncryption`

Request (`StopStreamEncryptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream on which to stop encrypting records. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The encryption type. The only valid value is `KMS`. |
| `KeyId` | string | yes | length 1..2048 | The GUID for the customer-managed Amazon Web Services KMS key to use for encryption. This value can be a globally unique identifier, a fully specified Amazon Resource Name (ARN) to either an alias or a key, or an alias name prefixed by "alias/".You can also use a master key owned by Kinesis Data Streams by specifying the alias `aws/kinesis`.<br>- Key ARN example: `arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- Alias ARN example: `arn:aws:kms:us-east-1:123456789012:alias/MyAliasName`<br>- Globally unique key ID example: `12345678-1234-1234-1234-123456789012`<br>- Alias name example: `alias/MyAliasName`<br>- Master key owned by Kinesis Data Streams: `alias/aws/kinesis` |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `SubscribeToShard`

- This operation establishes an HTTP/2 connection between the consumer you specify in the `ConsumerARN` parameter and the shard you specify in the `ShardId` parameter. After the connection is successfully established, Kinesis Data Streams pushes records from the shard to the consumer over this connection. Before you call this operation, call RegisterStreamConsumer to register the consumer with Kinesis Data Streams.<br>When the `SubscribeToShard` call succeeds, your consumer starts receiving events of type SubscribeToShardEvent over the HTTP/2 connection for up to 5 minutes, after which time you need to call `SubscribeToShard` again to renew the subscription if you want to continue to receive records.<br>You can make one call to `SubscribeToShard` per second per registered consumer per shard. For example, if you have a 4000 shard stream and two registered stream consumers, you can make one `SubscribeToShard` request per second for each combination of shard and registered consumer, allowing you to subscribe both consumers to all 4000 shards in one second.<br>If you call `SubscribeToShard` again with the same `ConsumerARN` and `ShardId` within 5 seconds of a successful call, you'll get a `ResourceInUseException`. If you call `SubscribeToShard` 5 seconds or more after a successful call, the second call takes over the subscription and the previous connection expires or fails with a `ResourceInUseException`.<br>For an example of how to use this operation, see [Develop enhanced fan-out consumers with the Amazon Web Services SDK for Java](https://docs.aws.amazon.com/streams/latest/dev/building-enhanced-consumers-api.html).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.SubscribeToShard`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `subscribe_to_shard` (client `kinesis`)
- IAM actions: `kinesis:SubscribeToShard`

Request (`SubscribeToShardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerARN` | string | yes | length 1..2048; pattern `^(arn):aws.*:kinesis:.*:\d{12}:.*stream\/[a-zA-Z0-9_.-]+\/consumer\/[a-zA-Z0-9_.-]+:[0-9]+$` | For this parameter, use the value you obtained when you called RegisterStreamConsumer. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `ShardId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the shard you want to subscribe to. To see a list of all the shards for a given stream, use ListShards. |
| `StartingPosition` | [StartingPosition](shapes-1.md#startingposition) | yes |  | The starting position in the data stream from which to start streaming. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter. |

Response (`SubscribeToShardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventStream` | [SubscribeToShardEventStream](shapes-1.md#subscribetoshardeventstream) |  | The event stream that your consumer can use to read records from the shard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds or updates tags for the specified Kinesis resource. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources. You can assign up to 50 tags to a Kinesis resource.<br>The Kinesis resource can be a data stream, a queue, or an enhanced fan-out consumer.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.TagResource`
- CLI: `aws kinesis tag-resource`
- boto3: `tag_resource` (client `kinesis`)
- IAM actions: `kinesis:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | yes | length 1..200 | An array of tags to be added to the Kinesis resource. A tag consists of a required key and an optional value. You can add up to 50 tags per resource.<br>Tags may only contain Unicode letters, digits, white space, or these symbols: \_ . : / = + - @. |
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of the Kinesis resource to which to add tags. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from the specified Kinesis resource. Removed tags are deleted and can't be recovered after this operation completes successfully.<br>The Kinesis resource can be a data stream, a queue, or an enhanced fan-out consumer.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UntagResource`
- CLI: `aws kinesis untag-resource`
- boto3: `untag_resource` (client `kinesis`)
- IAM actions: `kinesis:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKeys` | list<string> | yes | length 1..50 | A list of tag key-value pairs. Existing tags of the resource whose keys are members of this list will be removed from the Kinesis resource. |
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:.*(stream\|channel\|queue)/\S+$` | The Amazon Resource Name (ARN) of the Kinesis resource from which to remove tags. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountSettings`

- Updates the account-level settings for Amazon Kinesis Data Streams.<br>Updating account settings is a synchronous operation. Upon receiving the request, Kinesis Data Streams will return immediately with your account’s updated settings.<br>API limits<br>- Certain account configurations have minimum commitment windows. Attempting to update your settings prior to the end of the minimum commitment window might have certain restrictions.<br>- This API has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. TPS over 5 will initiate the `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateAccountSettings`
- CLI: `aws kinesis update-account-settings`
- boto3: `update_account_settings` (client `kinesis`)
- IAM actions: `kinesis:UpdateAccountSettings`

Request (`UpdateAccountSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumThroughputBillingCommitment` | [MinimumThroughputBillingCommitmentInput](shapes-1.md#minimumthroughputbillingcommitmentinput) | yes |  | Specifies the minimum throughput billing commitment configuration for your account. |

Response (`UpdateAccountSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MinimumThroughputBillingCommitment` | [MinimumThroughputBillingCommitmentOutput](shapes-1.md#minimumthroughputbillingcommitmentoutput) |  | The updated configuration of the minimum throughput billing commitment for your account. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateChannel`

- Updates the data freshness interval or the Amazon CloudWatch Logs configuration of an existing channel. You cannot change the destination, source stream, record format, schema, encryption configuration, or service execution role of an existing channel. To change any other setting, delete the channel and create a new one.<br>Updating a channel is an asynchronous operation. Upon receiving the request, Amazon Kinesis Data Streams sets the channel to the `UPDATING` state and returns immediately. After the change is applied, Amazon Kinesis Data Streams sets the channel back to the `ACTIVE` state.<br>This operation has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. Exceeding 5 TPS results in a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateChannel`
- CLI: `aws kinesis update-channel`
- boto3: `update_channel` (client `kinesis`)
- IAM actions: `kinesis:UpdateChannel`

Request (`UpdateChannelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:channel/\S+$` | The Amazon Resource Name (ARN) of the channel to update. |
| `S3DestinationConfiguration` | [S3DestinationUpdateInput](shapes-1.md#s3destinationupdateinput) | no |  | The updated configuration for a general purpose Amazon S3 destination. Specify this parameter when the channel delivers to a general purpose Amazon S3 bucket. Only `DataFreshnessInSeconds` can be updated. |
| `S3TablesDestinationConfiguration` | [S3TablesDestinationUpdateInput](shapes-1.md#s3tablesdestinationupdateinput) | no |  | The updated configuration for a streaming table destination. Specify this parameter when the channel delivers to streaming tables on Apache Iceberg in Amazon S3 Tables. Only `DataFreshnessInSeconds` can be updated. |
| `LoggingConfiguration` | [ChannelLoggingUpdateInput](shapes-1.md#channelloggingupdateinput) | no |  | The updated Amazon CloudWatch Logs configuration for the channel. |

Response (`UpdateChannelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelDescription` | [ChannelDescription](shapes-1.md#channeldescription) |  | The configuration and current status of the channel after the update, including its ARN, destination configuration, and lifecycle state. Immediately after the request, the state is `UPDATING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDeadLetterQueueRecordsVisibility`

- Changes the visibility timeout of up to 10 dead-letter records that you have received from the specified queue but not yet acknowledged. The result for each entry is reported individually in the response.<br>Because the request can result in a combination of successful and unsuccessful entries, check the `Failed` list even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateDeadLetterQueueRecordsVisibility`
- CLI: `aws kinesis update-dead-letter-queue-records-visibility`
- boto3: `update_dead_letter_queue_records_visibility` (client `kinesis`)
- IAM actions: `kinesis:UpdateDeadLetterQueueRecordsVisibility`

Request (`UpdateDeadLetterQueueRecordsVisibilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue whose dead-letter records are updated. |
| `Entries` | list<[UpdateDeadLetterQueueRecordsVisibilityRequestEntry](shapes-1.md#updatedeadletterqueuerecordsvisibilityrequestentry)> | yes | length 1..10 | The dead-letter records whose visibility timeout is changed, identified by their receipt handles, and the new visibility timeout for each. |

Response (`UpdateDeadLetterQueueRecordsVisibilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[UpdateDeadLetterQueueRecordsVisibilityResultEntry](shapes-1.md#updatedeadletterqueuerecordsvisibilityresultentry)> |  | The records whose visibility timeout was changed. |
| `Failed` | list<[UpdateDeadLetterQueueRecordsVisibilityErrorEntry](shapes-1.md#updatedeadletterqueuerecordsvisibilityerrorentry)> |  | The records whose visibility timeout was not changed, each with the reason the entry failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateMaxRecordSize`

- This allows you to update the `MaxRecordSize` of a single record that you can write to, and read from a stream. You can ingest and digest single records up to 10240 KiB.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateMaxRecordSize`
- CLI: `aws kinesis update-max-record-size`
- boto3: `update_max_record_size` (client `kinesis`)
- IAM actions: `kinesis:UpdateMaxRecordSize`

Request (`UpdateMaxRecordSizeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the stream for the `MaxRecordSize` update. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `MaxRecordSizeInKiB` | integer | yes | range 1024..10240 | The maximum record size of a single record in KiB that you can write to, and read from a stream. Specify a value between 1024 and 10240 KiB (1 to 10 MiB). If you specify a value that is out of this range, `UpdateMaxRecordSize` sends back an `ValidationException` message. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateQueue`

- Updates the configuration attributes of the specified queue. You can change the queue's visibility timeout, its dead-letter handling configuration, or both.<br>A new visibility timeout applies to records received after the update completes. Records that are already in flight keep the visibility timeout they were received with. To change the visibility timeout of a record that is already in flight, use UpdateQueueRecordsVisibility.<br>`UpdateQueue` is an asynchronous operation. Upon receiving an `UpdateQueue` request, Amazon Kinesis Data Streams sets the `QueueStatus` to `UPDATING`, and sets it back to `ACTIVE` when the update is complete. You can continue to receive and acknowledge records while the queue is `UPDATING`.<br>You can't change the data stream or the starting position of a queue after you create it. To read from a different stream or position, create a new queue.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateQueue`
- CLI: `aws kinesis update-queue`
- boto3: `update_queue` (client `kinesis`)
- IAM actions: `kinesis:UpdateQueue`

Request (`UpdateQueueInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue to update. |
| `QueueAttributes` | [QueueAttributes](shapes-1.md#queueattributes) | yes |  | The configuration attributes to apply to the queue. Attributes you do not specify are left unchanged. |

Response (`UpdateQueueOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueDescription` | [QueueDescription](shapes-1.md#queuedescription) |  | A description of the queue, including the updated attributes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateQueueRecordsVisibility`

- Changes the visibility timeout of up to 10 records that you have received from the specified queue but not yet acknowledged. The result for each entry is reported individually in the response.<br>Extend the visibility timeout of a record when your queue consumer needs more time to finish processing it, so the record does not become visible and get redelivered while it is still being processed. Set the visibility timeout to `0` to make a record visible in the queue immediately, so that it can be received again without waiting for its current timeout to expire.<br>Because the request can result in a combination of successful and unsuccessful entries, check the `Failed` list even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateQueueRecordsVisibility`
- CLI: `aws kinesis update-queue-records-visibility`
- boto3: `update_queue_records_visibility` (client `kinesis`)
- IAM actions: `kinesis:UpdateQueueRecordsVisibility`

Request (`UpdateQueueRecordsVisibilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:queue/\S+$` | The ARN of the queue the records were received from. |
| `Entries` | list<[UpdateQueueRecordsVisibilityRequestEntry](shapes-1.md#updatequeuerecordsvisibilityrequestentry)> | yes | length 1..10 | The records whose visibility timeout is changed, identified by their receipt handles, and the new visibility timeout for each. |

Response (`UpdateQueueRecordsVisibilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[UpdateQueueRecordsVisibilityResultEntry](shapes-1.md#updatequeuerecordsvisibilityresultentry)> |  | The records whose visibility timeout was changed. |
| `Failed` | list<[UpdateQueueRecordsVisibilityErrorEntry](shapes-1.md#updatequeuerecordsvisibilityerrorentry)> |  | The records whose visibility timeout was not changed, each with the reason the entry failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateShardCount`

- Updates the shard count of the specified stream to the specified number of shards. This API is only supported for the data streams with the provisioned capacity mode.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Updating the shard count is an asynchronous operation. Upon receiving the request, Kinesis Data Streams returns immediately and sets the status of the stream to `UPDATING`. After the update is complete, Kinesis Data Streams sets the status of the stream back to `ACTIVE`. Depending on the size of the stream, the scaling action could take a few minutes to complete. You can continue to read and write data to your stream while its status is `UPDATING`.<br>To update the shard count, Kinesis Data Streams performs splits or merges on individual shards. This can cause short-lived shards to be created, in addition to the final shards. These short-lived shards count towards your total shard limit for your account in the Region.<br>When using this operation, we recommend that you specify a target shard count that is a multiple of 25% (25%, 50%, 75%, 100%). You can specify any target value within your shard limit. However, if you specify a target that isn't a multiple of 25%, the scaling action might take longer to complete.<br>This operation has the following default limits. By default, you cannot do the following:<br>- Scale more than ten times per rolling 24-hour period per stream<br>- Scale up to more than double your current shard count for a stream<br>- Scale down below half your current shard count for a stream<br>- Scale up to more than 10000 shards in a stream<br>- Scale a stream with more than 10000 shards down unless the result is less than 10000 shards<br>- Scale up to more than the shard limit for your account<br>- Make over 10 TPS. TPS over 10 will trigger the LimitExceededException<br>For the default limits for an Amazon Web Services account, see [Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide. To request an increase in the call rate limit, the shard limit for this API, or your overall shard limit, use the [limits form](https://console.aws.amazon.com/support/v1#/case/create?issueType=service-limit-increase&limitType=service-code-kinesis).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateShardCount`
- CLI: `aws kinesis update-shard-count`
- boto3: `update_shard_count` (client `kinesis`)
- IAM actions: `kinesis:UpdateShardCount`

Request (`UpdateShardCountInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream. |
| `TargetShardCount` | integer | yes | range 1.. | The new number of shards. This value has the following default limits. By default, you cannot do the following:<br>- Set this value to more than double your current shard count for a stream.<br>- Set this value below half your current shard count for a stream.<br>- Set this value to more than 10000 shards in a stream (the default limit for shard count per stream is 10000 per account per region), unless you request a limit increase.<br>- Scale a stream with more than 10000 shards down unless you set this value to less than 10000 shards. |
| `ScalingType` | [ScalingType](shapes-1.md#scalingtype) | yes |  | The scaling type. Uniform scaling creates shards of equal size. |
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |

Response (`UpdateShardCountOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamName` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream. |
| `CurrentShardCount` | integer | range 1.. | The current number of shards. |
| `TargetShardCount` | integer | range 1.. | The updated number of shards. |
| `StreamARN` | string | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateStreamMode`

- Updates the capacity mode of the data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data stream.<br>If you'd still like to proactively scale your on-demand data stream’s capacity, you can unlock the warm throughput feature for on-demand data streams by enabling `MinimumThroughputBillingCommitment` for your account. Once your account has `MinimumThroughputBillingCommitment` enabled, you can specify the warm throughput in MiB per second that your stream can support in writes.<br>You can't switch a data stream from on-demand to provisioned capacity mode while the stream has one or more queues. Delete the queues with DeleteQueue before you change the capacity mode.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateStreamMode`
- CLI: `aws kinesis update-stream-mode`
- boto3: `update_stream_mode` (client `kinesis`)
- IAM actions: `kinesis:UpdateStreamMode`

Request (`UpdateStreamModeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | Specifies the ARN of the data stream whose capacity mode you want to update. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `StreamModeDetails` | [StreamModeDetails](shapes-1.md#streammodedetails) | yes |  | Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. |
| `WarmThroughputMiBps` | integer | no | range 0.. | The target warm throughput in MB/s that the stream should be scaled to handle. This represents the throughput capacity that will be immediately available for write operations. This field is only valid when the stream mode is being updated to on-demand. |

Response: none

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateStreamRecordDistributionStrategy`

- Updates the record distribution strategy for the specified Amazon Kinesis Data Streams on-demand data stream. The record distribution strategy determines how Amazon Kinesis Data Streams distributes records across the shards in a stream.<br>Note:<br>You must specify the stream using the `StreamARN` parameter.<br>The record distribution strategy is a stream-level setting. You can switch between the following strategies at any time, and the change takes effect immediately without downtime, data loss, or disruption to producer or consumer applications:<br>- `AUTO` – Amazon Kinesis Data Streams distributes records evenly across shards using service-managed algorithms, and ignores any partition key and `ExplicitHashKey` that a producer provides. Use this strategy for stateless workloads that do not require partition-key ordering.<br>- `USER_PARTITION_KEY` – Producers must provide a partition key, and Amazon Kinesis Data Streams uses the partition key to determine shard placement. Records that share a partition key are sent to the same shard. This is the default strategy.<br>This operation is only supported for data streams that use the on-demand capacity mode. Provisioned capacity mode streams do not support the record distribution strategy setting. Attempting to set `AUTO` on a provisioned stream results in an `InvalidArgumentException`.<br>New records that arrive after the change are distributed according to the new strategy. Records already in the stream keep their original shard assignments and are not redistributed.
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateStreamRecordDistributionStrategy`
- CLI: `aws kinesis update-stream-record-distribution-strategy`
- boto3: `update_stream_record_distribution_strategy` (client `kinesis`)
- IAM actions: `kinesis:UpdateStreamRecordDistributionStrategy`

Request (`UpdateStreamRecordDistributionStrategyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | yes | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The Amazon Resource Name (ARN) of the stream to update. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `RecordDistributionStrategy` | [RecordDistributionStrategy](shapes-1.md#recorddistributionstrategy) | yes |  | The record distribution strategy to apply to the stream. Specify one of the following values:<br>- `AUTO` – Amazon Kinesis Data Streams distributes records evenly across shards and ignores any partition key and `ExplicitHashKey` that producers supply.<br>- `USER_PARTITION_KEY` – Producers must supply a partition key, which Amazon Kinesis Data Streams uses to determine shard placement. This is the default. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateStreamWarmThroughput`

- Updates the warm throughput configuration for the specified Amazon Kinesis Data Streams on-demand data stream. Updates the warm throughput configuration for the specified on-demand data stream. Use this operation to scale your stream to a specified throughput level before anticipated traffic spikes, or to release excess capacity after traffic has decreased.<br>Note:<br>When invoking this API, you must use either the `StreamARN` or the `StreamName` parameter, or both. It is recommended that you use the `StreamARN` input parameter when you invoke this API.<br>Updating the warm throughput is an asynchronous operation. Upon receiving the request, Kinesis Data Streams returns immediately and sets the status of the stream to `UPDATING`. After the update is complete, Kinesis Data Streams sets the status of the stream back to `ACTIVE`. Depending on the size of the stream, the scaling action could take a few minutes to complete. You can continue to read and write data to your stream while its status is `UPDATING`.<br>This operation is only supported for data streams with the on-demand capacity mode in accounts that have `MinimumThroughputBillingCommitment` enabled. Provisioned capacity mode streams do not support warm throughput configuration.<br>To release excess capacity, call the API again and set the warm throughput to the same or a lower value.<br>This operation has the following default limits. By default, you cannot do the following:<br>- Scale to more than 10 GiBps for an on-demand stream.<br>- This API has a call limit of 5 transactions per second (TPS) for each Amazon Web Services account. TPS over 5 will initiate the `LimitExceededException`.<br>For the default limits for an Amazon Web Services account, see [Streams Limits](https://docs.aws.amazon.com/kinesis/latest/dev/service-sizes-and-limits.html) in the Amazon Kinesis Data Streams Developer Guide. To request an increase in the call rate limit, the shard limit for this API, or your overall shard limit, use the [limits form](https://console.aws.amazon.com/support/v1#/case/create?issueType=service-limit-increase&limitType=service-code-kinesis).
- HTTP: `POST /` with `X-Amz-Target: Kinesis_20131202.UpdateStreamWarmThroughput`
- CLI: `aws kinesis update-stream-warm-throughput`
- boto3: `update_stream_warm_throughput` (client `kinesis`)
- IAM actions: `kinesis:UpdateStreamWarmThroughput`

Request (`UpdateStreamWarmThroughputInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamARN` | string | no | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream to be updated. |
| `StreamName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream to be updated. |
| `StreamId` | string | no | length 1..24; pattern `^[a-z0-9]{20}-[a-z0-9]{3}$` | Not Implemented. Reserved for future use. |
| `WarmThroughputMiBps` | integer | yes | range 0.. | The target warm throughput in MB/s that the stream should be scaled to handle. This represents the throughput capacity that will be immediately available for write operations. |

Response (`UpdateStreamWarmThroughputOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamARN` | string | length 1..2048; pattern `^arn:aws.*:kinesis:.*:\d{12}:stream/\S+$` | The ARN of the stream that was updated. |
| `StreamName` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the stream that was updated. |
| `WarmThroughput` | [WarmThroughputObject](shapes-1.md#warmthroughputobject) |  | Specifies the updated warm throughput configuration for your data stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis/service/2013-12-02/kinesis-2013-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kinesis/2013-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
