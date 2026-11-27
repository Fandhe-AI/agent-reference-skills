---
source: https://docs.cloud.google.com/managed-spark/docs/guides/start-stop
---

# Start and stop a cluster

After creating a cluster you can stop it and restart it later. Stopping an idle cluster avoids VM charges without deleting and recreating the cluster.

## Signature / Usage

### Stop a cluster

```bash
gcloud dataproc clusters stop CLUSTER_NAME \
    --region=REGION
```

### Start a cluster

```bash
gcloud dataproc clusters start CLUSTER_NAME \
    --region=REGION
```

REST: submit a `clusters.stop` or `clusters.start` request. Console: click STOP / START on the cluster details page.

## Notes

- The start and stop feature is available on clusters created with images released on or after 1.4.35-debian10/ubuntu18, 1.5.10-debian10/ubuntu18 and 2.0.0-RC6-debian10/ubuntu18. Clusters using flexible VMs cannot use it.
- You cannot stop clusters with secondary workers or clusters with local SSDs. While a cluster is stopped you cannot update it, submit jobs to it, or access notebooks running on it through Component Gateway.
- A stop request fails if the cluster has running operations such as update or diagnose operations. If the cluster has running jobs, the stop request succeeds: the VMs stop and the running jobs fail. After the stop request returns a stop operation, the cluster is `STOPPING` and `SubmitJob` requests fail.
- Stopping stops all cluster VMs; you don't pay for stopped VMs but continue to pay for associated resources such as persistent disks. Stopping individual cluster nodes is not recommended (VM status may be out of sync with cluster status).
- Monitor the stop with `gcloud dataproc operations describe operation-id` and watch status go `RUNNING` to `STOPPING` to `STOPPED` with `gcloud dataproc clusters describe cluster-name`.
- Autoscaling: a stopped cluster is not scaled; scaling resumes on restart, and a policy enabled on a stopped cluster takes effect after restart.
- Restart does not re-run initialization actions (they run only at creation or when nodes are added by scale-up). Jobs can be submitted immediately after start, but execution can be delayed about 30 seconds for HDFS and YARN.
- On restart, VMs and resources are reprovisioned; regional stockouts can make a restart fail. Reserve cluster resources to help. Try stop on a disposable cluster first, since running jobs fail.
- To schedule a stop, see Cluster scheduled stop (https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/scheduled-stop).
- Naming: formerly Dataproc.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/start-stop (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-cluster.md](./manage-cluster.md)
- [scheduled-deletion.md](./scheduled-deletion.md)
- [init-actions.md](./init-actions.md)
