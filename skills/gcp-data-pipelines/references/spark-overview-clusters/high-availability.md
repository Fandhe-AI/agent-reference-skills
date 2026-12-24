---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/high-availability
---

# High availability clusters

Hadoop High Availability (HA) mode is selected at cluster creation by the number of master instances. Supported configurations: 1 master (default, non-HA) and 3 masters (Hadoop HA). The number of masters can only be specified at creation.

## Signature / Usage

### Create an HA cluster (gcloud)

```text
gcloud dataproc clusters create cluster-name \
    --region=region \
    --num-masters=3 \
    ... other args
```

REST: use `clusters.create` with `masterConfig.numInstances` set to `3`.

## Notes

- Instance names: the default master is `cluster-name-m`; HA masters are `cluster-name-m-0`, `cluster-name-m-1` and `cluster-name-m-2`.
- HDFS: in a standard cluster `cluster-name-m` runs NameNode and Secondary NameNode. In an HA cluster `cluster-name-m-0` and `cluster-name-m-1` run NameNode and ZKFailoverController, all masters run JournalNode, and there is no Secondary NameNode.
- YARN: in a standard cluster `cluster-name-m` runs ResourceManager; in an HA cluster all masters run ResourceManager.
- ZooKeeper: in an HA cluster the Zookeeper component is automatically installed on the master nodes, and all masters participate in a ZooKeeper cluster, which enables automatic failover for other Hadoop services.
- Compute Engine failure: the default single-master configuration recovers and continues processing new work after a machine reboot, but in-flight jobs fail and need to be retried, and HDFS is inaccessible until the single NameNode recovers. In HA mode, HDFS High Availability and YARN High Availability allow uninterrupted YARN and HDFS operations despite any single-node failures or reboots.
- Due to the complexity and higher cost of HA mode, use the default mode unless your use case requires HA.
- Job drivers remain a potential single point of failure: jobs submitted through the Jobs API are not "high availability" and are terminated if the master running the driver fails. For resilience, run without a synchronous driver program, or run the driver in a YARN container and handle driver restarts (see Launching Spark on YARN).
- Zonal failure: all nodes of an HA cluster reside in the same zone; a failure affecting the zone is not mitigated.
- Console: select High availability in "Define your cluster shape"; driver node settings default to the primary worker settings and can be edited under Additional configuration.
- The source's console-generated REST snippet is a broken JSON fragment (`masterConfig": {` and `...`) and is omitted.
- The gcloud block elides the remaining flags (`... other args`) and is shown as `text`.
- Naming: formerly Dataproc.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/high-availability (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### ZooKeeper AdminServer defaults in newer cluster images

- On cluster images `2.2.93`, `2.3.42`, `3.0.8` and `4.0.3`, for HA clusters and clusters with the `ZOOKEEPER` optional component, `admin.serverAddress` binds to `127.0.0.1` (remote `:38080` monitoring is disabled), and `/commands/snapshot` (`admin.snapshot.enabled=false`) and `/commands/restore` (`admin.restore.enabled=false`) are disabled by default in `zoo.cfg`.
- You can override these defaults at cluster creation with `zookeeper:admin.*` properties; `clusters.patch` doesn't update `zookeeper:*` properties on a running cluster. Re-enabling snapshot or restore requires explicit `digest`, `ip` or mTLS `x509` ACLs (`cdrwa`) added alongside the existing ACLs on `/` (or `super` credentials).
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 16, 2026 entry)

## Related

- [create-cluster.md](./create-cluster.md)
- [components-overview.md](./components-overview.md)
