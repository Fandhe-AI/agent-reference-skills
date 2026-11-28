---
source: https://docs.cloud.google.com/dataflow/docs/guides/updating-a-pipeline
---

# Update an existing Dataflow streaming pipeline

How to update a running Dataflow streaming job: an in-flight update of autoscaling options (Streaming Engine jobs only, no job ID change), or a replacement job that runs new pipeline code. Updating batch pipelines isn't supported. Dataflow runs a compatibility check between the running job and the replacement job, and a replacement job can be validated beforehand with `graph_validate_only`.

## Signature / Usage

### In-flight job option update (Streaming Engine streaming jobs)

Adapted (not in the official docs): removed the `--latency-tier=TIER \` line because `gcloud dataflow jobs update-options` in gcloud 593.0.0 has no `--latency-tier` flag (use the REST `latency_tier` field to update the latency tier).

```bash
gcloud dataflow jobs update-options \
  --region=REGION \
  --min-num-workers=MINIMUM_WORKERS \
  --max-num-workers=MAXIMUM_WORKERS \
  --worker-utilization-hint=TARGET_UTILIZATION \
  JOB_ID
```

REST, `projects.locations.jobs.update`. Request line:

```text
PUT https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID?updateMask=MASK
```

Request body (a `text` fence because the numeric placeholders are unquoted):

Adapted (not in the official docs): the body uses the Dataflow v1b3 Discovery field names (`runtimeUpdatableParams`, `minNumWorkers`, `maxNumWorkers`, `workerUtilizationHint`, `latencyTier`) instead of the source's snake_case keys (see Notes).

```text
{
  "runtimeUpdatableParams": {
    "minNumWorkers": MINIMUM_WORKERS,
    "maxNumWorkers": MAXIMUM_WORKERS,
    "workerUtilizationHint": TARGET_UTILIZATION,
    "latencyTier": TIER
  }
}
```

Example updating `minNumWorkers` (the source writes `min_num_workers`):

Adapted (not in the official docs): the `updateMask` path uses the Discovery field names (`runtimeUpdatableParams.minNumWorkers`) (see Notes).

```text
PUT https://dataflow.googleapis.com/v1b3/projects/my_project/locations/us-central1/jobs/job1?updateMask=runtimeUpdatableParams.minNumWorkers
```

Adapted (not in the official docs): the body uses the Discovery field names `runtimeUpdatableParams` and `minNumWorkers` (see Notes).

```json
{
  "runtimeUpdatableParams": {
    "minNumWorkers": 5
  }
}
```

A job must be in the running state to be eligible for in-flight updates. An error occurs if the job has not started or is already cancelled. After a replacement job is launched, wait for it to begin running before sending in-flight updates. After you submit an update request, wait for it to complete (see the job logs) before sending another update.

### Validate a replacement job (Flex Template, gcloud)

Adapted (not in the official docs): added the required `--template-file-gcs-location` and the `--region` and `--update` flags that the surrounding steps require; the source example `gcloud dataflow flex-template run JOB_NAME --additional-experiments=graph_validate_only` omits the required template location.

```bash
gcloud dataflow flex-template run JOB_NAME \
  --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION \
  --region=REGION \
  --update \
  --additional-experiments=graph_validate_only
