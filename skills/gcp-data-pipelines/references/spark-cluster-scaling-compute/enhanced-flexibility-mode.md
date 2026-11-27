---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/enhanced-flexibility-mode
---

# Enhanced Flexibility Mode (EFM)

Enhanced Flexibility Mode manages Spark shuffle data to minimize job progress delays when nodes are removed from a running cluster. EFM offloads shuffle data by writing it to primary workers; workers pull from those remote nodes during the reduce phase. It is available only for Spark jobs and suits clusters that use preemptible VMs or autoscale only the secondary worker group.

## Signature / Usage

### Enable EFM

EFM is enabled at cluster creation by setting the `dataproc:efm.spark.shuffle` cluster property to `primary-worker`.

```text
gcloud dataproc clusters create cluster-name \
    --region=region \
    --properties=dataproc:efm.spark.shuffle=primary-worker \
     other flags ...
```

### Apache Spark example

WordCount against public Shakespeare text with the Spark examples jar on the EFM cluster:

```bash
gcloud dataproc jobs submit spark \
    --cluster=cluster-name \
    --region=region \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.JavaWordCount \
    -- gs://apache-beam-samples/shakespeare/macbeth.txt
```

### Resize the primary worker group on an autoscaled EFM cluster

Primary worker group scaling is disabled on EFM clusters with autoscaling policies. Disable autoscaling, scale the primary group, then re-enable autoscaling.

Disable autoscaling:

Adapted (not in the official docs): `gcloud dataproc clusters update` takes the cluster as a positional argument (`CLUSTER`) and has no `--cluster` flag in gcloud 593.0.0 help; changed `--cluster=cluster-name` to `cluster-name`.

```bash
gcloud dataproc clusters update cluster-name \
    --region=region \
    --disable-autoscaling
```

Scale the primary group (`# (if downscaling)` is a shell comment: pass `--graceful-decommission-timeout` only when downscaling):

Adapted (not in the official docs): changed `--cluster=cluster-name` to the positional `cluster-name` (no `--cluster` flag in gcloud 593.0.0 help).

```bash
gcloud dataproc clusters update cluster-name \
    --region=region \
    --num-workers=num-primary-workers \
    --graceful-decommission-timeout=graceful-decommission-timeout # (if downscaling)
```

Re-enable autoscaling:

Adapted (not in the official docs): changed `--cluster=cluster-name` to the positional `cluster-name` (no `--cluster` flag in gcloud 593.0.0 help).

```bash
gcloud dataproc clusters update cluster-name \
    --region=region \
    --autoscaling-policy=autoscaling-policy
```

### Increase retries

```text
yarn:yarn.resourcemanager.am.max-attempts
spark:spark.task.maxFailures
spark:spark.stage.maxConsecutiveAttempts
```

### Wait for AppMasters on decommission

For applications that do not support AppMaster recovery, set this cluster property to `true` when you create the EFM cluster:

```text
yarn:yarn.resourcemanager.decommissioning-nodes-watcher.wait-for-app-masters=true
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/enhanced-flexibility-mode (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- Corrected from the official docs: `gcloud dataproc clusters update \` followed by `--cluster=cluster-name \` in the three `gcloud dataproc clusters update` commands (disable autoscaling, scale primary, re-enable autoscaling) was changed to the positional `cluster-name`.
- Supported image versions: EFM is supported on Managed Service for Apache Spark `2.0.31+`, `2.1.6+`, `2.2+`, and later image versions.
- Local SSDs: target approximately 1 local SSD partition per 4 vCPUs on primary worker machines (`--num-worker-local-ssds`). Local SSDs on secondary workers (`--num-secondary-worker-local-ssds`) are often of less importance, because secondary workers don't write shuffle data locally; add them if jobs are I/O bound on local disk.
- Secondary worker ratio: consider starting with a conservative 1:1 ratio of primary to secondary workers. With a high secondary-to-primary ratio (for example, 10:1), monitor primary worker CPU utilization, network and disk usage. For autoscaling clusters, set `minInstances` to the `maxInstances` value for the primary worker group in the autoscaling policy.
- Input partitions: for Spark SQL, `spark.sql.files.maxPartitionBytes` controls the maximum partition size; consider `spark.sql.files.maxPartitionBytes=1073741824` (1GB). For Spark RDDs, `fs.gs.block.size` (default 128MB) usually controls it; consider 1GB, for example `--properties spark.hadoop.fs.gs.block.size=1073741824`.
- Output partitions: on jobs that process more than 1TB, consider at least 1GB per partition. Spark SQL uses `spark.sql.shuffle.partitions`; the RDD API uses the number of output partitions or `spark.default.parallelism`.
- Shuffle tuning: `--properties yarn:spark.shuffle.io.serverThreads=<num-threads>` is a cluster-level YARN property (the Spark shuffle server runs as part of the Node Manager); it defaults to twice the number of cores (16 threads on an n1-highmem-8). If "Shuffle Read Blocked Time" is larger than 1 second and primary workers have not reached network, CPU or disk limits, consider increasing it. On larger machine types consider increasing `spark.shuffle.io.numConnectionsPerPeer` (default 1; for example 5).
- Increase retries: raise the properties under "Increase retries" in clusters that use many preemptible VMs or autoscaling without graceful decommissioning.
- Limitations: YARN jobs that do not support AppMaster relocation can fail. EFM is not recommended on clusters with primary workers only, on streaming jobs (cleanup of intermediate shuffle data can take up to 30 minutes after job completion), on clusters that run notebooks, when Spark jobs run with graceful decommissioning enabled (the mechanisms work at cross purposes), or on clusters that run both Spark and non-Spark jobs. EFM is not supported when primary worker autoscaling is enabled.
- With EFM enabled, an autoscaling policy's graceful decommissioning timeout must be set to `0s`, and the policy must only autoscale secondary workers (from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/autoscaling, retrieved 2026-11-28).
- The primary worker group can be safely scaled up; downscaling can hurt job progress and should use graceful decommissioning (`--graceful-decommission-timeout`).
- Primary workers need enough disk for shuffle data (monitor the `remaining HDFS capacity` metric). By default a node whose local disk use exceeds 90% is marked UNHEALTHY in the YARN node UI; delete unused HDFS data or scale up the primary pool.
- EFM improves graceful decommissioning: nodes are removed once their containers finish, and node removal does not wait for app masters (a rescheduled app master recovers state from job history).
- Omitted: the console steps for checking primary worker metrics. The source also gives the `--properties` flag form in the create example only with "other flags ...".

## Related

- [autoscaling.md](./autoscaling.md)
- [scaling-clusters.md](./scaling-clusters.md)
- [secondary-vms.md](./secondary-vms.md)
