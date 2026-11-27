---
source: https://docs.cloud.google.com/dataflow/docs/concepts/beam-programming-model
---

# Apache Beam programming model for Dataflow

Dataflow is based on the open-source Apache Beam project. Apache Beam is a unified model for defining both batch and streaming pipelines: you build a program with an Apache Beam SDK that defines the pipeline, then execute it on a platform such as Dataflow.

## Signature / Usage

### Run a pipeline with Dataflow

1. Use the Apache Beam SDK to define and build the pipeline, or deploy a prebuilt pipeline by using a Dataflow template.
2. Use Dataflow to run the pipeline. Dataflow allocates a pool of VMs, deploys the code to the VMs, and orchestrates running the job.
3. Dataflow performs optimizations on the backend to run the pipeline efficiently and take advantage of parallelization.
4. While a job is running and after it completes, use Dataflow management capabilities to monitor progress and troubleshoot.

### Pipeline step example (WordCount, lowercase variant)

```python
counts = (
        lines
        | 'Split' >> (beam.ParDo(WordExtractingDoFn()).with_output_types(str))
        | 'lowercase' >> beam.Map(str.lower)
        | 'PairWithOne' >> beam.Map(lambda x: (x, 1))
        | 'GroupAndSum' >> beam.CombinePerKey(sum))
```

## Notes

- Basic concepts:
  - Pipeline: The entire series of computations that read input data, transform it, and write output data. Starts by constructing a `Pipeline` object. Each pipeline represents a single, repeatable job.
  - `PCollection`: A potentially distributed, multi-element dataset that acts as the pipeline's data. Can be bounded (fixed size, batch pipeline) or unbounded (must use a streaming pipeline).
  - Transform (`PTransform`): A processing operation that takes one or more `PCollection`s as input and produces one or more `PCollection`s as output.
  - `ParDo`: The core parallel processing operation; invokes a user-specified function (`DoFn`) on each element of the input `PCollection`. Elements are processed independently and possibly in parallel.
  - Pipeline I/O: I/O connectors (a source and a sink) read data into and write data out of the pipeline. You can also write a custom I/O connector.
  - Aggregation: Computing a value from multiple input elements; the primary pattern groups all elements with a common key and window, then combines each group with an associative and commutative operation.
  - User-defined functions (UDFs): User code that configures a transform (for `ParDo`, the operation per element; for `Combine`, how values are combined). A pipeline can contain UDFs in a language different from the runner's language, or in multiple languages.
  - Runner: Software that accepts a pipeline and executes it; most runners adapt to massively parallel big-data systems, others exist for local testing and debugging.
  - Source / Sink: A transform that reads from / writes to an external storage system.
  - `TextIO`: A `PTransform` for reading and writing text files. Supports files compressed with `gzip` and `bzip2` and JSON input. For Dataflow to parallelize input and output, source data must be delimited with a line feed. Supports general wildcard patterns anywhere in the path, but not recursive wildcards (`**`).
- Advanced concepts:
  - Event time: The time a data event occurs, determined by the timestamp on the element itself, as opposed to when it is processed.
  - Windowing: Divides an unbounded collection into finite windows by element timestamps, so grouping operations work on unbounded data. A windowing function assigns elements to an initial window and merges windows of grouped elements.
  - Watermarks: The system's notion of when all data in a certain window can be expected to have arrived; data is not guaranteed to arrive in time order.
  - Trigger: Determines when to emit aggregated results. For bounded data, after all input is processed; for unbounded data, when the watermark passes the end of the window.
- Apache Beam insulates you from low-level distributed processing details such as coordinating workers and sharding datasets; Dataflow fully manages them.
- Apache Beam provides connectors for Google Cloud services and third-party technologies such as Apache Kafka. The SDKs also provide built-in `PTransforms` (filter, 1-to-1 map, group by key, count, count per key).
- The source also shows pipeline and architecture diagrams and a video.
- Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/create-pipeline-python
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/beam-programming-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Apache Beam is a registered trademark of The Apache Software Foundation. Beam itself is documented upstream (https://beam.apache.org/documentation/programming-guide/).

## Related

- [overview.md](./overview.md)
- [create-pipeline-python.md](./create-pipeline-python.md)
- [pipeline-lifecycle.md](./pipeline-lifecycle.md)
