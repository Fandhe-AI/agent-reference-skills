---
source: https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-parameters.html
---

# All Amazon MSK event source configuration parameters in Lambda

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html

```bash
aws lambda create-event-source-mapping \
  --event-source-arn arn:aws:kafka:us-east-1:111122223333:cluster/my-cluster/fc2f5bdf-fd1b-45ad-85dd-15b4a5a6247e-2 \
  --topics AWSKafkaTopic \
  --starting-position LATEST \
  --function-name my-kafka-function
```

## Options / Props

### All Amazon MSK event source configuration parameters in Lambda

All Lambda event source types share the same [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) and [UpdateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateEventSourceMapping.html) API operations. However, only some of the parameters apply to Amazon MSK, as shown in the following table.

| Parameter | Required | Default | Notes |
| --- | --- | --- | --- |
| AmazonManagedKafkaEventSourceConfig | N | Contains the ConsumerGroupId field, which defaults to a unique value. | Can set only on Create |
| BatchSize | N | 100 | Maximum: 10,000 |
| DestinationConfig | N | N/A | [Capturing discarded batches for Amazon MSK and self-managed Apache Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure.html) |
| Enabled | N | True |  |
| BisectBatchOnFunctionError | N | False | [Configuring error handling controls for Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) |
| FunctionResponseTypes | N | N/A | [Configuring error handling controls for Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) |
| MaximumRecordAgeInSeconds | N | -1 (infinite) | [Configuring error handling controls for Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) |
| MaximumRetryAttempts | N | -1 (infinite) | [Configuring error handling controls for Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) |
| EventSourceArn | Y | N/A | Can set only on Create |
| FilterCriteria | N | N/A | [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) |
| FunctionName | Y | N/A |  |
| KMSKeyArn | N | N/A | [Encryption of filter criteria](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filter-criteria-encryption) |
| MaximumBatchingWindowInSeconds | N | 500 ms | [Batching behavior](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-batching) |
| ProvisionedPollerConfig | N | `MinimumPollers`: default value of 1 if not specified<br />`MaximumPollers`: default value of 200 if not specified<br />`PollerGroupName`: N/A | [Provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/kafka-scaling-modes.html#kafka-provisioned-mode) |
| SourceAccessConfigurations | N | No credentials | SASL/SCRAM or CLIENT\_CERTIFICATE\_TLS\_AUTH (MutualTLS) authentication credentials for your event source |
| StartingPosition | Y | N/A | AT\_TIMESTAMP, TRIM\_HORIZON, or LATEST<br />Can set only on Create |
| StartingPositionTimestamp | N | N/A | Required if StartingPosition is set to AT\_TIMESTAMP |
| Tags | N | N/A | [Using tags on event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/tags-esm.html) |
| Topics | Y | N/A | Kafka topic name<br />Can set only on Create |

> [!NOTE]
> When you specify a `PollerGroupName`, multiple ESMs within the same Amazon VPC can share Event Poller Unit (EPU) capacity. You can use this option to optimize Provisioned mode costs for your ESMs. Requirements for ESM grouping:
> ESMs must be within the same Amazon VPC
> Maximum of 100 ESMs per poller group
> Aggregate maximum pollers across all ESMs in a group cannot exceed 2000
> You can update the `PollerGroupName` to move an ESM to a different group, or remove an ESM from a group by setting `PollerGroupName` to an empty string ("").

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-parameters.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-parameters.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the parameter name is `ProvisionedPollerConfig` (the page wrote `ProvisionedPollersConfig`).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html (retrieved 2026-12-02): the source page has no code, so the CLI command that creates an Amazon MSK event source mapping is shown here, because it sets parameters of the table on this page (`--event-source-arn`, `--topics`, `--starting-position`, `--function-name`).

## Related

- [integrating-other-services](./README.md)
