---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/life-of-a-job
---

# Life of a Managed Service for Apache Spark job

The sequence of steps from submission through execution to completion of a job on a Managed Service for Apache Spark cluster, plus job throttling (concurrency) and where to look when debugging. The service receives job requests and hands them to the `dataproc agent` on the VM, which spawns the `driver` that runs your code (Hadoop jar, spark-submit, beeline, Pig applications).

## Signature / Usage

Inspect a job's state while it moves through the flow (snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/troubleshoot-jobs):

```bash
gcloud dataproc jobs describe job-id \
    --region=region
```

## Notes

- Key terms: Managed Service for Apache Spark receives job requests from the user and submits them to the `dataproc agent`; the `dataproc agent` runs on the VM, receives job requests from the service and spawns the `driver`; the `driver` runs customer-supplied code such as Hadoop jar, spark-submit, beeline and pig applications.
- Job flow, step 1: the user submits the job; `JobStatus.State` is marked `PENDING`.
- Step 2: the job waits to be acquired by the `dataproc` agent. If acquired, `JobStatus.State` is marked `RUNNING` (this means the agent acquired the job; if resources are insufficient, driver execution might be delayed, resulting in a `QUEUED` substate). If the job is not acquired due to agent failure, Compute Engine network failure or other cause, it is marked `ERROR`.
- Step 3: the agent verifies that the cluster's master node has sufficient resources to start the driver. If not, the job is delayed (throttled): `JobStatus.Substate` shows `QUEUED`, and `Job.JobStatus.details` gives the cause of the delay.
- Step 4: the agent starts the driver process. Typically one or more applications run in Apache Hadoop YARN, but YARN applications may not start until the driver finishes scanning Cloud Storage directories or other start-up job tasks.
- Step 5: the agent periodically sends updates on job progress, cluster metrics and the YARN applications associated with the job.
- Step 6: the YARN application(s) complete. The job is still reported `RUNNING` while the driver performs job completion tasks such as materializing collections.
- Step 7: the driver exits and the agent reports completion; the job is reported `DONE`.
- Job concurrency: set the maximum number of concurrent jobs with the `dataproc:dataproc.scheduler.max-concurrent-jobs` cluster property when you create a cluster. If it is not set, the upper limit is `max((masterMemoryMb - 3584) / masterMemoryMbPerJob, 5)`; `masterMemoryMb` is determined by the master VM's machine type, and `masterMemoryMbPerJob` is `1024` by default, configurable at cluster creation with the `dataproc:dataproc.scheduler.driver-size-mb` cluster property.
- An unhandled or uncaught failure in the Main thread can leave the driver in a zombie state (marked `RUNNING` without information about the cause).
- For job delays caused by excessive concurrency and other causes, see https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/troubleshoot-job-delays.
- Formerly called Dataproc; the gcloud group stays `dataproc` and the API stays `dataproc.googleapis.com`.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/troubleshoot-jobs
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/life-of-a-job (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [submit-job.md](./submit-job.md)
- [troubleshoot-jobs.md](./troubleshoot-jobs.md)
- [restartable-jobs.md](./restartable-jobs.md)
