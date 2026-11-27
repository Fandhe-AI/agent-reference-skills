---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/restartable-jobs
---

# Restartable jobs

By default jobs do not restart on failure. Optional settings let a job restart on failure, limited by a maximum number of retries per hour, a maximum number of total retries, or both. Restarts mitigate out-of-memory failures and unexpected Compute Engine VM reboots, and suit long-running and streaming jobs (for example Spark streaming jobs).

## Signature / Usage

Example: to allow up to 10 retries but no more than 5 in one hour, set `max-failures-total` to 10 and `max-failures-per-hour` to 5.

### gcloud

```text
gcloud dataproc jobs submit job type \
    --region=region \
    --max-failures-per-hour=number \
    --max-failures-total=number \
    ... other args
```

### REST API

Set the `Job.JobScheduling` `maxFailuresPerHour` and / or `maxFailuresTotal` fields in a `jobs.submit` request.

Adapted (not in the official docs): the request path follows the Discovery document (`v1/projects/{projectId}/regions/{region}/jobs:submit`, without the trailing `/`).

```text
POST /v1/projects/project-id/regions/us-central1/jobs:submit
```

Adapted (not in the official docs): removed the top-level `"projectId": "project-id",` line (`SubmitJobRequest` has only `job` and `requestId` in the Dataproc v1 Discovery document), replaced the truncated job ID `cea7ae0b....` with the placeholder `JOB_ID` and added the missing comma after `"maxFailuresPerHour": 5`.

```json
{
"job": {
"placement": {
  "clusterName": "example-cluster"
},
"reference": {
  "jobId": "JOB_ID"
},
"sparkJob": {
  "args": [
    "1000"
  ],
  "mainClass": "org.apache.spark.examples.SparkPi",
  "jarFileUris": [
    "file:///usr/lib/spark/examples/jars/spark-examples.jar"
  ]
},
"scheduling": {
  "maxFailuresPerHour": 5,
  "maxFailuresTotal": 10
}
}
}
```

## Notes

- Limits: `--max-failures-per-hour` / `maxFailuresPerHour` sets the maximum restarts per hour (max value 10 retries per hour); `--max-failures-total` / `maxFailuresTotal` sets the maximum total retries (max value 240 total retries). You can set either or both.
- Semantics: a job is reported successful if the driver terminates with code `0`. It is reported failed if the driver terminates with a non-zero code more than 4 times in 10 minutes, or terminates with a non-zero code and has exceeded the `max_failures_per_hour` or `max_failures_total` setting. It is restarted if the driver exits with a non-zero code, is not thrashing, and is within the `max_failures_per_hour` and `max_failures_total` settings.
- Design jobs to handle restarts gracefully; for example, if a job writes to a directory, accommodate the directory already existing when the job restarts.
- Apache Spark streaming jobs that checkpoint can be restarted after failure, but they do not report YARN status.
- The console exposes only **Max restarts per hour** (maximum 10 per hour), under **Job execution and properties** with **Spark on Compute Engine** selected; the max restarts total setting is not available in the console.
- Restartable job options are not supported in workflow template jobs (per https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows, retrieved 2026-11-28).
- Corrected from the official docs: the request line is `POST /v1/projects/project-id/regions/us-central1/jobs:submit/` (trailing `/`); the Discovery path is `v1/projects/{projectId}/regions/{region}/jobs:submit` on `https://dataproc.googleapis.com/`.
- Corrected from the official docs: the request body starts with `"projectId": "project-id",` (not a `SubmitJobRequest` field), sets `"jobId": "cea7ae0b...."` and has `"maxFailuresPerHour": 5` followed by `"maxFailuresTotal": 10` without a comma (invalid JSON). `JobReference.projectId` is a valid field but the source does not use it. The body keeps the source's indentation.
- The gcloud template is pseudo-code (`job type`, `... other args`); use a concrete job type such as `spark` or `pyspark`.
- Formerly called Dataproc; the gcloud group stays `dataproc`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/restartable-jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [submit-job.md](./submit-job.md)
- [life-of-a-job.md](./life-of-a-job.md)
- [use-workflows.md](./use-workflows.md)
