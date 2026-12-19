# Amazon Kinesis API (kinesis)

| Name | Description | Path |
|---|---|---|
| `AcknowledgeDeadLetterQueueRecords` | Acknowledges up to 10 dead-letter records in the specified queue, so the queue doesn't return them again. | [operations-1.md](operations-1.md#acknowledgedeadletterqueuerecords) |
| `AcknowledgeQueueRecords` | Acknowledges up to 10 records from the specified queue. | [operations-1.md](operations-1.md#acknowledgequeuerecords) |
| `AddTagsToStream` | Adds or updates tags for the specified Kinesis data stream. | [operations-1.md](operations-1.md#addtagstostream) |
| `CreateChannel` | Creates a channel that delivers records from a Kinesis data stream to a destination. | [operations-1.md](operations-1.md#createchannel) |
| `CreateQueue` | Creates a queue on the specified data stream. | [operations-1.md](operations-1.md#createqueue) |
| `CreateStream` | Creates a Kinesis data stream. | [operations-1.md](operations-1.md#createstream) |
| `DecreaseStreamRetentionPeriod` | Decreases the Kinesis data stream's retention period, which is the length of time data records are accessible after ... | [operations-1.md](operations-1.md#decreasestreamretentionperiod) |
| `DeleteChannel` | Deletes the specified channel. | [operations-1.md](operations-1.md#deletechannel) |
| `DeleteQueue` | Deletes the specified queue. | [operations-1.md](operations-1.md#deletequeue) |
| `DeleteResourcePolicy` | Delete a policy for the specified data stream, consumer, or queue. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteStream` | Deletes a Kinesis data stream and all its shards and data. | [operations-1.md](operations-1.md#deletestream) |
| `DeregisterStreamConsumer` | To deregister a consumer, provide its ARN. | [operations-1.md](operations-1.md#deregisterstreamconsumer) |
| `DescribeAccountSettings` | Describes the account-level settings for Amazon Kinesis Data Streams. | [operations-1.md](operations-1.md#describeaccountsettings) |
| `DescribeChannel` | Describes the specified channel, including its configuration and current status. | [operations-1.md](operations-1.md#describechannel) |
| `DescribeLimits` | Describes the shard limits and usage for the account. | [operations-1.md](operations-1.md#describelimits) |
| `DescribeQueue` | Returns a description of the specified queue, including its status, the data stream it delivers records from, and its ... | [operations-1.md](operations-1.md#describequeue) |
| `DescribeStream` | Describes the specified Kinesis data stream. | [operations-1.md](operations-1.md#describestream) |
| `DescribeStreamConsumer` | To get the description of a registered consumer, provide the ARN of the consumer. | [operations-1.md](operations-1.md#describestreamconsumer) |
| `DescribeStreamSummary` | Provides a summarized description of the specified Kinesis data stream without the shard list. | [operations-1.md](operations-1.md#describestreamsummary) |
| `DisableEnhancedMonitoring` | Disables enhanced monitoring. | [operations-1.md](operations-1.md#disableenhancedmonitoring) |
| `EnableEnhancedMonitoring` | Enables enhanced Kinesis data stream monitoring for shard-level metrics. | [operations-1.md](operations-1.md#enableenhancedmonitoring) |
| `GetRecords` | Gets data records from a Kinesis data stream's shard. | [operations-1.md](operations-1.md#getrecords) |
| `GetResourcePolicy` | Returns a policy attached to the specified data stream, consumer, or queue. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetShardIterator` | Gets an Amazon Kinesis shard iterator. | [operations-1.md](operations-1.md#getsharditerator) |
| `IncreaseStreamRetentionPeriod` | Increases the Kinesis data stream's retention period, which is the length of time data records are accessible after ... | [operations-1.md](operations-1.md#increasestreamretentionperiod) |
| `ListChannels` | Lists the channels in your account. | [operations-1.md](operations-1.md#listchannels) |
| `ListQueues` | Returns a summary of each queue in the Amazon Web Services account and Region used by the request. | [operations-1.md](operations-1.md#listqueues) |
| `ListShards` | Lists the shards in a stream and provides information about each shard. | [operations-1.md](operations-1.md#listshards) |
| `ListStreamConsumers` | Lists the consumers registered to receive data from a stream using enhanced fan-out, and provides information about ... | [operations-1.md](operations-1.md#liststreamconsumers) |
| `ListStreams` | Lists your Kinesis data streams. | [operations-1.md](operations-1.md#liststreams) |
| `ListTagsForResource` | List all tags added to the specified Kinesis resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTagsForStream` | Lists the tags for the specified Kinesis data stream. | [operations-1.md](operations-1.md#listtagsforstream) |
| `MergeShards` | Merges two adjacent shards in a Kinesis data stream and combines them into a single shard to reduce the stream's ... | [operations-1.md](operations-1.md#mergeshards) |
| `PutRecord` | Writes a single data record into an Amazon Kinesis data stream. | [operations-1.md](operations-1.md#putrecord) |
| `PutRecords` | Writes multiple data records into a Kinesis data stream in a single call (also referred to as a `PutRecords` request). | [operations-1.md](operations-1.md#putrecords) |
| `PutResourcePolicy` | Attaches a resource-based policy to a data stream, a queue, or an enhanced fan-out consumer. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `ReceiveDeadLetterQueueRecords` | Receives up to 10 dead-letter records from the specified queue. | [operations-1.md](operations-1.md#receivedeadletterqueuerecords) |
| `ReceiveQueueRecords` | Receives up to 10 records from the specified queue. | [operations-1.md](operations-1.md#receivequeuerecords) |
| `RegisterStreamConsumer` | Registers a consumer with a Kinesis data stream. | [operations-1.md](operations-1.md#registerstreamconsumer) |
| `RemoveTagsFromStream` | Removes tags from the specified Kinesis data stream. | [operations-1.md](operations-1.md#removetagsfromstream) |
| `RestoreDeadLetterQueueRecords` | Restores up to 10 dead-letter records in the specified queue. | [operations-1.md](operations-1.md#restoredeadletterqueuerecords) |
| `SplitShard` | Splits a shard into two new shards in the Kinesis data stream, to increase the stream's capacity to ingest and ... | [operations-1.md](operations-1.md#splitshard) |
| `StartStreamEncryption` | Enables or updates server-side encryption using an Amazon Web Services KMS key for a specified stream. | [operations-1.md](operations-1.md#startstreamencryption) |
| `StopStreamEncryption` | Disables server-side encryption for a specified stream. | [operations-1.md](operations-1.md#stopstreamencryption) |
| `SubscribeToShard` | This operation establishes an HTTP/2 connection between the consumer you specify in the `ConsumerARN` parameter and the ... | [operations-1.md](operations-1.md#subscribetoshard) |
| `TagResource` | Adds or updates tags for the specified Kinesis resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from the specified Kinesis resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAccountSettings` | Updates the account-level settings for Amazon Kinesis Data Streams. | [operations-1.md](operations-1.md#updateaccountsettings) |
| `UpdateChannel` | Updates the data freshness interval or the Amazon CloudWatch Logs configuration of an existing channel. | [operations-1.md](operations-1.md#updatechannel) |
| `UpdateDeadLetterQueueRecordsVisibility` | Changes the visibility timeout of up to 10 dead-letter records that you have received from the specified queue but not ... | [operations-1.md](operations-1.md#updatedeadletterqueuerecordsvisibility) |
| `UpdateMaxRecordSize` | This allows you to update the `MaxRecordSize` of a single record that you can write to, and read from a stream. | [operations-1.md](operations-1.md#updatemaxrecordsize) |
| `UpdateQueue` | Updates the configuration attributes of the specified queue. | [operations-1.md](operations-1.md#updatequeue) |
| `UpdateQueueRecordsVisibility` | Changes the visibility timeout of up to 10 records that you have received from the specified queue but not yet ... | [operations-1.md](operations-1.md#updatequeuerecordsvisibility) |
| `UpdateShardCount` | Updates the shard count of the specified stream to the specified number of shards. | [operations-1.md](operations-1.md#updateshardcount) |
| `UpdateStreamMode` | Updates the capacity mode of the data stream. | [operations-1.md](operations-1.md#updatestreammode) |
| `UpdateStreamRecordDistributionStrategy` | Updates the record distribution strategy for the specified Amazon Kinesis Data Streams on-demand data stream. | [operations-1.md](operations-1.md#updatestreamrecorddistributionstrategy) |
| `UpdateStreamWarmThroughput` | Updates the warm throughput configuration for the specified Amazon Kinesis Data Streams on-demand data stream. | [operations-1.md](operations-1.md#updatestreamwarmthroughput) |
| Data types | Structures, unions, enums and errors referenced by the operations of `kinesis`. | [shapes-1.md](shapes-1.md) |