```

Replace `JOB_NAME` with the name of the job that you want to update. Use `graph_validate_only` only to validate updates; do not use it when creating or launching pipelines. To perform the update, launch a replacement job without it.

Validation success: job state `JOB_STATE_DONE`, console **Job status** `Succeeded`, and the job log message:

```text
Workflow job: JOB_ID succeeded validation. Marking graph_validate_only job as Done.
```

Validation failure: job state `JOB_STATE_FAILED`, console **Job status** `Failed`, and a job log message describing the incompatibility.

### Launch a replacement job (REST, non-template jobs)

1. Fetch the job resource (`JOB_VIEW_DESCRIPTION` limits the response size; use `JOB_VIEW_ALL` for more detail):

```text
GET https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID?view=JOB_VIEW_DESCRIPTION
```

2. Create the replacement with `projects.locations.jobs.create`, using the fetched `job` resource as the body with `"replaceJobId": JOB_ID` (the same job ID), `"name": JOB_NAME` (the same job name), `"type": "JOB_TYPE_STREAMING"` and, when transform names changed, `transformNameMapping`.
3. Optional, send with curl (Linux, macOS, or Cloud Shell) after saving the request body to a JSON file:

```bash
curl -X POST -d "@FILE_PATH" -H "Content-Type: application/json" -H "Authorization: Bearer $(gcloud auth print-access-token)"  https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs
```

To find the job name or ID, run `gcloud dataflow jobs list`; example output:

```text
JOB_ID                                    NAME                        TYPE       CREATION_TIME        STATE    REGION
2020-12-28_12_01_09-yourdataflowjobid     ps-topic                    Streaming  2020-12-28 20:01:10  Running  us-central1
```

### Create a transform mapping

Needed when the replacement pipeline changes transform names. Pass the mapping as a flag value; escape the quotation marks for your shell (for example, wrap the value in single quotes in Bash). Python example:

```text
--transform_name_mapping={"CountWidgets/Parse":"CountWidgets/Scan/Parse"}
```

Deleting a transform entirely needs a null mapping:

```text
--transform_name_mapping={"CountWidgets/Parse":""}
```

Transform names are hierarchical (`CountWidgets/Parse`); if a composite transform is renamed, nested transforms are renamed too and their changed names must be mapped. In Go, names are package-qualified (for example `main.FormatResults`). A transform name is the name given when applying the transform, for example:

```text
      | 'FormatResults' >> beam.ParDo(MyDoFn())
