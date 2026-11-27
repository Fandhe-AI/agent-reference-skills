---
source: https://docs.cloud.google.com/dataflow/docs/pipeline-lifecycle
---

# Dataflow pipeline lifecycle

Describes how an Apache Beam pipeline becomes a Dataflow job: the execution graph, error and exception handling, parallelization and distribution, fusion, and combine optimization.

## Signature / Usage

### Inspect fused stages with gcloud

Adapted (not in the official docs): added `--region=REGION` (Dataflow jobs are regional), which the source omitted.

```bash
gcloud dataflow jobs describe --full JOB_ID --region=REGION --format json
```

Replace `JOB_ID` with the ID of your Dataflow job. To extract the relevant bits, pipe the output to `jq`.

Adapted (not in the official docs): added `--region=REGION`, and removed the backslashes before `[` and `]` in the `jq` filter, which `jq` would read as invalid escapes.

```bash
gcloud dataflow jobs describe --full JOB_ID --region=REGION --format json | jq '.pipelineDescription.executionPipelineStage[] | {"stage_id": .id, "stage_name": .name, "fused_steps": .componentTransform }'
```

The fused stages are in the `ComponentTransform` array; see the `ExecutionStageSummary` object in the REST reference (`https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs`). Through the API, call `projects.locations.jobs.get` (`https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/get`).

## Notes

- Job response object by SDK:
  - Java — Object: `DataflowPipelineJob`; Field with the job ID: `jobId`
  - Python — Object: `DataflowPipelineResult`; Field with the job ID: `job_id`
  - Go — Object: `dataflowPipelineResult`; Field with the job ID: `jobID`
- Bundle retry behavior on errors:
  - Batch: Bundles that include a failing item are retried four times. The pipeline fails completely when a single bundle has failed four times.
  - Streaming: A bundle that includes a failing item is retried indefinitely, which might permanently stall the pipeline.
  - Startup worker errors (for example, failure to install packages on workers): Treated as transient: indefinite retries, which might permanently stall the pipeline.
- `Redistribute` methods (prevent fusion):
  - `Redistribute.arbitrarily`: Indicates the data is likely to be imbalanced. Dataflow chooses the best algorithm to redistribute the data.
  - `Redistribute.byKey`: Indicates that a `PCollection` of key-value pairs is likely imbalanced and should be redistributed by key. Dataflow typically co-locates all elements of a key on the same worker thread, but co-location is not guaranteed and elements are processed independently.
- Adapted from the official docs: `gcloud dataflow jobs describe --full JOB_ID --format json` gained `--region=REGION`; the `jq` filter `.pipelineDescription.executionPipelineStage\[\]` was written with backslash-escaped brackets in the source and is shown as `executionPipelineStage[]`.
- In the gcloud 593.0.0 help, `--region` of `gcloud dataflow jobs describe` is "Region ID of the job's regional endpoint. Defaults to 'us-central1'."
- During graph construction Apache Beam runs the pipeline entry-point code locally (Java and Go `main`, or the top level of a Python script), turning source, sink and transform calls into graph nodes. The same code declared in a `DoFn` method runs on Dataflow workers.
- Apache Beam validates that referenced resources (Cloud Storage buckets, BigQuery tables, Pub/Sub topics or subscriptions) exist and are accessible through API calls, so the user account that runs the pipeline needs connectivity and authorization to those APIs. The execution graph is translated to JSON and sent to the Dataflow service endpoint, which validates it; once validated it becomes a job. Graph construction also happens for local execution, but the graph is not translated to JSON or transmitted.
- The execution graph often differs from the order you specified because the service applies optimizations and fusions; steps without data dependencies can run in any order.
- Batch mode can show many individual failures before a job fails: with 100 bundles, several hundred individual failures can occur before one bundle reaches four failures.
- Parallelism has two dimensions: horizontal (across workers, managed with Horizontal Autoscaling) and vertical (across CPU cores and threads on each worker, managed with dynamic thread scaling and Vertical Autoscaling). Non-splittable data sources, high fan-out steps, key skew and downstream sink limits can constrain parallelism.
- Fusion avoids materializing every intermediate `PCollection`. With a `Redistribute` transform Dataflow usually prevents fusion of the steps before and after it and shuffles the data.
- Combine optimization: with `GroupByKey` or another aggregating transform, the service performs partial combining locally first. It is strongly recommended not to make this optimization by hand. For bounded data the service does as much local combining as possible; for unbounded data it favors lower latency and might not perform partial combining.
- In the Console, open the **Stage workflow** graph on the **Execution details** tab and click a fused stage to see **Component steps** in the **Stage info** pane.
- Source: https://docs.cloud.google.com/dataflow/docs/pipeline-lifecycle (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploying-a-pipeline.md](./deploying-a-pipeline.md)
- [beam-programming-model.md](./beam-programming-model.md)
- [overview.md](./overview.md)
