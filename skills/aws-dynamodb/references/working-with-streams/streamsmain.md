---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.html
---

# Change data capture with Amazon DynamoDB

## Signature / Usage

Many applications benefit from capturing changes to items stored in a DynamoDB table, at the point in time when such changes occur. The following are some example use cases:
- A popular mobile app modifies data in a DynamoDB table, at the rate of thousands of updates per second. Another application captures and stores data about these updates, providing near-real-time usage metrics for the mobile app.
- A financial application modifies stock market data in a DynamoDB table. Different applications running in parallel track these changes in real time, compute value-at-risk, and automatically rebalance portfolios based on stock price movements.
- Sensors in transportation vehicles and industrial equipment send data to a DynamoDB table. Different applications monitor performance and send messaging alerts when a problem is detected, predict any potential defects by applying machine learning algorithms, and compress and archive data to Amazon Simple Storage Service (Amazon S3).
- An application automatically sends notifications to the mobile devices of all friends in a group as soon as one friend uploads a new picture.
- A new customer adds data to a DynamoDB table. This event invokes another application that sends a welcome email to the new customer.

DynamoDB supports streaming of item-level change data capture records in near-real time. You can build applications that consume these streams and take action based on the contents.

> [!NOTE]
> Adding tags to DynamoDB Streams and using [attribute-based access control (ABAC)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/access-control-resource-based.html) with DynamoDB Streams are supported.

The following video will give you an introductory look at the change data capture concept.

### Streaming options for change data capture

DynamoDB offers two streaming models for change data capture: Kinesis Data Streams for DynamoDB and DynamoDB Streams.

To help you choose the right solution for your application, the following table summarizes the features of each streaming model.

You can enable both streaming models on the same DynamoDB table.

The following video talks more about the differences between the two options.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.Tutorial.html

```bash
aws dynamodb create-table \
    --table-name BarkTable \
    --attribute-definitions AttributeName=Username,AttributeType=S AttributeName=Timestamp,AttributeType=S \
    --key-schema AttributeName=Username,KeyType=HASH  AttributeName=Timestamp,KeyType=RANGE \
    --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5 \
    --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES
```

## Options / Props

### Streaming options for change data capture

| Properties | Kinesis Data Streams for DynamoDB | DynamoDB Streams |
| --- | --- | --- |
| Data retention |  Up to [1 year](https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html). | 24 hours. |
| Kinesis Client Library (KCL) support | Supports [KCL versions 1.X, 2.X, and 3.X](https://docs.aws.amazon.com/streams/latest/dev/custom-kcl-consumers.html). | Supports [KCL versions 1.X and 2.X](https://docs.aws.amazon.com/streams/latest/dev/custom-kcl-consumers.html). |
| Number of consumers | Up to [5 simultaneous](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html) consumers per shard, or up to 20 simultaneous consumers per shard with [enhanced fan-out](https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html).  | Up to [2 simultaneous](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html#limits-dynamodb-streams) consumers per shard. |
| Throughput quotas | Unlimited. | Subject to throughput [quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html#limits-dynamodb-streams) by DynamoDB table and AWS Region. |
| Record delivery model | Pull model over HTTP using [GetRecords](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html) and with [enhanced fan-out](https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html), Kinesis Data Streams pushes the records over HTTP/2 by using [SubscribeToShard](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_SubscribeToShard.html). | Pull model over HTTP using [GetRecords](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetRecords.html). |
| Ordering of records | The timestamp attribute on each stream record can be used to identify the actual order in which changes occurred in the DynamoDB table. | For each item that is modified in a DynamoDB table, the stream records appear in the same sequence as the actual modifications to the item. |
| Duplicate records | Duplicate records might occasionally appear in the stream. | No duplicate records appear in the stream. |
| Stream processing options | Process stream records using [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html), [Amazon Managed Service for Apache Flink](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/what-is.html), [Kinesis data firehose](https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html) , or [AWS Glue streaming ETL](https://docs.aws.amazon.com/glue/latest/dg/add-job-streaming.html).  | Process stream records using [AWS Lambda](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html) or [DynamoDB Streams Kinesis adapter](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html). |
| Durability level | [Availability zones](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/disaster-recovery-resiliency.html) to provide automatic failover without interruption. | [Availability zones](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/disaster-recovery-resiliency.html) to provide automatic failover without interruption. |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.Tutorial.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed `create-table` command enables a stream with `--stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES`, that is, DynamoDB Streams, which this page compares with Kinesis Data Streams for DynamoDB.
- Corrected from the official docs: the source says "aren't supported"; the ABAC for DynamoDB Streams page of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-streams.html, retrieved 2026-12-02) states that "DynamoDB Streams supports attribute-based access control (ABAC)" and that "you attach tags to your streams and use tag-based conditions in your IAM policies to control access to them", and the Service Authorization Reference for DynamoDB (`references/iam-actions/dynamodb.md` of this skill) lists `stream` as a resource type of `TagResource` and `aws:ResourceTag/${TagKey}` for `DescribeStream`, `GetRecords` and `GetShardIterator`; so the note says that they are supported.
- Caution: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-streams.html (retrieved 2026-12-02) states that "For existing customers, Streams ABAC is disabled by default, and you enable it after you audit your policies"; check the Streams ABAC status of your account before you rely on tag-based conditions for streams.
- Source inconsistency: the page tagging-streams.md of this skill (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Streams.html, retrieved 2026-12-02) states that tags are managed on existing streams and the ABAC for DynamoDB Streams page cited above states that "you attach tags to your streams", while `references/working-with-tables/tagging.md` (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html, retrieved 2026-12-02) states "Currently, DynamoDB Streams usage cannot be tagged."
- Source inconsistency: the table of the source says that DynamoDB Streams "Supports KCL versions 1.X and 2.X"; the page streams-kcladapter.md of this skill (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html, retrieved 2026-12-02) states that "DynamoDB recommends using KCL version 3.5.x\+ with AWS SDK for Java v2.x" and that "Amazon Kinesis Client Library (KCL) versions 1.x and 2.x are outdated", and streams-migrating-kcl.md describes the migration from KCL 1.x to KCL 3.5.x\+ with DynamoDB Streams Kinesis Adapter 2.4.x\+. Read this as: the table lists the KCL versions that the service can serve, while the KCL adapter page gives the recommended version.
- Other key-value and NoSQL services are covered by their own skills (for example upstash for Redis and gcp-databases-nosql for Firestore / Bigtable); this skill covers DynamoDB only.
- Omitted: the images and the videos (image links) of the source page; the text that introduces them is kept.
- Omitted: the "Topics" link list of the source page; the category README lists the pages.

## Related

- [working-with-streams](./README.md)
- [kds](./kds.md)
- [streams](./streams.md)
