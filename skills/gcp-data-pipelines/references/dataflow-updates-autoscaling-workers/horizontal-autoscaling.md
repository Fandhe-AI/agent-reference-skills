---
source: https://docs.cloud.google.com/dataflow/docs/horizontal-autoscaling
---

# Dataflow Horizontal Autoscaling

Horizontal Autoscaling lets Dataflow choose the number of worker instances for a job, adding or removing workers based on average worker CPU utilization and pipeline parallelism (an estimate of the number of threads needed to process data most efficiently). It is supported in batch and streaming pipelines.

## Signature / Usage

### Enable for streaming jobs without Streaming Engine

Horizontal Autoscaling is enabled by default for streaming jobs that use Streaming Engine. Otherwise set these pipeline options when you start the pipeline. Python and Go:

```text
--autoscaling_algorithm=THROUGHPUT_BASED
--max_num_workers=MAX_WORKERS
```

Replace `MAX_WORKERS` with the maximum number of worker instances. Java:

```text
--autoscalingAlgorithm=THROUGHPUT_BASED
--maxNumWorkers=MAX_WORKERS
```

### Disable Horizontal Autoscaling

Python and Go (Java: `--autoscalingAlgorithm=NONE`); Dataflow then sets the number of workers based on `--num_workers` (Java: `--numWorkers`):

```text
--autoscaling_algorithm=NONE
```

## Notes

- Settings:
  - `--maxNumWorkers` (Java) / `--max_num_workers` (Python, Go): Upper bound on workers; batch default is `2,000`.
  - `--dataflow-service-options=min_num_workers`: Lower bound on workers (optional); with it set, autoscaling doesn't scale below that number.
  - `--autoscalingAlgorithm` / `--autoscaling_algorithm`: `THROUGHPUT_BASED` or `NONE`.
  - Latency tier: Streaming Engine streaming jobs can configure a backlog threshold.
  - `min-num-workers`, `max-num-workers`, `latency-tier`: Updatable on a running streaming job with an in-flight job update. The gcloud 593.0.0 help for `gcloud dataflow jobs update-options` lists `--min-num-workers` and `--max-num-workers` but no `--latency-tier` flag (see updating-a-pipeline.md).
- Custom source methods that improve autoscaling:
  - Java — Source type: Bounded; Method: `BoundedSource.getEstimatedSizeBytes` (initial worker count); `BoundedReader.getFractionConsumed` (read progress)
  - Java — Source type: Unbounded; Method: `UnboundedReader.getSplitBacklogBytes()` (backlog for the current split, aggregated across splits) or `getTotalBacklogBytes()` (global backlog; only the first split, ID '0', needs to provide it)
  - Python — Source type: Bounded; Method: `BoundedSource.estimate_size`; `RangeTracker.fraction_consumed`
  - Go — Source type: Bounded; Method: `RangeTracker.GetProgress()`
- Limitations:
  - Dataflow Prime jobs: Horizontal Autoscaling is deactivated during and up to 10 minutes after Vertical Autoscaling.
  - Pipelines not using Dataflow Shuffle: Might not scale down effectively because workers might hold shuffled data on local disks.
  - `PeriodicImpulse`: Supported with streaming autoscaling in Apache Beam SDK 2.60.0 and later; with an earlier SDK, workers don't scale down as expected.
- Batch autoscaling is enabled by default on all batch pipelines. Dataflow chooses the number of workers from the estimated total work in each stage (input size and current throughput), re-evaluates every 30 seconds, and the number of workers is sublinear to the amount of work.
- Dataflow maintains or decreases workers when: average worker CPU usage is lower than 5%; parallelism is limited by unparallelizable work (compressed files, I/O modules that don't split); or the degree of parallelism is fixed (for example writing to existing files in Cloud Storage).
- The source shows only flag text for the options (no complete code block); the blocks above are the source's flag blocks.
- Source: https://docs.cloud.google.com/dataflow/docs/horizontal-autoscaling (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [updating-a-pipeline.md](./updating-a-pipeline.md)
- [enable-dataflow-prime.md](./enable-dataflow-prime.md)
- Tune Horizontal Autoscaling: https://docs.cloud.google.com/dataflow/docs/guides/tune-horizontal-autoscaling
