---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html
---

# Using the DynamoDB Streams Kinesis adapter to process stream records

## Signature / Usage

Using the Amazon Kinesis Adapter is the recommended way to consume streams from Amazon DynamoDB. The DynamoDB Streams API is intentionally similar to that of Kinesis Data Streams. In both services, data streams are composed of shards, which are containers for stream records. Both services' APIs contain `ListStreams`, `DescribeStream`, `GetRecords`, and `GetShardIterator` operations. (Although these DynamoDB Streams actions are similar to their counterparts in Kinesis Data Streams, they are not 100 percent identical.)

As a DynamoDB Streams user, you can use the design patterns found within the KCL to process DynamoDB Streams shards and stream records. To do this, you use the DynamoDB Streams Kinesis Adapter. The Kinesis Adapter implements the Kinesis Data Streams interface so that the KCL can be used for consuming and processing records from DynamoDB Streams. For instructions on how to set up and install the DynamoDB Streams Kinesis Adapter, see the [GitHub repository](https://github.com/awslabs/dynamodb-streams-kinesis-adapter).

You can write applications for Kinesis Data Streams using the Kinesis Client Library (KCL). The KCL simplifies coding by providing useful abstractions above the low-level Kinesis Data Streams API. For more information about the KCL, see the [Developing consumers using the Kinesis client library](https://docs.aws.amazon.com/kinesis/latest/dev/developing-consumers-with-kcl.html) in the *Amazon Kinesis Data Streams Developer Guide*.

DynamoDB recommends using KCL version 3.5.x\+ with AWS SDK for Java v2.x. The current DynamoDB Streams Kinesis Adapter version 1.x with AWS SDK for Java v1.x will continue to be fully supported throughout its lifecycle as intended during the transitional period in alignment with [AWS SDKs and Tools maintenance policy](https://docs.aws.amazon.com/sdkref/latest/guide/maint-policy.html). KCL 3.x applications that use the AWS SDK for Java 2.x version 2.59.2 or later connect to DynamoDB Streams account-based endpoints by default. DynamoDB Streams Kinesis Adapter 1.x with AWS SDK for Java v1.x continues to use regional endpoints. For more information, see [Endpoints for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html#Streams.Endpoints).

> [!NOTE]
> Amazon Kinesis Client Library (KCL) versions 1.x and 2.x are outdated. KCL 1.x will reach end-of-support on January 30, 2026. We strongly recommend that you migrate your KCL applications using version 1.x to the latest KCL version before January 30, 2026. To find the latest KCL version, see the [Amazon Kinesis Client Library](https://github.com/awslabs/amazon-kinesis-client) page on GitHub. For information about the latest KCL versions, see [Use Kinesis Client Library](https://docs.aws.amazon.com/streams/latest/dev/kcl.html). For information about migrating from KCL 1.x to KCL 3.5.x\+, see [Migrating from KCL 1.x to KCL 3.5.x\+](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-migrating-kcl.html).

The following diagram shows how these libraries interact with one another.

With the DynamoDB Streams Kinesis Adapter in place, you can begin developing against the KCL interface, with the API calls seamlessly directed at the DynamoDB Streams endpoint.

When your application starts, it calls the KCL to instantiate a worker. You must provide the worker with configuration information for the application, such as the stream descriptor and AWS credentials, and the name of a record processor class that you provide. As it runs the code in the record processor, the worker performs the following tasks:
- Connects to the stream
- Enumerates the shards within the stream
- Checks and enumerates child shards of a closed parent shard within the stream
- Coordinates shard associations with other workers (if any)
- Instantiates a record processor for every shard it manages
- Pulls records from the stream
- Scales GetRecords API calling rate during high throughput (if catch-up mode is configured)
- Pushes the records to the corresponding record processor
- Checkpoints processed records
- Balances shard-worker associations when the worker instance count changes
- Balances shard-worker associations when shards are split

The KCL adapter supports catch-up mode, an automatic calling rate adjustment feature for handling temporary throughput increases. When stream processing lag exceeds a configurable threshold (default one minute), catch-up mode scales GetRecords API calling frequency by a configurable value (default 3x) to retrieve records faster, then returns to normal once the lag drops. This is valuable during high-throughput periods where DynamoDB write activity can overwhelm consumers using default polling rates. Catch-up mode can be enabled through the `catchupEnabled` configuration parameter (default false).

> [!NOTE]
> For a description of the KCL concepts listed here, see [Developing consumers using the Kinesis client library](https://docs.aws.amazon.com/kinesis/latest/dev/developing-consumers-with-kcl.html) in the *Amazon Kinesis Data Streams Developer Guide*.
>
> For more information on using streams with AWS Lambda see [DynamoDB Streams and AWS Lambda triggers](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html)

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.CompleteProgram.html

```xml
<dependency>
    <groupId>com.amazonaws</groupId>
    <artifactId>dynamodb-streams-kinesis-adapter</artifactId>
    <version>2.1.0</version>
</dependency>
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.CompleteProgram.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed Maven dependency adds the DynamoDB Streams Kinesis Adapter, which this page describes.
- Caution: the DynamoDB Streams Kinesis Adapter version differs between the pages of this skill: the Maven and Gradle dependency of streams-kcladapter-walkthrough-completeprogram.md uses `dynamodb-streams-kinesis-adapter` 2.1.0, streams-migrating-kcl.md says that KCL 3.5.x\+ is supported with adapter version 2.4.x\+, and the timestamp section of streams.md requires adapter version 2.5.0 or later; use the adapter version that matches the KCL version and the feature that you need.
- Corrected from the official docs: the source lists `GetShards` among the operations of both APIs; the DynamoDB Streams API has no `GetShards` operation (its operations are `ListStreams`, `DescribeStream`, `GetShardIterator` and `GetRecords`, see streams.md of this skill and https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Operations_Amazon_DynamoDB_Streams.html, retrieved 2026-12-02), so `GetRecords` is used.
- Source inconsistency: the table of the streamsmain.md page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.html) says that DynamoDB Streams "Supports KCL versions 1.X and 2.X"; the page streams-kcladapter.md of this skill (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.html, retrieved 2026-12-02) states that "DynamoDB recommends using KCL version 3.5.x\+ with AWS SDK for Java v2.x" and that "Amazon Kinesis Client Library (KCL) versions 1.x and 2.x are outdated", and streams-migrating-kcl.md describes the migration from KCL 1.x to KCL 3.5.x\+ with DynamoDB Streams Kinesis Adapter 2.4.x\+. Read this as: the table lists the KCL versions that the service can serve, while the KCL adapter page gives the recommended version.
- Caution: the source says that KCL 1.x "will reach end-of-support on January 30, 2026"; that date is earlier than the retrieval date of this page (2026-12-02), so check the current KCL support status before you start a new KCL 1.x application.
- Omitted: the images and the videos (image links) of the source page; the text that introduces them is kept.

## Related

- [working-with-streams](./README.md)
- [streams](./streams.md)
- [streams-migrating-kcl](./streams-migrating-kcl.md)
- [streams-kcladapter-walkthrough](./streams-kcladapter-walkthrough.md)
- [streams-kcladapter-walkthrough-completeprogram](./streams-kcladapter-walkthrough-completeprogram.md)
