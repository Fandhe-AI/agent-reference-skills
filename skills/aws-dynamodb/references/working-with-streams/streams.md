---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html
---

# Change data capture for DynamoDB Streams

## Signature / Usage

 DynamoDB Streams captures a time-ordered sequence of item-level modifications in any DynamoDB table and stores this information in a log for up to 24 hours. Applications can access this log and view the data items as they appeared before and after they were modified, in near-real time.

 Encryption at rest encrypts the data in DynamoDB streams. For more information, see [DynamoDB encryption at rest](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EncryptionAtRest.html).

A *DynamoDB stream* is an ordered flow of information about changes to items in a DynamoDB table. When you enable a stream on a table, DynamoDB captures information about every modification to data items in the table.

Whenever an application creates, updates, or deletes items in the table, DynamoDB Streams writes a stream record with the primary key attributes of the items that were modified. A *stream record* contains information about a data modification to a single item in a DynamoDB table. You can configure the stream so that the stream records capture additional information, such as the "before" and "after" images of modified items.

DynamoDB Streams helps make sure the following:
- Each stream record appears exactly once in the stream.
- For each item that is modified in a DynamoDB table, the stream records appear in the same sequence as the actual modifications to the item.

DynamoDB Streams writes stream records in near-real time so that you can build applications that consume these streams and take action based on the contents.

### Endpoints for DynamoDB Streams

AWS maintains separate endpoints for DynamoDB and DynamoDB Streams. To work with database tables and indexes, your application must access a DynamoDB endpoint. To read and process DynamoDB Streams records, your application must access a DynamoDB Streams endpoint in the same Region.

In the following examples, replace `{{account-id}}` and `{{region}}` with your AWS account ID and Region.

DynamoDB Streams offers the following types of endpoints:
- **IPv4-only endpoints**: Endpoints with the `streams.dynamodb.{{<region>}}.amazonaws.com` naming convention.
- **Dual-stack endpoints**: New endpoints that are compatible with both IPv4 and IPv6 and follows the `streams-dynamodb.{{<region>}}.api.aws` naming convention.
- **Account-based endpoints**: Endpoints that include your AWS account ID and follow the `{{<account-id>}}.streams-ddb.{{<region>}}.amazonaws.com` (IPv4) and `{{<account-id>}}.streams-ddb.{{<region>}}.api.aws` (dual-stack) naming conventions. FIPS variants use `streams-ddb-fips` in place of `streams-ddb`.

**Account-based endpoints**

