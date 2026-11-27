---
source: https://docs.cloud.google.com/dataflow/docs/guides/read-from-kafka
---

# Read from Apache Kafka in Dataflow

How to read from Apache Kafka in Dataflow, with performance tips and best practices. For most use cases use the Managed I/O connector for Kafka. For more advanced performance tuning use the `KafkaIO` connector, available for Java or, through the multi-language pipelines framework, for Python and Go.

## Signature / Usage

### Read from a single topic with Managed I/O (Python)

Reads from a Kafka topic and writes message payloads to text files. When using Application Default Credentials with the Google Cloud Managed Service for Apache Kafka callback handler, `kafka-clients` version 3.7.0 or higher is required.

```python
import argparse

import apache_beam as beam

from apache_beam import window
from apache_beam.io.textio import WriteToText
from apache_beam.options.pipeline_options import PipelineOptions


def read_from_kafka() -> None:
    # Parse the pipeline options passed into the application. Example:
    #     --topic=$KAFKA_TOPIC --bootstrap_server=$BOOTSTRAP_SERVER
    #     --output=$CLOUD_STORAGE_BUCKET --streaming
    # For more information, see
    # https://beam.apache.org/documentation/programming-guide/#configuring-pipeline-options
    class MyOptions(PipelineOptions):
        @staticmethod
        def _add_argparse_args(parser: argparse.ArgumentParser) -> None:
            parser.add_argument("--topic")
            parser.add_argument("--bootstrap_server")
            parser.add_argument("--output")

    options = MyOptions()
    with beam.Pipeline(options=options) as pipeline:
        (
            pipeline
            # Read messages from an Apache Kafka topic.
            | beam.managed.Read(
                beam.managed.KAFKA,
                config={
                  "bootstrap_servers": options.bootstrap_server,
                  "topic": options.topic,
                  "data_format": "RAW",
                  "auto_offset_reset_config": "earliest",
                  # The max_read_time_seconds parameter is intended for testing.
                  # Avoid using this parameter in production.
                  "max_read_time_seconds": 5
                }
            )
            # Subdivide the output into fixed 5-second windows.
            | beam.WindowInto(window.FixedWindows(5))
            | WriteToText(
                file_path_prefix=options.output, file_name_suffix=".txt", num_shards=1
            )
        )
```

### Read from multiple topics with `KafkaIO` (Python)

Reads two topics and applies separate logic per topic. For more advanced cases, pass `KafkaSourceDescriptor` objects so the topic list can be updated (Java with the Portable Runner only).

```python
import argparse

import apache_beam as beam

from apache_beam.io.kafka import ReadFromKafka
from apache_beam.io.textio import WriteToText
from apache_beam.options.pipeline_options import PipelineOptions


def read_from_kafka() -> None:
    # Parse the pipeline options passed into the application. Example:
    #   --bootstrap_server=$BOOTSTRAP_SERVER --output=$STORAGE_BUCKET --streaming
    # For more information, see
    # https://beam.apache.org/documentation/programming-guide/#configuring-pipeline-options
    class MyOptions(PipelineOptions):
        @staticmethod
        def _add_argparse_args(parser: argparse.ArgumentParser) -> None:
            parser.add_argument('--bootstrap_server')
            parser.add_argument('--output')

    options = MyOptions()
    with beam.Pipeline(options=options) as pipeline:
        # Read from two Kafka topics.
        all_topics = pipeline | ReadFromKafka(consumer_config={
                "bootstrap.servers": options.bootstrap_server
            },
            topics=["topic1", "topic2"],
            with_metadata=True,
            max_num_records=10,
            start_read_time=0
        )

        # Filter messages from one topic into one branch of the pipeline.
        (all_topics
            | beam.Filter(lambda message: message.topic == 'topic1')
            | beam.Map(lambda message: message.value.decode('utf-8'))
            | "Write topic1" >> WriteToText(
                file_path_prefix=options.output + '/topic1/output',
                file_name_suffix='.txt',
                num_shards=1))

        # Filter messages from the other topic.
        (all_topics
            | beam.Filter(lambda message: message.topic == 'topic2')
            | beam.Map(lambda message: message.value.decode('utf-8'))
            | "Write topic2" >> WriteToText(
                file_path_prefix=options.output + '/topic2/output',
                file_name_suffix='.txt',
                num_shards=1))
```

### Reduce `KafkaIO` logging in production

```text
sdkHarnessLogLevelOverrides='{"org.apache.kafka.clients.consumer.internals.SubscriptionState":"WARN"}'.
```

### Kafka listener configuration for a public IP address space

Uses TLS for external clients (port 9093) and plaintext for inter-broker and internal clients (port 9092). Use DNS names in `advertised.listeners` that resolve to the same instance for both external and internal traffic; public IP addresses might fail to resolve for internal traffic.

```text
# Configure protocol map
listener.security.protocol.map=INTERNAL:PLAINTEXT,EXTERNAL:SSL

# Use plaintext for inter-broker communication
inter.broker.listener.name=INTERNAL

# Specify that Kafka listeners should bind to all local interfaces
listeners=INTERNAL://0.0.0.0:9092,EXTERNAL://0.0.0.0:9093

# Separately, specify externally visible address
advertised.listeners=INTERNAL://kafkabroker-n.mydomain.com:9092,EXTERNAL://kafkabroker-n.mydomain.com:9093
```

## Options / Props

### Redistribute options

