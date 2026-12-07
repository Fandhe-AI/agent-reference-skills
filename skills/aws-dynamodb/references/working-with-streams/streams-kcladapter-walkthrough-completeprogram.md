---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.CompleteProgram.html
---

# Complete program: DynamoDB Streams Kinesis adapter

## Signature / Usage

The following is the complete Java program that performs the tasks described in [Walkthrough: DynamoDB Streams Kinesis adapter](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.html). When you run it, you should see output similar to the following.

```
Creating table KCL-Demo-src
Creating table KCL-Demo-dest
Table is active.
Creating worker for stream: arn:aws:dynamodb:us-west-2:111122223333:table/KCL-Demo-src/stream/2015-05-19T22:48:56.601
Starting worker...
Scan result is equal.
Done.
```

> [!IMPORTANT]
> To run this program, make sure that the client application has access to DynamoDB and Amazon CloudWatch using policies. For more information, see [Identity-based policies for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security_iam_service-with-iam.html#security_iam_service-with-iam-id-based-policies).

The source code consists of four `.java` files. To build this program, add the following dependency, which includes the Amazon Kinesis Client Library (KCL) 3.x and AWS SDK for Java v2 as transitive dependencies:

### Maven

```xml
<dependency>
    <groupId>com.amazonaws</groupId>
    <artifactId>dynamodb-streams-kinesis-adapter</artifactId>
    <version>2.1.0</version>
</dependency>
```

### Gradle

```
implementation 'com.amazonaws:dynamodb-streams-kinesis-adapter:2.1.0'
```

The source files are:
- `StreamsAdapterDemo.java`
- `StreamsRecordProcessor.java`
- `StreamsRecordProcessorFactory.java`
- `StreamsAdapterDemoHelper.java`

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.CompleteProgram.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.KCLAdapter.Walkthrough.CompleteProgram.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only). The four `.java` source files of the program (`StreamsAdapterDemo.java`, `StreamsRecordProcessor.java`, `StreamsRecordProcessorFactory.java`, `StreamsAdapterDemoHelper.java`) were removed; the output, the Maven dependency and the Gradle dependency are kept.
- Caution: the DynamoDB Streams Kinesis Adapter version differs between the pages of this skill: the Maven and Gradle dependency of streams-kcladapter-walkthrough-completeprogram.md uses `dynamodb-streams-kinesis-adapter` 2.1.0, streams-migrating-kcl.md says that KCL 3.5.x\+ is supported with adapter version 2.4.x\+, and the timestamp section of streams.md requires adapter version 2.5.0 or later; use the adapter version that matches the KCL version and the feature that you need.

## Related

- [working-with-streams](./README.md)
- [streams-kcladapter](./streams-kcladapter.md)
- [streams-migrating-kcl](./streams-migrating-kcl.md)
- [streams-kcladapter-walkthrough](./streams-kcladapter-walkthrough.md)