AWS SDK versions that support account-based endpoints for DynamoDB Streams use them by default. This works in the same way as for DynamoDB. For the first SDK version that supports them, see [Support by AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/feature-account-endpoints.html#account-endpoints-sdk-compat) in the *AWS SDKs and Tools Reference Guide*.

The SDK takes the account ID from the stream ARN (`DescribeStream`, `GetShardIterator`), from the shard iterator (`GetRecords`), or from your credentials (for example, `ListStreams`). If no account ID is available, the SDK uses the regional endpoint.

The Middle East (UAE) and Middle East (Bahrain) Regions don't support account-based endpoints. The AWS SDK for Java 1.x continues to use regional endpoints for DynamoDB Streams.

If your network restricts outbound traffic by hostname, for example with a firewall or proxy, allow the account-based endpoints that your clients use, in addition to the regional endpoints listed above:

- IPv4: `*.streams-ddb.{{<region>}}.amazonaws.com`
- Dual-stack: `*.streams-ddb.{{<region>}}.api.aws`
- FIPS: `*.streams-ddb-fips.{{<region>}}.amazonaws.com`
- FIPS dual-stack: `*.streams-ddb-fips.{{<region>}}.api.aws`

To continue using regional endpoints, set the account ID endpoint mode to `disabled` in one of the following ways:

- Shared AWS `config` file: `account_id_endpoint_mode = disabled`
- Environment variable: `AWS_ACCOUNT_ID_ENDPOINT_MODE=disabled`
- JVM system property (Java and Kotlin only): `aws.accountIdEndpointMode=disabled`
- Client configuration. For example, with the AWS SDK for Java 2.x:

The shared `config` file, environment variable, and system property settings also apply to DynamoDB clients in the same process. To turn off account-based endpoints only for DynamoDB Streams, configure the DynamoDB Streams client. If you set the mode to `required`, then requests fail when no account ID is available or in Regions where account-based endpoints aren't available. For more information, see [Account-based endpoints](https://docs.aws.amazon.com/sdkref/latest/guide/feature-account-endpoints.html) in the *AWS SDKs and Tools Reference Guide*.

For a complete list of DynamoDB and DynamoDB Streams Regions and endpoints, see [Regions and endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *AWS General Reference*.

The AWS SDKs provide separate clients for DynamoDB and DynamoDB Streams. Depending on your requirements, your application can access a DynamoDB endpoint, a DynamoDB Streams endpoint, or both at the same time. To connect to both endpoints, your application must instantiate two clients—one for DynamoDB and one for DynamoDB Streams.

### Enabling a stream

You can enable a stream on a new table when you create it using the AWS CLI or one of the AWS SDKs. You can also enable or disable a stream on an existing table, or change the settings of a stream. DynamoDB Streams operates asynchronously, so there is no performance impact on a table if you enable a stream.

The easiest way to manage DynamoDB Streams is by using the AWS Management Console.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. On the DynamoDB console dashboard, choose **Tables** and select an existing table.

1. Choose the **Exports and streams** tab.

1. In the **DynamoDB stream details** section, choose **Turn on**.

1. On the **Turn on DynamoDB stream** page, choose the information that will be written to the stream whenever the data in the table is modified:
   - **Key attributes only** — Only the key attributes of the modified item.
   - **New image** — The entire item, as it appears after it was modified.
   - **Old image** — The entire item, as it appeared before it was modified.
   - **New and old images** — Both the new and the old images of the item.

   When the settings are as you want them, choose **Turn on stream**.

1. (Optional) To disable an existing stream, choose **Turn off** under **DynamoDB stream details**.

You can also use the `CreateTable` or `UpdateTable` API operations to enable or modify a stream. The `StreamSpecification` parameter determines how the stream is configured:
- `StreamEnabled` — Specifies whether a stream is enabled (`true`) or disabled (`false`) for the table.
- `StreamViewType` — Specifies the information that will be written to the stream whenever data in the table is modified:
  - `KEYS_ONLY` — Only the key attributes of the modified item.
  - `NEW_IMAGE` — The entire item, as it appears after it was modified.
  - `OLD_IMAGE` — The entire item, as it appeared before it was modified.
  - `NEW_AND_OLD_IMAGES` — Both the new and the old images of the item.

You can enable or disable a stream at any time. However, you receive a `ValidationException` if you try to enable a stream on a table that already has a stream. You also receive a `ValidationException` if you try to disable a stream on a table that doesn't have a stream.

When you set `StreamEnabled` to `true`, DynamoDB creates a new stream with a unique stream descriptor assigned to it. If you disable and then re-enable a stream on the table, a new stream is created with a different stream descriptor.

Every stream is uniquely identified by an Amazon Resource Name (ARN). The following is an example ARN for a stream on a DynamoDB table named `TestTable`.

```
arn:aws:dynamodb:us-west-2:111122223333:table/TestTable/stream/2015-05-11T21:21:33.291
```

To determine the latest stream descriptor for a table, issue a DynamoDB `DescribeTable` request and look for the `LatestStreamArn` element in the response.

> [!NOTE]
> It is not possible to edit a `StreamViewType` once a stream has been setup. If you need to make changes to a stream after it has been setup, you must disable the current stream and create a new one.

### Reading and processing a stream

To read and process a stream, your application must connect to a DynamoDB Streams endpoint and issue API requests.

A stream consists of *stream records*. Each stream record represents a single data modification in the DynamoDB table to which the stream belongs. Each stream record is assigned a sequence number, reflecting the order in which the record was published to the stream.

Stream records are organized into groups, or *shards*. Each shard acts as a container for multiple stream records, and contains information required for accessing and iterating through these records. The stream records within a shard are removed automatically after 24 hours.

Shards are ephemeral: They are created and deleted automatically, as needed. Any shard can also split into multiple new shards; this also occurs automatically. (It's also possible for a parent shard to have just one child shard.) A shard might split in response to high levels of write activity on its parent table, so that applications can process records from multiple shards in parallel.

If you disable a stream, any shards that are open will be closed. The data in the stream will continue to be readable for 24 hours.

Because shards have a lineage (parent and children), an application must always process a parent shard before it processes a child shard. This helps make sure that the stream records are also processed in the correct order. (If you use the DynamoDB Streams Kinesis Adapter, this is handled for you. Your application processes the shards and stream records in the correct order. It automatically handles new or expired shards, in addition to shards that split while the application is running. For more information, see [Using the DynamoDB Streams Kinesis adapter to process stream records](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html).)

Each open shard corresponds to exactly one table [Partitions and data distribution in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.Partitions.html): a given partition writes its stream records to a single dedicated shard, and no other partition writes to that shard. As DynamoDB adds partitions to a table to handle more data or throughput, it adds shards to match, so the stream scales alongside the table.

When you use AWS Lambda to consume a stream through an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html), Lambda processes each open shard with a single function instance and reads that shard's records in sequence-number order. Lambda also follows shard lineage for you, processing a parent shard before its child shards. By default, one function instance processes one shard; you can raise the `ParallelizationFactor` (up to 10) so that Lambda processes a single shard with multiple concurrent instances while still preserving the order of changes for each item.

DynamoDB Streams guarantees ordering at the level of an individual item—that is, across all modifications to the same primary key (the partition key, or the partition key and sort key)—not across an entire partition. Because an item collection that shares a partition key can span more than one partition, DynamoDB preserves the order of changes for each item rather than across a whole item collection.

The following diagram shows the relationship between a stream, shards in the stream, and stream records in the shards.

> [!NOTE]
> If you perform a `PutItem` or `UpdateItem` operation that does not change any data in an item, DynamoDB Streams does *not* write a stream record for that operation.

To access a stream and process the stream records within, you must do the following:
- Determine the unique ARN of the stream that you want to access.
- Determine which shards in the stream contain the stream records that you are interested in.
- Access the shards and retrieve the stream records that you want.

> [!NOTE]
> No more than two processes at most should be reading from the same stream's shard at the same time. Having more than two readers per shard can result in throttling.

The DynamoDB Streams API provides the following actions for use by application programs:
- [`ListStreams`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_ListStreams.html) — Returns a list of stream descriptors for the current account and endpoint. You can optionally request just the stream descriptors for a particular table name.
- [`DescribeStream`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_DescribeStream.html) — Returns information about a stream, including the current status of the stream, its Amazon Resource Name (ARN), the composition of its shards, and its corresponding DynamoDB table. You can optionally use the `ShardFilter` field to retrieve the existing child shard associated with the parent shard.
- [`GetShardIterator`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetShardIterator.html) — Returns a *shard iterator*, which describes a location within a shard. You can request that the iterator provide access to the oldest point, the newest point, or a particular point in the stream.
- [`GetRecords`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetRecords.html) — Returns the stream records from within a given shard. You must provide the shard iterator returned from a `GetShardIterator` request.

For complete descriptions of these API operations, including example requests and responses, see the [Amazon DynamoDB Streams API Reference](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Operations_Amazon_DynamoDB_Streams.html).

#### Shard discovery

Discover new shards in your DynamoDB stream with two powerful methods. As a Amazon DynamoDB Streams user, you have two effective ways to track and identify new shards:

**Polling the entire stream topology**

Use the `DescribeStream` API to regularly poll the stream. This returns all shards in the stream, including any new shards that have been created. By comparing results over time, you can detect newly added shards.

**Discovering child shards**

Use the `DescribeStream` API with the `ShardFilter` parameter to find a subset of shards. By specifying a parent shard in the request, DynamoDB Streams will return its immediate child shards. This approach is useful when you only need to track shard lineage without scanning the entire stream.

Applications consuming data from DynamoDB Streams can efficiently transition from reading a closed shard to its child shard using this `ShardFilter` parameter, avoiding repeated calls to the `DescribeStream` API to retrieve and traverse the shard map for all closed and open shards. This helps to quickly discover child shards after a parent shard has been closed, making your stream processing applications more responsive and cost-effective.

Both methods empower you to stay on top of your DynamoDB Streams' evolving structure, ensuring you never miss critical data updates or shard modifications.

#### Data retention limit for DynamoDB Streams

All data in DynamoDB Streams is subject to a 24-hour lifetime. You can retrieve and analyze the last 24 hours of activity for any given table. However, data that is older than 24 hours is susceptible to trimming (removal) at any moment.

If you disable a stream on a table, the data in the stream continues to be readable for 24 hours. After this time, the data expires and the stream records are automatically deleted. There is no mechanism for manually deleting an existing stream. You must wait until the retention limit expires (24 hours), and all the stream records will be deleted.

### Using the DynamoDB Streams Kinesis Adapter to read records from a timestamp

With timestamp-based stream processing, you can start reading DynamoDB Streams records from a specific point in time. This guide explains how to configure the feature with the DynamoDB Streams Kinesis Adapter and how it behaves in different scenarios.

#### Prerequisites

To read DynamoDB Streams records from a specific point in time, make sure that your application uses the following:
- DynamoDB Streams Kinesis Adapter version 2.5.0 or later.
- The same *AWS Identity and Access Management* (IAM) permissions required by an existing adapter application. This feature does not require additional API permissions.

For more information about adapter setup, see [Using the DynamoDB Streams Kinesis adapter to process stream records](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html).

#### Configure the starting timestamp

1. Create an `InitialPositionInStreamExtended` instance with the desired timestamp.

1. Pass it to `StreamsSchedulerFactory.createSingleStreamTracker`.

1. Add the returned `StreamTracker` to the `ConfigsBuilder` for your Kinesis Client Library (KCL) application.

The following Java example shows how to configure the starting timestamp:

The adapter initializes each new lease with `AT_TIMESTAMP` as the initial position. For each lease, it calls `GetShardIterator` with the specified timestamp to obtain an iterator. It then passes the iterator to `GetRecords`, which returns records beginning with the first record whose `ApproximateCreationDateTime` is at or after the specified timestamp.

#### Timestamp scenarios

##### The timestamp is older than the retained stream records

The application starts at the oldest record still available in each shard. It does not return an error. You cannot recover records that have gone past the DynamoDB Streams 24-hour retention window.

##### The timestamp is in the future

The adapter validates the timestamp during initialization. If the timestamp is in the future, the adapter rejects it without making any API calls, and processing cannot start. Use a timestamp at or before the current time. Allow for clock differences between the application host and the service when choosing a timestamp close to the current time.

#### Changing the timestamp or initial position with an existing lease table

Do not change the timestamp or switch between `AT_TIMESTAMP`, `TRIM_HORIZON`, and `LATEST` in a running application which has the state stored in the lease table. Shards that store sequence numbers as checkpoints in the lease table continue from those checkpoints. Shards that have not started can use the new configuration, or fail if it is incompatible with their existing leases. The application can therefore process different shards from different starting positions.

To apply either change safely, stop the existing application and choose one of these approaches:

1. **Delete the lease table and restart the application (recommended)**: Stop every worker, delete the existing lease table, update the configuration, and then restart the application.

1. **Use a new application name**: The adapter creates a new lease table and applies the new timestamp or initial position when the application starts. By default, KCL uses the application name as the name of the lease table unless explicitly overridden. The existing lease table remains available if you need to roll back.

#### Pricing

There is no additional charge for reading stream records from a timestamp beyond the standard `GetRecords` charges. For more information, see [DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/).

#### See also
- [Using the DynamoDB Streams Kinesis adapter to process stream records](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html)
- [Developing consumers using the Kinesis Client Library](https://docs.aws.amazon.com/streams/latest/dev/kcl.html)
- [DynamoDB Streams Kinesis Adapter on the GitHub website](https://github.com/awslabs/dynamodb-streams-kinesis-adapter)

### DynamoDB Streams and Apache Flink

You can consume Amazon DynamoDB Streams records with Apache Flink. With [Amazon Managed Service for Apache Flink](https://aws.amazon.com/managed-service-apache-flink/), you can transform and analyze streaming data in real time using Apache Flink. Apache Flink is an open-source stream processing framework for processing real-time data. The Amazon DynamoDB Streams connector for Apache Flink simplifies building and managing Apache Flink workloads and allows you to integrate applications with other AWS services.

Amazon Managed Service for Apache Flink helps you to quickly build end-to-end stream processing applications for log analytics, clickstream analytics, Internet of Things (IoT), ad tech, gaming, and more. The four most common use cases are streaming extract-transform-load (ETL), event driven applications, responsive real-time analytics, and interactive querying of data streams. For more information on writing to Apache Flink from Amazon DynamoDB Streams, see [Amazon DynamoDB Streams Connector](https://nightlies.apache.org/flink/flink-docs-master/docs/connectors/datastream/dynamodb/).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Timestamp.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Timestamp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Using the DynamoDB Streams Kinesis Adapter to read records from a timestamp" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/StreamsApacheFlink.xml.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/StreamsApacheFlink.xml.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DynamoDB Streams and Apache Flink" (decision 2026-12-02).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only). The Java client configuration example of the account-based endpoints and the Java example of the timestamp section were removed.
- Caution: the DynamoDB Streams Kinesis Adapter version differs between the pages of this skill: the Maven and Gradle dependency of streams-kcladapter-walkthrough-completeprogram.md uses `dynamodb-streams-kinesis-adapter` 2.1.0, streams-migrating-kcl.md says that KCL 3.5.x\+ is supported with adapter version 2.4.x\+, and the timestamp section of streams.md requires adapter version 2.5.0 or later; use the adapter version that matches the KCL version and the feature that you need.
- Omitted: the images and the videos (image links) of the source page; the text that introduces them is kept.
- Omitted: the "Topics" link list of the source page; the category README lists the pages.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [working-with-streams](./README.md)
- [streamsmain](./streamsmain.md)
- [time-to-live-ttl-streams](./time-to-live-ttl-streams.md)
- [tagging-streams](./tagging-streams.md)
- [streams-kcladapter](./streams-kcladapter.md)
- [streams-lambda](./streams-lambda.md)