| Option | Processing Mode | Apache Beam | Configuration |
|---|---|---|---|
| Redistribute input | Exactly-once | v2.60+ | `KafkaIO.Read.withRedistribute()` |
| Allow duplicates | At-least-once | v2.60+ | `KafkaIO.Read.withRedistribute().withAllowDuplicates()` |
| Offset deduplication | Exactly-once | v2.69+ | `KafkaIO.Read.withRedistribute().withOffsetDeduplication()` |

## Notes

- Kafka and connector tuning (suggested starting points; experiment for your workload):
  - `unboundedReaderMaxElements` — Default: 10,000; Guidance: Higher (for example 100,000) can enlarge bundles and improve aggregations but may increase latency. Not applicable to the Portable Runner (use the `sdf_checkpoint_after_output_bytes` service option); How to set: `setUnboundedReaderMaxElements`
  - `unboundedReaderMaxReadTimeMs` — Default: 10,000 msec; Guidance: Higher (for example 20,000) can increase bundle size; lower (for example 5000) can reduce latency or backlog. Not applicable to the Portable Runner (use the `sdf_checkpoint_after_duration` service option); How to set: `setUnboundedReaderMaxReadTimeMs`
  - `max.poll.records` — Default: 500; Guidance: Higher might perform better, especially with the Portable Runner; How to set: `withConsumerConfigUpdates`
  - `fetch.max.bytes` — Default: 1MB; Guidance: Higher might improve throughput, especially with the Portable Runner; recommended starting value 100MB; How to set: `withConsumerConfigUpdates`
  - `max.partition.fetch.bytes` — Default: 1MB; Guidance: Max data per partition per fetch; recommended starting value 100MB; How to set: `withConsumerConfigUpdates`
  - `consumerPollingTimeout` — Default: 2 seconds; Guidance: Raise if the consumer times out before reading records (cross-region or slow network); How to set: `withConsumerPollingTimeout`
- Parallelism is limited by `max_num_workers` and the number of Kafka partitions. Dataflow defaults to a fanout of 4 x `max_num_workers`, bounded by partitions (for example 100 vCPUs but 10 partitions gives maximum parallelism 10). Have at least 4 x `max_num_workers` partitions; with the Portable Runner, a starting point is partitions equal to twice the number of worker vCPUs.
- If you cannot add partitions, call `KafkaIO.Read.withRedistribute`, and strongly consider `withRedistributeNumKeys` (using `withRedistribute` alone can generate numerous keys, causing performance issues). `withOffsetDeduplication` minimizes the shuffle cost while keeping exactly-once processing; `withAllowDuplicates` permits duplicates.
- Two workers cannot read from the same partition, so a heavily loaded partition can still make the pipeline fall behind even with dynamic work balancing.
- Many low-volume topics: merge topics before ingestion, or read multiple topics in one pipeline (a single `KafkaIO` read step filtered by topic name, or multiple read steps for topics in different clusters). `KafkaSourceDescriptor` requires Java with the Portable Runner. Setting a new topic or cluster on a running job through transform mappings is only supported with the Portable Runner.
- Committing back to Kafka: by default `KafkaIO` does not commit offsets. Recommended: `enable.auto.commit=False` and `commitOffsetsInFinalize=True`; with `enable.auto.commit=True`, data can be lost if the pipeline is interrupted. Committed records in Dataflow might not be fully processed, so cancelling the pipeline can leave an offset committed without full processing.
- Watermarks: by default the current processing time assigns the output watermark and event time; call `withTimestampPolicyFactory` with a `TimestampPolicy` (Kafka log append time or message creation time) to change it.
- `KafkaIO` has two implementations (`ReadFromKafkaViaUnbounded` and `ReadFromKafkaViaSDF`); Dataflow chooses automatically, so avoid requesting one explicitly. With `withTopic` or `withTopics` the older implementation queries Kafka at pipeline construction time (the machine creating the pipeline needs permission to connect to Kafka); `withTopicPartitions` avoids this.
- In production use Flex Templates, and lower `KafkaIO` log verbosity with the `sdkHarnessLogLevelOverrides` setting shown above.
- Networking: Dataflow launches workers in the default VPC network; configure a network and subnetwork if needed, create firewall rules allowing worker machines to reach the Kafka brokers, and with VPC Service Controls place the Kafka cluster inside the perimeter or extend the perimeter to the authorized VPN or Cloud Interconnect. For Kafka outside Google Cloud, options are a shared RFC 1918 space (Dedicated Interconnect, IPsec VPN) or public IP addresses (public internet, direct peering, carrier peering); Dedicated Interconnect gives the most predictable performance but takes longer to set up. Make sure the subnetwork has enough IP addresses for scale-out and, for a separate network, a firewall rule enabling TCP traffic among all VMs in the project (the default network already has it).
- Also ensure `receive.buffer.bytes` is large enough for message sizes; if too small, logs might show consumers continuously re-created and seeking to a specific offset.
- The source also shows Java versions of both examples (Managed I/O and `KafkaIO` multi-topic); they were left out to stay within the size budget.
- Source inconsistency: the source's Python Managed I/O sample passes `"data_format": "RAW"`, while its Java Managed I/O sample (not reproduced here) uses `.put("format", "RAW")`; the Python block is kept as the source gives it.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/read-from-kafka (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [managed-io.md](./managed-io.md)
- [exactly-once.md](./exactly-once.md)
- [streaming-engine.md](./streaming-engine.md)
