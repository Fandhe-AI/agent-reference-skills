---
source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-esm-parameters.html
---

# All self-managed Apache Kafka event source configuration parameters in Lambda

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/polling-kafka-queue.html

```
MyKafkaQueueESM:
  Type: AWS::Lambda::EventSourceMapping
  Properties:
    FunctionName: !Ref MyFunction
    SelfManagedEventSource:
      Endpoints:
        KafkaBootstrapServers:
          - {{broker1.us-west-2.example.com:9092}}
          - {{broker2.us-west-2.example.com:9092}}
    Topics:
      - {{my-queue-topic}}
    BatchSize: 100
    SelfManagedKafkaEventSourceConfig:
      ConsumptionMode: Queue
    ProvisionedPollerConfig:
      MinimumPollers: 1
      MaximumPollers: 10
```

## Options / Props

### All self-managed Apache Kafka event source configuration parameters in Lambda

All Lambda event source types share the same [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) and [UpdateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateEventSourceMapping.html) API operations. However, only some of the parameters apply to self-managed Apache Kafka, as shown in the following table.

| Parameter | Required | Default | Notes |
| --- | --- | --- | --- |
| BatchSize | N | 100 | Maximum: 10,000 |
| SelfManagedKafkaEventSourceConfig.ConsumptionMode | N | Stream | `Stream` or `Queue`. Determines how Lambda consumes records from the topic. Can set only on Create. When `Queue`, `StartingPosition`, `StartingPositionTimestamp`, and `MaximumBatchingWindowInSeconds` do not apply. For details, see [Polling Kafka topics in Queue mode](https://docs.aws.amazon.com/lambda/latest/dg/polling-kafka-queue.html). |
| DestinationConfig | N | N/A | [Capturing discarded batches for Amazon MSK and self-managed Apache Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure.html) |
| Enabled | N | True |  |
| FilterCriteria | N | N/A | [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) |
| FunctionName | Y | N/A |  |
| KMSKeyArn | N | N/A | [Encryption of filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filter-criteria-encryption) |
| MaximumBatchingWindowInSeconds | N | 500 ms | [Batching behavior](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-batching)<br />Does not apply when `ConsumptionMode` is `Queue`. |
| ProvisionedPollerConfig | N | `MinimumPollers`: default value of 1 if not specified<br />`MaximumPollers`: default value of 200 if not specified<br />`PollerGroupName`: N/A | [Provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/kafka-scaling-modes.html#kafka-provisioned-mode) |
| SelfManagedEventSource | Y | N/A | List of Kafka Brokers. Can set only on Create |
| SelfManagedKafkaEventSourceConfig | N | Contains the ConsumerGroupId field which defaults to a unique value. | Can set only on Create |
| SourceAccessConfigurations | N | No credentials | VPC information or authentication credentials for the cluster <br /> For SASL\_PLAIN, set to BASIC\_AUTH |
| StartingPosition | Y (Stream mode only) | N/A | AT\_TIMESTAMP, TRIM\_HORIZON, or LATEST<br />Can set only on Create<br />Does not apply when `ConsumptionMode` is `Queue`. |
| StartingPositionTimestamp | N | N/A | Required if StartingPosition is set to AT\_TIMESTAMP<br />Does not apply when `ConsumptionMode` is `Queue`. |
| Tags | N | N/A | [Using tags on event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/tags-esm.html) |
| Topics | Y | N/A | Topic name<br />Can set only on Create |

> [!NOTE]
> When you specify a `PollerGroupName`, multiple ESMs within the same Amazon VPC can share Event Poller Unit (EPU) capacity. You can use this option to optimize Provisioned mode costs for your ESMs. Requirements for ESM grouping:
> ESMs must be within the same Amazon VPC
> Maximum of 100 ESMs per poller group
> Aggregate maximum pollers across all ESMs in a group cannot exceed 2000
> You can update the `PollerGroupName` to move an ESM to a different group, or remove an ESM from a group by setting `PollerGroupName` to an empty string ("").

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-esm-parameters.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/kafka-esm-parameters.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the parameter name is `ProvisionedPollerConfig` (the page wrote `ProvisionedPollersConfig`).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/polling-kafka-queue.html (retrieved 2026-12-02): the source page has no code, so the CloudFormation snippet that sets `SelfManagedKafkaEventSourceConfig` / `ConsumptionMode` is shown here, because the table on this page lists the parameter `SelfManagedKafkaEventSourceConfig`.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [integrating-other-services](./README.md)
