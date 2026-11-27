---
source: https://docs.cloud.google.com/dataflow/docs/guides/job-graph
---

# Dataflow job graph

The job graph is the graphical representation of a Dataflow job in the monitoring interface, with a job summary, a job log and per-step information. Open it from Dataflow > Jobs, select a job, then the Job graph tab. The default Graph view can be switched to a Table view (Job steps view) with the same information; use it when the job has many stages or when you want to sort steps, for example by wall time to find slow steps.

## Signature / Usage

### Composite transform invocation to avoid

Composite transforms invoked this way omit the expected nesting and might appear expanded in the monitoring interface; the pipeline might also generate warnings or errors about stable unique names at execution time. The recommended form is `result = input.apply(transform);`.

```java
result = transform.apply(input);
```

## Notes

- Information in each graph box:
  - Transform name: see "How the transform name is obtained" below
  - Status: Running: The step is running
  - Status: Queued: The step in a FlexRS job is queued
  - Status: Succeeded: The step finished successfully
  - Status: Stopped: The step stopped because the job stopped
  - Status: Unknown: The step failed to report status
  - Status: Failed: The step failed to complete
  - Data lag: Data watermark lag of the step
  - Wall time: Wall time of the step
  - Maximum operation latency: Maximum operation latency of the step
  - Stage count: The number of job stages that execute this step
- How the transform name is obtained:
  - Java — Name you assign: First argument of the `apply` method; Inferred name: Class name of a custom transform, or the name of the `DoFn` object of a core transform such as `ParDo`
  - Python — Name you assign: The transform's `label` argument; Inferred name: Class name of a custom transform, or the name of the `DoFn` object of a core transform such as `ParDo`
  - Go — Name you assign: The `Scope`; Inferred name: Struct name of a structural `DoFn`, or function name of a functional `DoFn`
- Source: https://docs.cloud.google.com/dataflow/docs/guides/job-graph (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Transform names appear in publicly-visible places (monitoring interface, log files, debugging tools). Do not use names that include personally identifiable information such as usernames or organization names.
- A composite transform step can be expanded with the Expand node arrow to view its sub-transforms.
- If Dataflow detects a bottleneck, the affected steps show an alert symbol; click the step to open the Step Info panel and see the cause (see the troubleshoot-bottlenecks page).
- The source's two example job graph tables (WordCount and the CountWords composite transform, in Java, Python and Go) are flattened into table cells in the Markdown twin and are omitted here.
- Related pages named in the source: job step information (step info panel), job stages (Execution details tab), troubleshooting your pipeline.

## Related

- [monitoring-overview.md](./monitoring-overview.md)