```

## Notes

- In-flight updatable job options (Streaming Engine streaming jobs):
  - `min-num-workers`: Minimum number of Compute Engine instances.
  - `max-num-workers`: Maximum number of Compute Engine instances.
  - `worker-utilization-hint`: Target CPU utilization, in the range \[0.1, 0.9\].
  - `latency-tier`: Sets the backlog threshold. `low_latency` (default, less than 15 seconds), `medium_latency` (less than 2 minutes), `high_latency` (less than 10 minutes).
- REST `updateMask` values listed in the source (as Discovery field paths: `runtimeUpdatableParams.maxNumWorkers`, `runtimeUpdatableParams.minNumWorkers`, `runtimeUpdatableParams.workerUtilizationHint`):
  - `runtime_updatable_params.max_num_workers`
  - `runtime_updatable_params.min_num_workers`
  - `runtime_updatable_params.worker_utilization_hint`
- Replacement job options by SDK:
  - Java: `--update`; `--jobName` equal to the job being updated; `--region` equal to the job's region; `--transformNameMapping` if transform names changed; `--updateCompatibilityVersion` set to the Apache Beam SDK version of the original job when the replacement uses a later SDK version. Validation adds `--dataflowServiceOptions=graph_validate_only`.
  - Python: `--update`; `--job_name`; `--region`; `--transform_name_mapping`; `--update_compatibility_version` (same rule as Java; the source writes `--updateCompatibilityVersion`, see Notes). Validation adds `--dataflow_service_options=graph_validate_only`.
  - Go: `--update`; `--job_name`; `--region`; `--transform_name_mapping`. Validation adds `--dataflow_service_options=graph_validate_only`.
  - gcloud (Flex Template only): `--update`; `JOB_NAME` equal to the job being updated; `--region`; `--transform-name-mappings`. Validation adds `--additional-experiments=graph_validate_only`. Updating other jobs with gcloud isn't supported.
  - REST: `replaceJobId` set to the job ID being replaced; `transformNameMapping`. Validation: `additionalExperiments` containing `graph_validate_only` in `FlexTemplateRuntimeEnvironment` or `RuntimeEnvironment`.
- Compatibility check failures:
  - Graph change without mapping: Renamed or removed steps need a transform mapping so state can be matched.
  - Side inputs changed: Adding or removing side inputs on a transform fails the check.
  - Coder changed: Buffered records may not serialize; do not make backwards-incompatible `Coder` changes.
  - Stateful operation removed: Side-input transforms, I/O reads, keyed-state transforms and window merging; removing one from a fused step fails the check.
  - Stateful `DoFn` variables changed: May cause the pipeline to fail.
  - Different geographic zone: The replacement job must run in the same zone as the prior job.
- Schema evolution during an update:
  - Allowed: adding one or more fields, including nested fields; making a required (non-nullable) field optional (nullable).
  - Not permitted: removing fields, changing field names, changing field types.
- Updating batch pipelines isn't supported. Replacing a job keeps the job name but assigns a new Job ID, and might cause downtime while the existing job stops, the compatibility check runs and the new job starts.
- The replacement job preserves intermediate state data (not in-memory caches), buffered / in-flight records, and in-flight job option updates applied to the prior job. Convert caches to state or side inputs to preserve them; streaming pipelines have size limits for `ValueState` and side inputs, so large caches might need external storage such as Memorystore or Bigtable.
- In-flight records are processed by the new pipeline's transforms; transforms added in the replacement might or might not affect buffered records. Change windowing only in small ways (for example the duration of fixed or sliding windows); major windowing or trigger changes can produce unpredictable output.
- If the pipeline contains Managed I/O connectors, Dataflow checks for connector updates and automatically uses the latest known-good version.
- Give every transform an explicit name; Dataflow warns by default if you don't, and the warning can be raised to an error.
- To see failed update attempt errors in a console or terminal you must use blocking execution (Java `pipeline.run().waitUntilFinish()`, Python `pipeline.run().wait_until_finish()`; Go: run without `--execute_async` / `--async`), run the replacement with `--update` (REST: `replaceJobId`), wait for the compatibility check to pass, then exit with `Ctrl+C`. If the job started successfully it also passed the compatibility check. If the check fails, the prior job keeps running and the replacement returns an error.
- Ways to pass additional data into an existing `ParDo`: fields in the `DoFn` subclass, variables referenced by an anonymous `DoFn`, data computed in `DoFn.startBundle()`, or `ParDo.withSideInputs`.
- Corrected from the official docs: the request bodies use snake-case keys (`runtime_updatable_params`, `min_num_workers`, `max_num_workers`, `worker_utilization_hint`, `latency_tier`) and the example mask `updateMask=runtime_updatable_params.min_num_workers`, while the page's own prose says to put the values in the `runtimeUpdatableParams` field and the Dataflow v1b3 Discovery document names the `Job` field `runtimeUpdatableParams` with `minNumWorkers`, `maxNumWorkers`, `workerUtilizationHint` and `latencyTier` (`updateMask` is a `google-fieldmask`). The bodies and the example mask use the Discovery names; the source's mask list is kept in Options with the Discovery paths next to it.
- Source inconsistency: the page lists `latency_tier` values with underscores (`low_latency`, `medium_latency`, `high_latency`), while the Dataflow Discovery document describes `latencyTier` values as "low-latency", "medium-latency" or "high-latency"; the page text is kept as written. The `updateMask` list in the source does not include `runtime_updatable_params.latency_tier`.
- Adapted from the official docs: the source command `gcloud dataflow jobs update-options ... --latency-tier=TIER` is not available in gcloud 593.0.0; the source's `gcloud dataflow flex-template run JOB_NAME --additional-experiments=graph_validate_only` omitted the required `--template-file-gcs-location`.
- The REST replacement request body (`"transformNameMapping": { string: string, ... }`) and the `additionalExperiments : ["graph_validate_only"] ...` fragment in the source are not valid JSON and were left out. The source also shows Java and Go code fragments for transform naming, and Console steps, which are omitted.
- Updating classic template jobs and Flex Template jobs through REST is described in the Dataflow template pages (running-templates `#update`, configuring-flex-templates `#update`).
- Source: https://docs.cloud.google.com/dataflow/docs/guides/updating-a-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `--updateCompatibilityVersion` for Python too. In Apache Beam 2.60.0 the Python option is defined as `'--update_compatibility_version'` (https://raw.githubusercontent.com/apache/beam/v2.60.0/sdks/python/apache_beam/options/pipeline_options.py, retrieved 2026-11-28); the Java option is `updateCompatibilityVersion`.

## Related

- [stopping-a-pipeline.md](./stopping-a-pipeline.md)
- [horizontal-autoscaling.md](./horizontal-autoscaling.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/update-options
