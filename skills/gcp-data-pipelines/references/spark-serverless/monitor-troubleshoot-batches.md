---
source: https://docs.cloud.google.com/managed-spark/docs/guides/monitor-troubleshoot-batches
---

# Monitor and troubleshoot serverless Spark batches

Tools and files for monitoring and troubleshooting Managed Service for Apache Spark batch workloads: the console Job details page, the Spark UI, Cloud Logging, workload metrics, Cloud Monitoring, a Persistent History Server and autotuning.

## Signature / Usage

### Query batch logs in Logs Explorer

Logs are under the `Cloud Dataproc Batch` resource. Filter VM-specific logs:

```text
resource.type="cloud_dataproc_batch"
labels."dataproc.googleapis.com/resource_name"="VM_NAME_PREFIX-BATCH_UUID-VM_SUFFIX"
```

`VM_NAME_PREFIX` is `gdpic-rm` for runtime `3.0` and later, `gdpic-srvls-batch` for earlier runtimes. `BATCH_UUID` is the batch Job UUID on the Job details page. Output logs (`JOB_ID.driver.log`):

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Foutput"
```

All logs in the `spark` namespace:

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Fspark"
```

Spark standalone component logs:

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Fspark"
jsonPayload.component="COMPONENT"
```

Startup logs on a specified VM:

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Fstartup"
labels."dataproc.googleapis.com/resource_name"="VM_NAME_PREFIX-BATCH_UUID-VM_SUFFIX"
```

Agent logs from a specified worker VM:

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Fagent"
labels."dataproc.googleapis.com/resource_name"="VM_NAME_PREFIX-BATCHUUID-wWORKER#"
```

Autoscaler logs from a specified worker VM:

```text
resource.type="cloud_dataproc_batch"
resource.labels.location="REGION"
resource.labels.batch_id="BATCH_ID"
logName="projects/PROJECT_ID/logs/dataproc.googleapis.com%2Fautoscaler"
labels."dataproc.googleapis.com/resource_name"="VM_NAME_PREFIX-BATCHUUID-wWORKER#"
```

### Enable autotuning (API)

Include `RuntimeConfig.cohort` in a `batches.create` request. Autotuning is applied to the second and subsequent workloads submitted with the same cohort name (for example `TPCH-Query1` for a daily TPC-H query).

```text
...
runtimeConfig:
  cohort: TPCH-Query1
...
```

## Options / Props

### Console metrics (Job details Summary and Monitoring tabs)

| Metric | What it shows |
|--------|---------------|
| Ratio of JVM GC Time to Runtime | GC time to runtime per executor; high ratios can indicate memory leaks in tasks or inefficient data structures |
| Disk Bytes Spilled | Disk bytes spilled per executor; high values can indicate data skew; growth over time can indicate memory pressure or leaks |
| Bytes Read and Written | Large discrepancies can indicate replicated joins amplifying data on specific executors |
| Records Read and Written | Many records read with few written can indicate a bottleneck in processing logic; laggards can indicate resource contention or executor-specific inefficiencies |
| Ratio of Shuffle Write Time to Run Time | High values on some executors can indicate data skew or inefficient serialization; check stages and outlier tasks in the Spark UI |
| Stages Progression | Numbers of failed, waiting and running stages; many failed or waiting stages can indicate data skew |
| Batch Spark Executors | Required versus running executors; a large difference can indicate autoscaling issues |
| Memory Used | Percentage of VM memory in use; high master percentage can mean driver memory pressure, high on other nodes can mean executors running out of memory |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/guides/monitor-troubleshoot-batches (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Runtime `3.0` and later: driver logs are streamed only to Cloud Logging, not to Cloud Storage staging buckets, so the console **Output** tab shows no logs; use **Job logs** or Logs Explorer. Diagnostic tar collection with `dataproc.diagnostics.enabled` isn't supported; use the `dataproc.googleapis.com/output` and `dataproc.googleapis.com/spark` logs, the Spark UI, or Gemini Cloud Assist investigations.
- Runtime `4.0` doesn't support the Persistent History Server; use the Spark UI (https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0, retrieved 2026-12-24).
- The Spark UI permission text describes the service account that runs the workload. `3.0`+ runtimes run with End User Credentials by default, and with Service Account credentials use a user-specified custom service account, which needs Dataproc Serverless Node (`roles/dataproc.serverlessNode`) or, for backward compatibility, Dataproc Worker (https://docs.cloud.google.com/managed-spark/docs/concepts/iam-serverless and https://docs.cloud.google.com/managed-spark/docs/concepts/service-accounts-serverless, retrieved 2026-11-28); the Compute Engine default service account applies to pre-`3.0` runtimes.
- The Spark UI has no charge, is enabled by default and retains collected data for 90 days. It also covers interactive sessions. The "View in Spark UI" link is disabled when a required permission is missing, when the Spark UI isn't enabled, or if `spark.dataproc.appContext.enabled` is set to `false`.
- Log types: `dataproc.googleapis.com/output` holds batch workload output (file name `JOB_ID.driver.log`); `dataproc.googleapis.com/spark` aggregates Spark daemon and executor logs, with a `master`, `worker` or `executor` component label; `dataproc.googleapis.com/startup` holds startup logs, including initialization scripts; `dataproc.googleapis.com/agent` aggregates agent logs, each entry with a filename label; `dataproc.googleapis.com/autoscaler` aggregates autoscaler logs.
- Spark UI permissions: `dataproc.batches.sparkApplicationWrite` (data collection) must be granted to the service account that runs batch workloads; it is in the Dataproc Worker (`roles/dataproc.worker`) role, which the Compute Engine default service account has by default, and must be added to a custom service account (typically by granting the Worker role). `dataproc.batches.sparkApplicationRead` (Spark UI access in the console) must be granted to the user; it is in the Dataproc Viewer, Dataproc Editor and Dataproc Administrator roles, or a custom role.
- Metric charts populate after the workload completes. Batch metrics are prefixed `dataproc.googleapis.com/batch`; available Spark metrics are prefixed `custom.googleapis.com/`.
- A Persistent History Server (PHS) retains event logs in Cloud Storage after the workload's resources are deleted; the Spark UI page does not require a PHS cluster. Connect to the PHS through the Component Gateway.
- Autotuning is enabled per recurring batch via a cohort; the source also shows a Console toggle with Cohort ID. The source's gcloud example uses `gcloud dataproc batches submit COMMAND --cohort=COHORT`; it is left out because `--cohort` does not appear in the gcloud 593.0.0 help for `dataproc batches submit` (GA or beta). `RuntimeConfig.cohort` exists in the Dataproc v1 API (Discovery document).
- The source also shows Console and Logs Explorer steps, charts, dashboards and alert pointers.
- Formerly Dataproc Serverless; log resource and permission names keep `dataproc`.

## Related

- [spark-batch.md](./spark-batch.md)
- [autoscaling-serverless.md](./autoscaling-serverless.md)
- [service-accounts-serverless.md](./service-accounts-serverless.md)
