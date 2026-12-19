---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html
---

# Amazon Kinesis Data Streams IAM actions, resources and condition keys (`kinesis`)

## Signature / Usage

Use `kinesis:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kinesis` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/streams/latest/dev/controlling-access.html (lines 210-221 of its Markdown twin https://docs.aws.amazon.com/streams/latest/dev/controlling-access.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "kinesis:*",
            "Resource": [
            "arn:aws:kinesis:us-east-1:111122223333:stream/stream1"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kinesis:AcknowledgeDeadLetterQueueRecords` | Grants permission to acknowledge one or more dead-letter records received from the specified queue so the queue does not deliver them again | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:AcknowledgeQueueRecords` | Grants permission to acknowledge one or more data records received from the specified queue so the queue does not deliver them again | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:AddTagsToStream` | Grants permission to add or update tags for the specified Amazon Kinesis stream. Each stream can have up to 50 tags | Tagging, Write | stream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:CreateChannel` | Grants permission to create a channel that delivers data from a selected single stream to a destination | Write | channel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:CreateQueue` | Grants permission to create a queue | Write | queue\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:CreateStream` | Grants permission to create a Amazon Kinesis stream | Write | stream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:DecreaseStreamRetentionPeriod` | Grants permission to decrease the stream's retention period, which is the length of time data records are accessible after they are added to the stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DeleteChannel` | Grants permission to delete the specified channel | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DeleteQueue` | Grants permission to delete the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DeleteResourcePolicy` | Grants permission to delete a resource policy associated with a specified stream, consumer, or queue | Write | consumer\*, queue\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DeleteStream` | Grants permission to delete a stream and all its shards and data | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DeregisterStreamConsumer` | Grants permission to deregister a stream consumer with a Kinesis data stream | Write | consumer\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DescribeAccountSettings` | Grants permission to describe the account-level settings for Amazon Kinesis Data Streams | Read | not listed | not listed |
| `kinesis:DescribeChannel` | Grants permission to describe the specified channel | Read | channel\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DescribeLimits` | Grants permission to describe the shard limits and usage for the account | Read | not listed | not listed |
| `kinesis:DescribeQueue` | Grants permission to describe the specified queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DescribeStream` | Grants permission to describe the specified stream | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DescribeStreamConsumer` | Grants permission to get the description of a registered stream consumer | Read | consumer\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DescribeStreamSummary` | Grants permission to provide a summarized description of the specified Kinesis data stream without the shard list | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:DisableEnhancedMonitoring` | Grants permission to disables enhanced monitoring | Write | not listed | not listed |
| `kinesis:EnableEnhancedMonitoring` | Grants permission to enable enhanced Kinesis data stream monitoring for shard-level metrics | Write | not listed | not listed |
| `kinesis:GetRecords` | Grants permission to get data records from a shard | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:GetResourcePolicy` | Grants permission to get a resource policy associated with a specified stream, consumer, or queue | Read | consumer\*, queue\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:GetShardIterator` | Grants permission to get a shard iterator. A shard iterator expires five minutes after it is returned to the requester | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:IncreaseStreamRetentionPeriod` | Grants permission to increase the stream's retention period, which is the length of time data records are accessible after they are added to the stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ListChannels` | Grants permission to list the channels in the account, optionally filtered by stream | List | not listed | not listed |
| `kinesis:ListQueues` | Grants permission to list the queues in the account, optionally filtered by stream | List | not listed | not listed |
| `kinesis:ListShards` | Grants permission to list the shards in a stream and provides information about each shard | List | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ListStreamConsumers` | Grants permission to list the stream consumers registered to receive data from a Kinesis stream using enhanced fan-out, and provides information about each consumer | List | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ListStreams` | Grants permission to list your streams | List | not listed | not listed |
| `kinesis:ListTagsForResource` | Grants permission to list the tags for the specified Amazon Kinesis resource | Read | channel\*, consumer\*, queue\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ListTagsForStream` | Grants permission to list the tags for the specified Amazon Kinesis stream | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:MergeShards` | Grants permission to merge two adjacent shards in a stream and combines them into a single shard to reduce the stream's capacity to ingest and transport data | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:PutRecord` | Grants permission to write a single data record from a producer into an Amazon Kinesis stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:PutRecords` | Grants permission to write multiple data records from a producer into an Amazon Kinesis stream in a single call (also referred to as a PutRecords request) | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:PutResourcePolicy` | Grants permission to attach a resource policy to a specified stream, consumer, or queue | Write | consumer\*, queue\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ReceiveDeadLetterQueueRecords` | Grants permission to receive one or more dead-letter records from the specified queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:ReceiveQueueRecords` | Grants permission to receive one or more data records from the specified queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:RegisterStreamConsumer` | Grants permission to register a stream consumer with a Kinesis data stream | Write | stream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:RemoveTagsFromStream` | Grants permission to remove tags from the specified Kinesis data stream. Removed tags are deleted and cannot be recovered after this operation successfully completes | Tagging, Write | stream\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:RestoreDeadLetterQueueRecords` | Grants permission to restore one or more dead-letter records in the specified queue to the normal receive path | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:SplitShard` | Grants permission to split a shard into two new shards in the Kinesis data stream, to increase the stream's capacity to ingest and transport data | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:StartStreamEncryption` | Grants permission to enable or update server-side encryption using an AWS KMS key for a specified stream | Write | kmsKey\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:StopStreamEncryption` | Grants permission to disable server-side encryption for a specified stream | Write | kmsKey\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:SubscribeToShard` | Grants permission to listen to a specific shard with enhanced fan-out | Read | consumer\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:TagResource` | Grants permission to add or update tags for the specified Amazon Kinesis resource. Each resource can have up to 50 tags | Tagging, Write | channel\*, consumer\*, queue\*, stream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:UntagResource` | Grants permission to remove tags from the specified Kinesis data resource. Removed tags are deleted and cannot be recovered after this operation successfully completes | Tagging, Write | channel\*, consumer\*, queue\*, stream\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesis:UpdateAccountSettings` | Grants permission to update the account-level settings for Amazon Kinesis Data Streams | Write | not listed | not listed |
| `kinesis:UpdateChannel` | Grants permission to update the logging configuration and destination data freshness for the specified channel | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateDeadLetterQueueRecordsVisibility` | Grants permission to change the visibility timeout of one or more dead-letter records received from the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateMaxRecordSize` | Grants permission to update the maximum record size for a Kinesis data stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateQueue` | Grants permission to update the attributes of the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateQueueRecordsVisibility` | Grants permission to change the visibility timeout of one or more data records received from the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateShardCount` | Grants permission to update the shard count of the specified stream to the specified number of shards | Write | not listed | not listed |
| `kinesis:UpdateStreamMode` | Grants permission to update the capacity mode of the data stream | Write | not listed | not listed |
| `kinesis:UpdateStreamRecordDistributionStrategy` | Grants permission to update the record distribution strategy for a Kinesis data stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:UpdateStreamWarmThroughput` | Grants permission to update the warm throughput for a Kinesis on-demand data stream | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:AssociateStreamsWithChannel` | Grants permission to associate a stream with a channel | Write | channel\*, stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:AssociateStreamsWithQueue` | Grants permission to associate the specified stream with a queue when the queue is created | Write | stream\* | `aws:ResourceTag/${TagKey}` |
| `kinesis:InjectApiError` | Grants permission to temporarily inject errors for target API requests | Write | not listed | `kinesis:FisActionId`, `kinesis:FisInjectPercentage`, `kinesis:FisTargetArns` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `channel` | `arn:${Partition}:kinesis:${Region}:${Account}:channel/${ChannelId}` | `aws:ResourceTag/${TagKey}` |
| `consumer` | `arn:${Partition}:kinesis:${Region}:${Account}:${StreamType}/${StreamName}/consumer/${ConsumerName}:${ConsumerCreationTimpstamp}` | `aws:ResourceTag/${TagKey}` |
| `kmsKey` | `arn:${Partition}:kms:${Region}:${Account}:key/${KeyId}` | `aws:ResourceTag/${TagKey}` |
| `queue` | `arn:${Partition}:kinesis:${Region}:${Account}:queue/${QueueId}` | `aws:ResourceTag/${TagKey}` |
| `stream` | `arn:${Partition}:kinesis:${Region}:${Account}:stream/${StreamName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `kinesis:FisActionId` | Filters access by the ID of an AWS FIS action | String |
| `kinesis:FisInjectPercentage` | Filters access by the percentage of calls being affected by an AWS FIS action | Numeric |
| `kinesis:FisTargetArns` | Filters access by the ARN of an AWS FIS target | ArrayOfARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcknowledgeDeadLetterQueueRecords` | not listed | `kinesis:AcknowledgeDeadLetterQueueRecords` |
| `AcknowledgeQueueRecords` | not listed | `kinesis:AcknowledgeQueueRecords` |
| `AddTagsToStream` | not listed | `kinesis:AddTagsToStream` |
| `CreateChannel` | not listed | `kinesis:AssociateStreamsWithChannel`, `kinesis:CreateChannel`, `kinesis:TagResource`, `iam:PassRole` |
| `CreateQueue` | not listed | `kinesis:AssociateStreamsWithQueue`, `kinesis:CreateQueue`, `kinesis:TagResource` |
| `CreateStream` | not listed | `kinesis:AddTagsToStream`, `kinesis:CreateStream` |
| `DecreaseStreamRetentionPeriod` | not listed | `kinesis:DecreaseStreamRetentionPeriod` |
| `DeleteChannel` | not listed | `kinesis:DeleteChannel` |
| `DeleteQueue` | not listed | `kinesis:DeleteQueue` |
| `DeleteResourcePolicy` | not listed | `kinesis:DeleteResourcePolicy` |
| `DeleteStream` | not listed | `kinesis:DeleteStream` |
| `DeregisterStreamConsumer` | not listed | `kinesis:DeregisterStreamConsumer` |
| `DescribeAccountSettings` | not listed | `kinesis:DescribeAccountSettings` |
| `DescribeChannel` | not listed | `kinesis:DescribeChannel` |
| `DescribeLimits` | not listed | `kinesis:DescribeLimits` |
| `DescribeQueue` | not listed | `kinesis:DescribeQueue` |
| `DescribeStream` | not listed | `kinesis:DescribeStream` |
| `DescribeStreamConsumer` | not listed | `kinesis:DescribeStreamConsumer` |
| `DescribeStreamSummary` | not listed | `kinesis:DescribeStreamSummary` |
| `DisableEnhancedMonitoring` | not listed | `kinesis:DisableEnhancedMonitoring` |
| `EnableEnhancedMonitoring` | not listed | `kinesis:EnableEnhancedMonitoring` |
| `GetRecords` | not listed | `kinesis:GetRecords` |
| `GetResourcePolicy` | not listed | `kinesis:GetResourcePolicy` |
| `GetShardIterator` | not listed | `kinesis:GetShardIterator` |
| `IncreaseStreamRetentionPeriod` | not listed | `kinesis:IncreaseStreamRetentionPeriod` |
| `ListChannels` | not listed | `kinesis:ListChannels` |
| `ListQueues` | not listed | `kinesis:ListQueues` |
| `ListShards` | not listed | `kinesis:ListShards` |
| `ListStreamConsumers` | not listed | `kinesis:ListStreamConsumers` |
| `ListStreams` | not listed | `kinesis:ListStreams` |
| `ListTagsForResource` | not listed | `kinesis:ListTagsForResource` |
| `ListTagsForStream` | not listed | `kinesis:ListTagsForStream` |
| `MergeShards` | not listed | `kinesis:MergeShards` |
| `PutRecord` | not listed | `kinesis:PutRecord` |
| `PutRecords` | not listed | `kinesis:PutRecords` |
| `PutResourcePolicy` | not listed | `kinesis:PutResourcePolicy` |
| `ReceiveDeadLetterQueueRecords` | not listed | `kinesis:ReceiveDeadLetterQueueRecords` |
| `ReceiveQueueRecords` | not listed | `kinesis:ReceiveQueueRecords` |
| `RegisterStreamConsumer` | not listed | `kinesis:RegisterStreamConsumer`, `kinesis:TagResource` |
| `RemoveTagsFromStream` | not listed | `kinesis:RemoveTagsFromStream` |
| `RestoreDeadLetterQueueRecords` | not listed | `kinesis:RestoreDeadLetterQueueRecords` |
| `SplitShard` | not listed | `kinesis:SplitShard` |
| `StartStreamEncryption` | not listed | `kinesis:StartStreamEncryption` |
| `StopStreamEncryption` | not listed | `kinesis:StopStreamEncryption` |
| `SubscribeToShard` | not listed | `kinesis:SubscribeToShard` |
| `TagResource` | not listed | `kinesis:TagResource` |
| `UntagResource` | not listed | `kinesis:UntagResource` |
| `UpdateAccountSettings` | not listed | `kinesis:UpdateAccountSettings` |
| `UpdateChannel` | not listed | `kinesis:UpdateChannel` |
| `UpdateDeadLetterQueueRecordsVisibility` | not listed | `kinesis:UpdateDeadLetterQueueRecordsVisibility` |
| `UpdateMaxRecordSize` | not listed | `kinesis:UpdateMaxRecordSize` |
| `UpdateQueue` | not listed | `kinesis:UpdateQueue` |
| `UpdateQueueRecordsVisibility` | not listed | `kinesis:UpdateQueueRecordsVisibility` |
| `UpdateShardCount` | not listed | `kinesis:UpdateShardCount` |
| `UpdateStreamMode` | not listed | `kinesis:UpdateStreamMode` |
| `UpdateStreamRecordDistributionStrategy` | not listed | `kinesis:UpdateStreamRecordDistributionStrategy` |
| `UpdateStreamWarmThroughput` | not listed | `kinesis:UpdateStreamWarmThroughput` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/streams/latest/dev/controlling-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/streams/latest/dev/controlling-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 210-221 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
