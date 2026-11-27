---
source: https://docs.cloud.google.com/dataflow/docs/concepts/streaming-with-cloud-pubsub
---

# Read from Pub/Sub in Dataflow

Best practices for reading from Pub/Sub in Dataflow. The Dataflow runner uses its own implementation of the Pub/Sub I/O connector (available for Java, Python and Go) that uses Google Cloud-internal APIs and services for low-latency watermarks, high watermark accuracy and efficient deduplication for exactly-once message processing. Apache Beam's reference implementation is for non-Dataflow runners.

## Signature / Usage

### Override the number of Pub/Sub shuffle keys

Set the `num_pubsub_keys` service option. `NUMBER_OF_KEYS` is rounded up to the next power of 2.

```text
--dataflowServiceOptions=num_pubsub_keys=NUMBER_OF_KEYS
```

```text
--dataflow_service_options=num_pubsub_keys=NUMBER_OF_KEYS
```

## Notes

- Deduplication and timestamps (SDK entry points):
  - Deduplicate by message attribute — Java: `withIdAttribute`; Python: `ReadFromPubSub`; Go: `ReadOptions`
  - Event timestamp from attribute — Java: `withTimestampAttribute`; Python: `ReadFromPubSub`; Go: `ReadOptions`
- Source parallelism (number of shuffle keys):
  - Streaming Engine: `(number of workers * threads per worker) / 2`, calculated dynamically; constrained to 128 to 65,536 keys, then rounded down to the nearest power of 2
  - Non-Streaming Engine: Lowest power of 2 greater than or equal to `(4 * maximum workers)`
- Tracking subscription permissions (when event timestamps are used), needed by the worker service account on the project that contains the tracking subscription, plus `pubsub.topics.attachSubscription` on the Pub/Sub topic:
  - `pubsub.subscriptions.create`
  - `pubsub.subscriptions.consume`
  - `pubsub.subscriptions.delete`
  - `pubsub.topics.attachSubscription` (on the topic)
- Unsupported or discouraged Pub/Sub features with Dataflow:
  - Exponential backoff retry policy: Does not work; create the subscription with the **Retry immediately** policy
  - Dead-letter topics: Do not use; implement the dead-letter pattern in the pipeline instead
  - Exactly-once delivery: Not recommended; reduces performance by limiting messages available for parallel processing
  - Message ordering: Not recommended; connector might not preserve ordering, Beam defines no strict processing order, and it can increase latency
  - Single message transforms (SMTs): Subscriptions feeding Dataflow should not use filtering SMTs (can interfere with autoscaling); topic SMTs that filter do not cause the issue
- Exactly-once: Dataflow acknowledges messages after they are processed by the first fused stage and side effects are written to persistent storage, and keeps extending the acknowledgment deadline while a batch is processed. In exactly-once streaming mode Dataflow deduplicates re-delivered messages; at-least-once streaming mode can significantly lower latency and cost but duplicates might be processed twice.
- By default deduplication uses the message ID. With an ID attribute, deduplication works as long as the publisher sets the attribute consistently during retries; messages must be published to Pub/Sub within 10 minutes of each other for deduplication.
- Subscriptions: do not share one subscription between pipelines (each gets part of the data nondeterministically, causing duplicates, watermark lag and inefficient autoscaling). If you specify a topic, the connector creates a temporary subscription unique per pipeline.
- Watermarks: by default the Pub/Sub message timestamp is used; with an event-timestamp attribute Dataflow creates a second subscription, the tracking subscription, to inspect event times in the backlog. Late messages stop the watermark advancing; see Eager watermark advancement in the Dataflow docs. A low-volume or idle Pub/Sub source delays the whole watermark. It is recommended to create a custom IAM role with just the tracking-subscription permissions.
- Pub/Sub Seek: not recommended in a running pipeline (can cause duplicates or dropped messages and invalidates watermark logic). Recommended workflow: create a snapshot of the subscription, create a new subscription for the topic (it inherits the snapshot), drain or cancel the current Dataflow job, resubmit the pipeline with the new subscription. Draining or cancelling a job is disruptive; try it in a disposable project first.
- You can set `num_pubsub_keys` when there is a bottleneck from insufficient Pub/Sub source parallelism or out-of-memory errors from excessive parallelism. The number of keys cannot be changed in a pipeline update; start a new job.
- Dead-letter topics fail in two ways with Dataflow: negative acknowledgments are sent for internal reasons (for example a worker shutting down), and messages are acknowledged after the first fused stage so later failures never reach the topic.
- Exponential backoff is triggered by a negative acknowledgment or expired deadline, but Dataflow does not send negative acknowledgments on pipeline code failure; it retries indefinitely while extending the deadline.
- The source also shows a Go service option flag (identical to Python) and links to dead-letter examples (e-commerce sample application, Pub/Sub to BigQuery template).
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/streaming-with-cloud-pubsub (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [exactly-once.md](./exactly-once.md)
- [streaming-engine.md](./streaming-engine.md)
- [write-to-bigquery.md](./write-to-bigquery.md)
