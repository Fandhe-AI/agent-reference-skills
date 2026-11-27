---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/transformation-pushdown
---

# Transformation Pushdown

Transformation Pushdown is a setting that lets supported operations in a Cloud Data Fusion pipeline execute in BigQuery instead of Apache Spark, which can speed up pipelines with multiple complex `JOIN` operations or other supported transformations. Unsupported transformations and all preview transformations run in Spark. It is available in Cloud Data Fusion version 6.5.0 and later; some transformations need later versions.

## Signature / Usage

### How it works

1. Cloud Data Fusion loads input datasets into BigQuery by writing records into Cloud Storage and then executing a BigQuery load job.
2. `JOIN` operations and supported transformations run as BigQuery jobs using SQL statements.
3. If further processing is needed, records are exported from BigQuery to Spark. If **Attempt direct copy to BigQuery sinks** is enabled and the BigQuery Sink follows a stage executed in BigQuery, records are written directly to the destination table.

### Supported transformations

Transformation Pushdown is available in Cloud Data Fusion version 6.5.0 and later; some transformations are only supported in later versions.

- **`JOIN` operations** (6.5.0 and later): basic (on-keys) and advanced joins. Joins must have exactly two input stages. Joins configured to load one or more inputs into memory run in Spark, except when any input is already pushed down or the join is configured to run in SQL Engine ("Stages to force execution" option).
- **BigQuery Sink** (6.7.0 and later): when it follows a stage executed in BigQuery, the write runs directly in BigQuery. Requirements: the service account can create and update tables in the sink's dataset; the datasets used for pushdown and the sink are in the same location; the operation is `Insert` (the `Truncate Table` option is not supported), `Update` or `Upsert`. Without these, the sink uses the existing workflow and doesn't execute a direct copy.
- **`GROUP BY` aggregations** (6.7.0 and later): `Avg`, `Collect List` (null values are removed from the output array), `Collect Set` (null values are removed from the output array), `Concat`, `Concat Distinct`, `Count`, `Count Distinct`, `Count Nulls`, `Logical And`, `Logical Or`, `Max`, `Min`, `Standard Deviation`, `Sum`, `Sum of Squares`, `Corrected Sum of Squares`, `Variance`, `Shortest String`, `Longest String`. Conditional aggregations (a filter expression before aggregating) are not supported and run in Spark.
- **Deduplicate aggregations** (6.7.0 and later): no filter operation, `ANY` (a non-null value for the desired field), `MIN` (the minimum value for the specified field), `MAX` (the maximum value for the specified field). `FIRST` and `LAST` are not supported.
- **BigQuery Source Pushdown** (6.8.0 and later): when a BigQuery Source is followed by a stage compatible with pushdown, all compatible stages can run in BigQuery (see the Source inconsistency line in Notes); table partitioning and clustering properties are preserved. Requirements: the pushdown service account can read tables in the source's dataset; the source dataset and the pushdown dataset are in the same location.
- **Window aggregations** (6.9 and later): `Rank`, `Dense Rank`, `Percent Rank`, `N tile`, `Row Number`, `Median`, `Continuous Percentile`, `Lead`, `Lag`, `First`, `Last`, `Cumulative distribution`, `Accumulate`.
- **Wrangler Filter Pushdown** (6.9 and later): pushes `Precondition` filters to BigQuery; only supported with the SQL mode for **Preconditions** (also released in 6.9, ANSI-standard SQL). In that mode, **Directives** and **User Defined Directives** are disabled for the Wrangler plugin. SQL mode for preconditions is unsupported for Wrangler plugins with multiple inputs when pushdown is enabled; such a stage runs in Spark.

`GROUP BY` aggregations, window aggregations and Wrangler filters run in BigQuery (deduplicate aggregations: in the SQL engine) when they follow a stage that has already been pushed down, or when you configured them to run in SQL Engine.

### When to use

Network overhead can hurt overall execution time. Use pushdown when multiple supported operations run in sequence (no steps between the stages), or when the BigQuery speed gain outweighs the latency of moving data in and out.

### Adjust executor resources

Use the right number of cluster workers for a workload and adjust resource configurations in the stages where records are pushed to or pulled from BigQuery. Recommended: experiment with increasing executor CPU cores (up to the cores of the worker node) to optimize serialization and deserialization into and out of BigQuery. Executor memory can be set with a runtime argument (example from the configure-clusters page, which sets it to 4096 MB):

```text
"task.executor.system.resources.memory": 4096
```

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/transformation-pushdown (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- When you preview data, all transformations run in Spark, not BigQuery.
- Pushdown can use smaller Managed Service for Apache Spark (formerly Dataproc) clusters when joins are the heaviest operations. Autoscaling clusters improve parallelism.
- The BigQuery Storage Read API is supported from version 6.7.0 and speeds reads into Spark after BigQuery executes the transformations. It is disabled by default and can be enabled in execution environments with Scala 2.12 (including Managed Service for Apache Spark 2.0 and 1.5). It incurs additional charges (see the BigQuery pricing page). Because it reads in parallel, adjust executor sizes; reduce executor memory when heavy work runs in BigQuery.
- Large `JOIN` outputs (for example a cross-join-like operation) can be orders of magnitude larger than the inputs, so consider the cost of pulling them back into Spark.
- Skewed data can make a BigQuery job exceed resource limits and fail the `JOIN`; identify the skewed input in the Joiner plugin's **Skewed Input Stage** field.
- Related BigQuery SQL and BigQuery itself are covered by the gcp-bigquery skill.
- The source has no code block of its own. The borrowed runtime argument is the configure-clusters page's fix for executor memory pressure; this page recommends reducing executor memory when resource-intensive operations run in BigQuery.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/concepts/configure-clusters
- Source inconsistency: the BigQuery Source Pushdown section of the source says "When a BigQuery Source follows a stage that's compatible for pushdown", but a source stage reads the input and comes first in a pipeline; this page writes "is followed by" (the stage after the BigQuery Source). The other sections use "follows" for sinks and transformations ("When the BigQuery Sink follows a stage that has been ...") as written.

## Related

- [configure-clusters.md](./configure-clusters.md)
- [studio-overview.md](./studio-overview.md)
