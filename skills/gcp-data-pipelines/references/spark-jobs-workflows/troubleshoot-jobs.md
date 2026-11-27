---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/troubleshoot-jobs
---

# Troubleshoot jobs

Common Managed Service for Apache Spark job error messages with remedies, plus job monitoring and debugging with the gcloud CLI, the REST API and the Google Cloud console.

## Signature / Usage

### Examine a job's status

```bash
gcloud dataproc jobs describe job-id \
    --region=region
```

### Logging filter for a YARN application's last known state

Use when diagnosing `Task not found`:

```text
resource.type="cloud_dataproc_cluster"
resource.labels.cluster_name="CLUSTER_NAME"
resource.labels.cluster_uuid="CLUSTER_UUID"
"YARN_APPLICATION_ID State change from"
```

You can also run `gcloud dataproc jobs describe job-id --region=REGION` and check `yarnApplications: > STATE` in the output.

### Determine who submitted a job

The `submittedBy` field of the job details shows the submitter:

```text
...
placement:
  clusterName: cluster-name
  clusterUuid: cluster-uuid
reference:
  jobId: job-uuid
  projectId: project
status:
  state: DONE
  stateStartTime: '2018-11-01T00:53:37.599Z'
statusHistory:
- state: PENDING
  stateStartTime: '2018-11-01T00:33:41.387Z'
- state: SETUP_DONE
  stateStartTime: '2018-11-01T00:33:41.765Z'
- details: Agent reported job success
  state: RUNNING
  stateStartTime: '2018-11-01T00:33:42.146Z'
submittedBy: user@domain
```

## Notes

- `Task was not acquired`: the agent on the master node was unable to acquire the task from the control plane. This often happens due to out-of-memory (OOM) or network issues. If the job ran successfully before and network configuration settings are unchanged, OOM is the most likely cause, often from many concurrently running jobs or drivers that consume significant memory (for example jobs that load large datasets into memory).
- `No agent on master node(s) found to be active`: the agent on the master node is not active and cannot accept new jobs, often due to OOM, network issues or an unhealthy master node VM. Try restarting the job; connect with SSH to the master node and find what uses the most memory; if you can't sign in, check the serial port (console) logs; generate a diagnostic bundle, which contains the syslog and other data.
- `Task not found`: the cluster was deleted while a job was running. Use the audit logs to identify the principal that performed the delete operation; check with Logging (filter above) or `gcloud dataproc jobs describe` that the YARN application's last known state was `RUNNING`; if the principal is the service agent service account, check whether the cluster's auto-delete duration is less than the job duration. To avoid the error, use automation to make sure clusters are not deleted before all running jobs have completed.
- `No space left on device`: the service writes HDFS and scratch data to disk, and the cluster was created with insufficient disk space. Check the primary disk size on the **Configuration** tab of the **Cluster details** page; the recommended minimum is `1000 GB` for clusters using the `n1-standard-4` machine type and `2 TB` for `n1-standard-32`. If the disk is smaller, recreate the cluster with at least the recommended size; otherwise SSH to the master VM and run `df -h` to check disk utilization, and collect and check disk metrics.
- Monitoring and debugging: with gcloud, `gcloud dataproc jobs describe` shows a running job's status (driver output: see View job output); with REST, `jobs.get` returns `JobStatus.State`, `JobStatus.Substate`, `JobStatus.details` and `YarnApplication`; in Logging, select **Managed Service for Apache Spark Cluster**, **Cluster Name**, **Cluster UUID** in the Logs Explorer cluster selector, then select `google.dataproc.agent` logs; if a job fails, access the job logs in Logging.
- Seeing who submitted a job in the console will be added in a future release; use the `submittedBy` field of the job details for now.
- Formerly called Dataproc; the gcloud group stays `dataproc`, the Logging resource type is `cloud_dataproc_cluster`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/jobs/troubleshoot-jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [life-of-a-job.md](./life-of-a-job.md)
- [submit-job.md](./submit-job.md)
- [restartable-jobs.md](./restartable-jobs.md)
