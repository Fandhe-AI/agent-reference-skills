---
source: https://docs.cloud.google.com/dataflow/docs/concepts/exactly-once
---

# Exactly-once processing in Dataflow

Dataflow supports exactly-once processing of records while keeping latency low. Batch pipelines always use exactly-once processing. Streaming pipelines use exactly-once processing by default, but can also use at-least-once processing (streaming modes). For every record arriving from a source or from a previous stage, the record is processed and not lost, and any results that stay within the pipeline are reflected at most once: records are processed at least once and results are committed exactly once.

## Signature / Usage

### Make a side-effect sink deterministic with `Reshuffle`

Non-determinism (for example the set of records in a window changing on retry) is addressed with the built-in `Reshuffle` transform: Dataflow writes the data durably at the shuffle so any non-deterministically generated elements are stable if operations are retried afterwards, and only one version of a `DoFn`'s output can pass the shuffle boundary. The pattern below ensures the side-effect operation always receives a deterministic record. This is Java pseudo-code from the source (the `<..>` type arguments are elided in the source).

```text
c.apply(Window.<..>into(FixedWindows.of(Duration.standardMinutes(1))))
 .apply(GroupByKey.<..>.create())
 .apply(new PrepareOutputData())
 .apply(Reshuffle.<..>of())
 .apply(WriteToSideEffect());
```

## Notes

- Exactly-once mechanisms:
  - Upstream backup: Sending worker retries shuffle RPCs until positively acknowledged, so every record is delivered at least once
  - Unique record IDs: Every message is tagged with a unique ID; each receiver keeps a catalog of seen IDs and drops duplicates; every step output is checkpointed so IDs are stable
  - Rolling Bloom filters (bucketed by time, chosen by system timestamp): Avoid a stable-storage lookup for every record; bound the data scanned at startup and avoid filter saturation
  - Garbage collection: Removes old record IDs using a garbage-collection watermark computed from the system timestamp; basis for the system lag metric in the monitoring interface
  - Checkpointing: Each transform output is checkpointed to stable storage with its unique ID before delivery to the next stage; consistent store prevents duplicates
- Late data: exactly-once ensures accuracy, not completeness. Late records might be dropped (for example in a windowed `Count`); configure the threshold for dropping late data and when to emit results in Apache Beam (Watermarks and late data).
- Side effects are not exactly-once, including writes to an external store unless the sink implements exactly-once itself. Dataflow does not guarantee each record goes through each transform exactly once; retries or worker failures can send a record through a transform multiple times, even simultaneously on multiple workers. A remote service call in a transform might be made more than once, and side effects can even lose data (for example reading a file and deleting it before the output is committed).
- Logging: log output shows processing happened, not that data was committed, so logs may show multiple processing of data that was committed once; logs might also be dropped through throttling or lost through logging service issues.
- A record arriving with a timestamp older than the garbage-collection watermark, whose IDs were already collected, is ignored; because the low watermark does not advance until deliveries are acknowledged, these late-arriving records are duplicates.
- Sources: deterministic sources such as Pub/Sub Lite or Kafka read by recorded offset. Non-deterministic sources must provide record IDs (a shuffle removes records with the same ID); Dataflow cannot assign IDs automatically. Custom `DoFn`s are not guaranteed to run once per record.
- Sinks: use the built-in Beam sinks, which are designed not to produce duplicates. For a custom sink make the function object idempotent; idempotency does not help when different logical record sets are sent on retry (for example a window firing with e0, e1, e2 and then again with e0, e1, e2, e3). Add the `RequiresStableInput` annotation to a `DoFn` so the Dataflow runner knows elements must be stable before execution.
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/exactly-once (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [streaming-with-cloud-pubsub.md](./streaming-with-cloud-pubsub.md)
- [write-to-bigquery.md](./write-to-bigquery.md)
- [streaming-engine.md](./streaming-engine.md)
