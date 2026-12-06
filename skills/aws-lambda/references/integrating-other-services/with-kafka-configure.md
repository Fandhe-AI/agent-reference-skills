---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-configure.html
---

# Configuring self-managed Apache Kafka event sources for Lambda

## Signature / Usage

To use a self-managed Apache Kafka cluster as an event source for your Lambda Event Function, you create an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) that connects the two resources. This page describes how to create an event source mapping for self-managed Apache Kafka.

This page assumes that you've already properly configured your Kafka cluster and the network it resides in. If you need to set up your cluster or network, see [Configuring your self-managed Apache Kafka cluster and network for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-cluster-network.html).

### Using a self-managed Apache Kafka cluster as an event source

When you add your Apache Kafka or Amazon MSK cluster as a trigger for your Lambda Event Function, the cluster is used as an [event source](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html).

Lambda reads event data from the Kafka topics that you specify as `Topics` in a [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) request, based on the [starting position](https://docs.aws.amazon.com/lambda/latest/dg/kafka-starting-positions.html) that you specify. After successful processing, your Kafka topic is committed to your Kafka cluster.

Lambda reads messages sequentially for each Kafka topic partition. A single Lambda payload can contain messages from multiple partitions. When more records are available, Lambda continues processing records in batches, based on the BatchSize value that you specify in a [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) request, until your function catches up with the topic.

After Lambda processes each batch, it commits the offsets of the messages in that batch. If your function returns an error for any of the messages in a batch, Lambda retries the whole batch of messages until processing succeeds or the messages expire. You can send records that fail all retry attempts to an on-failure destination for later processing.

> [!NOTE]
> While Lambda Event Functions typically have a maximum timeout limit of 30 minutes, on-demand Kafka event source mappings created before 30-minute timeouts were available support function timeouts of up to 14 minutes. Kafka event source mappings in [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/kafka-scaling-modes.html#kafka-provisioned-mode), and on-demand Kafka event source mappings created after that, support function timeouts of up to 30 minutes. To use a longer timeout with an existing on-demand event source mapping, turn on provisioned mode. For functions using Lambda Managed Instances, Kafka event source mappings support function timeouts of up to 90 minutes.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html

```json
{
   "eventSource": "SelfManagedKafka",
   "bootstrapServers":"b-2.demo-cluster-1.a1bcde.c1.kafka.us-east-1.amazonaws.com:9092,b-1.demo-cluster-1.a1bcde.c1.kafka.us-east-1.amazonaws.com:9092",
   "records":{
      "mytopic-0":[
         {
            "topic":"mytopic",
            "partition":0,
            "offset":15,
            "timestamp":1545084650987,
            "timestampType":"CREATE_TIME",
            "key":"abcDEFghiJKLmnoPQRstuVWXyz1234==",
            "value":"SGVsbG8sIHRoaXMgaXMgYSB0ZXN0Lg==",
            "headers":[
               {
                  "headerKey":[
                     104,
                     101,
                     97,
                     100,
                     101,
                     114,
                     86,
                     97,
                     108,
                     117,
                     101
                  ]
               }
            ]
         }
      ]
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-configure.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html (retrieved 2026-12-02): the source page has no code, so the example event that a self-managed Apache Kafka event source mapping passes to the function is shown here, because this page configures self-managed Apache Kafka event sources.
- Omitted: the **Topics** link list (page navigation).

## Related

- [integrating-other-services](./README.md)
