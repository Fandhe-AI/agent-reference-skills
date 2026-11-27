---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/scaling-clusters
---

# Scaling Managed Service for Apache Spark Clusters

After creating a cluster you can increase or decrease the number of primary or secondary worker nodes (horizontal scaling) at any time, even while jobs run. You cannot change the machine type of an existing cluster (vertical scaling); create a new cluster with a supported machine type and migrate jobs. Instead of manual scaling, the source recommends enabling Autoscaling.

## Signature / Usage

### Scale with gcloud

New workers use the same machine type as existing workers (worker size such as vCPUs, memory or persistent disk cannot be changed when adding workers). You can scale primary workers, secondary (preemptible) workers, or both.

```text
gcloud dataproc clusters update cluster-name \
    --region=region \
    [--num-workers and/or --num-secondary-workers]=new-number-of-workers
```

Example: scale cluster "dataproc-1" to five primary workers.

```bash
gcloud dataproc clusters update dataproc-1 \
    --region=region \
    --num-workers=5
```

### Scale with the REST API

Use `clusters.patch`.

```text
PATCH /v1/projects/project-id/regions/us-central1/clusters/example-cluster?updateMask=config.worker_config.num_instances,config.secondary_worker_config.num_instances
```

```json
{
  "config": {
    "workerConfig": {
      "numInstances": 4
    },
    "secondaryWorkerConfig": {
      "numInstances": 2
    }
  },
  "labels": null
}
```

### Graceful decommissioning

When removing workers, pass `--graceful-decommission-timeout` to let running YARN applications finish before the worker is removed.

```text
gcloud dataproc clusters update cluster-name \
    --region=region \
    --graceful-decommission-timeout="timeout-value" \
    [--num-workers and/or --num-secondary-workers]=decreased-number-of-workers \
    ... other args ...
```

In REST, set `gracefulDecommissionTimeout` as a `clusters.patch` query parameter.

### Cancel a graceful decommissioning scaledown

Run `gcloud dataproc operations cancel` or the `operations.cancel` API request. Find the operation ID with `gcloud dataproc operations list` (or `operations.list`); verify with `gcloud dataproc operations describe` (or `operations.get`). If the cancel succeeds, the inner operation status is `CANCELLED`.

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/scaling-clusters (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- Single-node clusters cannot be scaled. Remove workers cautiously: if the new size cannot handle the workload, jobs may take long or stop responding.
- Avoid scaling primary workers: they run HDFS DataNodes, and HDFS NameNode race conditions during scaling can corrupt HDFS and leave decommissioning stuck indefinitely.
- `--graceful-decommission-timeout`: "0s" (the default; forceful, not graceful decommissioning) or a positive duration relative to the current time (for example, "3s"); a non-negative integer with a lower-case suffix "s", "m", "h" or "d" (seconds if omitted); maximum "1d". REST `gracefulDecommissionTimeout` (a `clusters.patch` query parameter): "0" (the default; forceful) or a duration in seconds (for example, "3s"); maximum 1 day.
- Graceful decommissioning requires Managed Service for Apache Spark v 1.2 or later. On clusters created with image versions 1.5.83+, 2.0.57+ and 2.1.5+, scale-down first removes inactive, unhealthy and idle nodes, then the nodes with the fewest running YARN application masters and running containers. Cancelling a graceful decommissioning scaledown needs image versions 2.0.57+ or 2.1.5+.
- Graceful decommissioning is disabled by default. A worker is not removed until running YARN applications finish. The secondary (preemptible) group keeps provisioning or deleting workers after a scaling operation is marked complete; if you get the error "Secondary worker group cannot be modified outside of Managed Service for Apache Spark ...", wait a few minutes and repeat. You can forcefully decommission preemptible workers at any time and gracefully decommission primary workers at any time.
- Cancelling a scaledown re-commissions `DECOMMISSIONING` workers to `ACTIVE` when the cancellation completes; label updates in that operation may not take effect. Cancellation is asynchronous and best effort, success is not guaranteed.
- Downscaling is destructive for work in progress: try it first in a disposable project or cluster.
- The source also shows Console steps (Edit on the Configuration tab, "Equivalent REST" link) and the sample gcloud command output with elisions; both are omitted.

## Related

- [autoscaling.md](./autoscaling.md)
- [secondary-vms.md](./secondary-vms.md)
- [enhanced-flexibility-mode.md](./enhanced-flexibility-mode.md)
- [supported-machine-types.md](./supported-machine-types.md)
