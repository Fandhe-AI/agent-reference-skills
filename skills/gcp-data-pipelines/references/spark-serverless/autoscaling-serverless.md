---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/autoscaling-serverless
---

# Autoscaling for serverless Spark workloads

Autoscaling dynamically scales workload resources such as the number of executors. It is enabled by default and uses Spark dynamic resource allocation to decide whether, how and when to scale. Autoscaling version 2 (V2) adds features and improvements over default version 1 (V1).

## Signature / Usage

Autoscaling properties are set as Spark properties when you submit a batch workload. To enable V2, set `spark.dataproc.scaling.version=2`.

Properties example (pseudo-code with the source's `other args ...` elision; snippet taken from the Spark properties page, see Notes):

```text
gcloud dataproc batches submit spark \
    --properties=spark.checkpoint.compress=true,spark.driver.cores=8  \
    --region=REGION \
    other args ...
```

## Options / Props

### Autoscaling V1 vs V2

| Feature | Autoscaling V1 | Autoscaling V2 |
|---------|----------------|----------------|
| Node downscaling | Synchronous | Asynchronous |
| Node selection for downscaling | Random | Intelligent |
| Spark graceful decommissioning and shuffle migration | Not configurable | Configurable |

### Spark dynamic allocation properties

| Property | Description | Default |
|----------|-------------|---------|
| `spark.dataproc.scaling.version` | Autoscaling version, `1` or `2` | `1` |
| `spark.dynamicAllocation.enabled` | Use dynamic resource allocation. `false` disables autoscaling for the workload | `true` |
| `spark.dynamicAllocation.initialExecutors` | Initial executors. Minimum `2`; maximum `2000` | `2` |
| `spark.dynamicAllocation.minExecutors` | Minimum executors to scale down to. Minimum value `2` | `2` |
| `spark.dynamicAllocation.maxExecutors` | Maximum executors to scale up to. Maximum value `2000` | `1000` |
| `spark.dynamicAllocation.executorAllocationRatio` | Scale-up capability, `0` to `1`. `1.0` gives maximum scale-up and parallelism; `0.5` one-half the maximum | `0.3` |
| `spark.dynamicAllocation.diagnosis.enabled` | When `true`, logs diagnostic information (executor summary with idle count and idle time percentiles, active task distribution, shuffle data size, cached RDD size) if running executors exceed max-needed executors for `spark.dynamicAllocation.diagnosis.interval`. Log level: `spark.dynamicAllocation.diagnosis.logLevel` | `false` |
| `spark.dynamicAllocation.profile` | `performance` or `cost` applies a predefined set of configurations; user-defined properties override the profile defaults | `none` |
| `spark.dynamicAllocation.shuffleTracking.dynamicTimeout.enabled` | When `true`, the timeout for executors holding shuffle data is computed from the shuffle data size instead of the static `spark.dynamicAllocation.shuffleTracking.timeout` | `false` |
| `spark.reducer.fetchMigratedShuffle.enabled` | When `true`, refetches the shuffle output location from the driver after a fetch from an executor decommissioned by dynamic allocation fails. Available in Spark runtime versions `1.1.12` and later and `2.0.20` and later | `false` |
| `spark.scheduler.excludeShuffleSkewExecutors` | When `true`, avoids scheduling tasks on shuffle-skewed executors (large shuffle data or many completed map tasks) | `false` |

### Spark dynamic allocation metrics

| Metric | Description |
|--------|-------------|
| `maximum-needed` | Maximum executors needed under the current load to satisfy all running and pending tasks |
| `running` | Number of running executors executing tasks |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/autoscaling-serverless (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Runtime and workload differences for the executor counts: this page gives `spark.dynamicAllocation.initialExecutors` "Minimum value is `2`; maximum value is `2000`" (default `2`) and `spark.dynamicAllocation.minExecutors` "Minimum value is `2`" (default `2`) without a runtime condition. The runtime profile (interactive session template) console steps give per-runtime values: **Initial executors** default `5`, "Valid values range from `2` to `2000` for runtime versions `2.3` and earlier, or from `0` to `2000` for runtime version `3.0` and later"; **Minimum executors** "The default is `2` for runtime versions `2.3` and earlier, or `0` for runtime version `3.0` and later, with an upper limit of `2000`"; **Maximum executors** default `1000`, maximum `2000` (https://docs.cloud.google.com/managed-spark/docs/guides/create-serverless-sessions-templates, retrieved 2026-11-28). Batch workloads have no runtime-specific values in the sources; see [create-serverless-sessions-templates.md](./create-serverless-sessions-templates.md).
- Source inconsistency: the minimums and defaults of `initialExecutors` (minimum `2`, default `2`) and `minExecutors` (minimum `2`, default `2`) in the table above differ from the runtime profile values for `3.0` and later (minimum `0`; `minExecutors` default `0`; **Initial executors** default `5`). The table is kept as the source writes it.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/spark-properties-serverless (the source page has no code block).
- The borrowed block is kept verbatim as text: `other args ...` stands for the remaining arguments, and the gcloud 593.0.0 help for `gcloud dataproc batches submit spark` requires exactly one of `--class=MAIN_CLASS` or `--jar=MAIN_JAR` (see the complete SparkPi example in [spark-batch.md](./spark-batch.md)). Add `spark.dataproc.scaling.version=2` or other dynamic allocation properties to `--properties`.
- Profiles (`spark.dynamicAllocation.profile`): `performance` optimizes for minimum execution time with `spark.scheduler.excludeShuffleSkewExecutors`: `true`, `spark.dynamicAllocation.executorIdleTimeout`: `300s` and `spark.dynamicAllocation.initialExecutors`: `10`; `cost` optimizes for reduced resource consumption with `spark.dynamicAllocation.executorIdleTimeout`: `120s`, `spark.dynamicAllocation.cachedExecutorIdleTimeout`: `120s`, `spark.dynamicAllocation.shuffleTracking.dynamicTimeout.enabled`: `true` and `spark.dynamicAllocation.diagnosis.enabled`: `true`. Spark properties you set in addition override the profile's defaults for those properties.
- `FetchFailedException` caused by `ExecutorDeadException`: when dynamic allocation scales down an executor, its shuffle file is migrated to live executors, but a reducer task fetches shuffle output from the location the driver set when the task started, so it can keep trying a decommissioned executor. Solution: set `spark.reducer.fetchMigratedShuffle.enabled` to `true` when you run the batch workload; the reducer then refetches the shuffle output location from the driver after a fetch from a decommissioned executor fails.
- V2 details: asynchronous downscaling scales down without waiting for all nodes to finish shuffle migration, so slow long-tail nodes don't block upscaling; intelligent node selection considers factors such as the node's shuffle data size and idle time; graceful decommissioning and shuffle migration are configured with standard Spark properties.
- Formerly Dataproc Serverless; property names keep the `dataproc` prefix.

## Related

- [spark-properties-serverless.md](./spark-properties-serverless.md)
- [spark-batch.md](./spark-batch.md)
