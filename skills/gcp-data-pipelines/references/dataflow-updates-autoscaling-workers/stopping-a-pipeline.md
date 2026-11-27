---
source: https://docs.cloud.google.com/dataflow/docs/guides/stopping-a-pipeline
---

# Stop a Dataflow pipeline

Stop a Dataflow job by cancelling it, draining it (streaming only) or force cancelling it, and archive completed jobs. Dataflow jobs can't be deleted; completed and archived jobs are deleted after a 30 day retention period. A cancelled job can't be restarted.

## Signature / Usage

### Stop a job with gcloud

List jobs (if `--region` is not set, jobs from all available regions are displayed):

```bash
gcloud dataflow jobs list
```

Drain a streaming job:

```bash
gcloud dataflow jobs drain JOB_ID
```

Cancel a batch or streaming job:

```bash
gcloud dataflow jobs cancel JOB_ID
```

Force cancel a batch or streaming job:

```bash
gcloud dataflow jobs cancel JOB_ID --force
```

### Stop a job with the REST API

Use `projects.locations.jobs.update` (recommended; `projects.jobs.update` only updates jobs running in `us-central1`) and pass the job state in `requestedState`: `JOB_STATE_CANCELLED` to cancel, `JOB_STATE_DRAINED` to drain. To force cancel, use `JOB_STATE_CANCELLED` with the label `"force_cancel_job": "true"`:

```json
{
  "requestedState": "JOB_STATE_CANCELLED",
  "labels": {
    "force_cancel_job": "true"
  }
}
```

### Detect job completion

Poll with `gcloud dataflow jobs list` (the output shows the job ID, name, status `STATE` and more), use an orchestrator such as Managed Service for Apache Airflow, or run the pipeline synchronously so tasks block until completion.

### Archive a completed job

Only completed jobs (states listed in Notes) can be archived; the job moves to an archived jobs list. The command asks for confirmation.

```bash
gcloud dataflow jobs archive JOB_ID --region=REGION_ID
```

REST (`projects.locations.jobs.update`):

```text
PUT https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID/?updateMask=job_metadata.user_display_properties.archived
```

Request body (use `"archived": "false"` to restore an archived job):

```json
{
  "job_metadata": {
    "userDisplayProperties": {
      "archived": "true"
    }
  }
}
```

```bash
curl -X PUT \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID/?updateMask=job_metadata.user_display_properties.archived"
```

## Notes

- Ways to stop a job:
  - Cancel — Applies to: Batch and streaming; Behavior: Stops processing immediately, including buffered data; in-flight data (already read, still being processed) might be lost; data already written to a sink might still be accessible; cleans up job resources (worker VMs, I/O connections).
  - Drain — Applies to: Streaming only; Behavior: Stops ingesting new data soon after the request (typically within a few minutes), keeps resources (workers) to finish buffered data, then shuts down resources. Not supported for batch.
  - Force cancel — Applies to: Batch and streaming; Behavior: Immediately stops processing and might leak VMs. Only for jobs stuck in regular cancelling; a regular cancel must be attempted at least 30 minutes before force canceling.
- States of jobs that can be archived:
  - `JOB_STATE_CANCELLED`
  - `JOB_STATE_DRAINED`
  - `JOB_STATE_DONE`
  - `JOB_STATE_FAILED`
  - `JOB_STATE_UPDATED`
- Before stopping a streaming pipeline, consider creating a Dataflow snapshot, which saves streaming pipeline state so a new job version can start without losing state. Consider running complex pipelines from a template.
- Draining: pipelines keep incurring the cost of associated resources until all processing and writing finishes; draining can take a long time with a lot of buffered data. A draining pipeline can be updated or cancelled. Draining does not fix a stuck pipeline (update it with code that fixes the problem; cancelling stuck jobs might lose data). A streaming pipeline with a Splittable DoFn must truncate the result before draining. Looping timers can make a drain slow or endless; Dataflow waits for processing-time timers instead of firing them immediately.
- Draining closes in-process windows immediately with partial results and fires all triggers (the watermark advances to infinity); a custom source gets `finalize()` called on the last checkpoint. Restarting a drained pipeline can fire the same window again, so repeated file names can overwrite data (example: hourly windowing drained at 12:34 PM and restarted immediately).
- Force cancel: leaked worker VMs don't contribute to job costs but might use quota, and can be deleted after the cancellation completes. Repeated use can accumulate leaked resources. For Dataflow Prime jobs the leaked VMs can't be seen or deleted; contact support if they cause problems.
- Cancel, drain and force cancel are irreversible and drain or cancel affect running production jobs; try them in a disposable project first.
- Terminated Dataflow jobs are purged after 30 days. Archived jobs are removed from the **Jobs** page list and deleted after the 30 day retention period.
- Dataflow streaming doesn't acknowledge messages until the service durably commits them.
- The source's drain and cancel examples omit `--region`. In the gcloud 593.0.0 help, `--region` of `gcloud dataflow jobs drain` / `cancel` is "Region ID of the jobs' regional endpoint. Defaults to 'us-central1'."; add `--region=REGION` for jobs in other regions.
- Source inconsistency: the archive request body writes the top-level key in snake case (`"job_metadata"`) next to the camel-case `userDisplayProperties`; the Dataflow v1b3 Discovery document names the `Job` field `jobMetadata` (type `JobMetadata`, whose `userDisplayProperties` is a string map, so `"archived": "true"` is a string). The body is kept as the source writes it. `requestedState` values `JOB_STATE_CANCELLED` / `JOB_STATE_DRAINED` and the `labels` string map match Discovery.
- The source also shows Console steps and PowerShell / Windows variants of the archive commands, which are omitted.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/stopping-a-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [updating-a-pipeline.md](./updating-a-pipeline.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/cancel
- Snapshots: https://docs.cloud.google.com/dataflow/docs/guides/using-snapshots
