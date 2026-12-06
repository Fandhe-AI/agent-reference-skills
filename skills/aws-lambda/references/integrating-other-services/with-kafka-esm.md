---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-esm.html
---

# Using Lambda with Apache Kafka

## Signature / Usage

Lambda supports [Apache Kafka](https://kafka.apache.org/) as an [event source](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). Apache Kafka is an open-source event streaming platform designed to handle high-throughput, real-time data pipelines and streaming applications. There are two main ways to use Lambda with Apache Kafka:
- [Using Lambda with Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html) – Amazon Managed Streaming for Apache Kafka (Amazon MSK) is a fully-managed service by AWS. Amazon MSK helps automate management of your Kafka infrastructure, including provisioning, patching, and scaling.
- [Using Lambda with self-managed Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html) – In AWS terminology, a self-managed cluster includes non-AWS hosted Kafka clusters. For example, you can still use Lambda with a Kafka cluster hosted with a non-AWS cloud provider such as [Confluent Cloud](https://www.confluent.io/confluent-cloud/) or [Redpanda](https://www.redpanda.com/).

When deciding between Amazon MSK and self-managed Apache Kafka, consider your operational needs and control requirements. Amazon MSK is a better choice if you want AWS to quickly help you manage a scalable, production-ready Kafka setup with minimal operational overhead. It simplifies security, monitoring, and high availability, helping you focus on application development rather than infrastructure management. On the other hand, self-managed Apache Kafka is better suited for use cases running on non-AWS hosted environments, including on-premises clusters.

### Apache Kafka polling and stream starting positions in Lambda

The [StartingPosition parameter](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html#lambda-CreateEventSourceMapping-request-StartingPosition) tells Lambda when to start reading messages from your Amazon MSK or self-managed Apache Kafka stream. There are three options to choose from:
- **Latest** – Lambda starts reading just after the most recent record in the Kafka topic.
- **Trim horizon** – Lambda starts reading from the last untrimmed record in the Kafka topic. This is also the oldest record in the topic.
- **At timestamp** – Lambda starts reading from a position defined by a timestamp, in Unix time seconds. Use the [StartingPositionTimestamp parameter](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html#lambda-CreateEventSourceMapping-request-StartingPositionTimestamp) to specify the timestamp.

Stream polling during an event source mapping create or update is eventually consistent:
- During event source mapping creation, it might take several minutes to start polling events from the stream.
- During event source mapping updates, it might take up to 90 seconds to stop and restart polling events from the stream.

This behavior means that if you specify `LATEST` as the starting position for the stream, the event source mapping could miss events during a create or update. To ensure that no events are missed, specify either `TRIM_HORIZON` or `AT_TIMESTAMP`.

### Customizable consumer group ID in Lambda

When setting up Amazon MSK or self-managed Apache Kafka as an event source, you can specify a [consumer group](https://developer.confluent.io/learn-more/kafka-on-the-go/consumer-groups/) ID. This consumer group ID is an existing identifier for the Kafka consumer group that you want your Lambda Event Function to join. You can use this feature to seamlessly migrate any ongoing Kafka record processing setups from other consumers to Lambda.

Kafka distributes messages across all consumers in a consumer group. If you specify a consumer group ID that has other active consumers, Lambda receives only a portion of the messages from the Kafka topic. If you want Lambda to handle all messages in the topic, turn off any other consumers in that consumer group.

Additionally, if you specify a consumer group ID, and Kafka finds a valid existing consumer group with the same ID, Lambda ignores the [StartingPosition](https://docs.aws.amazon.com/lambda/latest/dg/kafka-starting-positions.html) for your event source mapping. Instead, Lambda begins processing records according to the committed offset of the consumer group. If you specify a consumer group ID, and Kafka cannot find an existing consumer group, then Lambda configures your event source with the specified `StartingPosition`.

The consumer group ID that you specify must be unique among all your Kafka event sources. After creating a Kafka event source mapping with the consumer group ID specified, you cannot update this value.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html

```bash
aws lambda create-event-source-mapping \
  --event-source-arn arn:aws:kafka:us-east-1:111122223333:cluster/my-cluster/fc2f5bdf-fd1b-45ad-85dd-15b4a5a6247e-2 \
  --topics AWSKafkaTopic \
  --starting-position LATEST \
  --function-name my-kafka-function
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-esm.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-esm.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-starting-positions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/kafka-starting-positions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Apache Kafka polling and stream starting positions in Lambda" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-consumer-group-id.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/kafka-consumer-group-id.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Customizable consumer group ID in Lambda" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html (retrieved 2026-12-02): the source page has no code, so the CLI command that creates an Amazon MSK event source mapping with IAM authentication and `--starting-position LATEST` is shown here, because this page (with the merged starting position and consumer group ID sections) describes Kafka event source mappings.
- Omitted: the **Topics** link list (page navigation).

## Related

- [integrating-other-services](./README.md)
