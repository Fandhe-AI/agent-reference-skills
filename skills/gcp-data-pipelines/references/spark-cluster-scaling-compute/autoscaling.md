---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/autoscaling
---

# Managed Service for Apache Spark Autoscaling

Autoscaling automatically scales the number of worker VMs in a Managed Service for Apache Spark cluster (formerly Dataproc) using a reusable `AutoscalingPolicy` (Dataproc AutoscalingPolicies API). It scales cluster **worker** nodes, not master nodes, and scales horizontally (number of nodes), not vertically (machine types).

## Signature / Usage

### Create an autoscaling policy (gcloud)

`gcloud dataproc autoscaling-policies import` reads a local YAML file whose format matches the `autoscalingPolicies` REST config objects. The policy `id` is the name you pass. Standard cluster, required fields only (4-minute `cooldownPeriod`; the default is 2 minutes; `minInstances` = `maxInstances` to avoid scaling primary workers):

```yaml
workerConfig:
  minInstances: 10
  maxInstances: 10
secondaryWorkerConfig:
  maxInstances: 50
basicAlgorithm:
  cooldownPeriod: 4m
  yarnConfig:
    scaleUpFactor: 0.05
    scaleDownFactor: 1.0
    gracefulDecommissionTimeout: 1h
```

Standard cluster, all required and optional fields:

```yaml
clusterType: STANDARD
workerConfig:
  minInstances: 10
  maxInstances: 10
  weight: 1
secondaryWorkerConfig:
  minInstances: 0
  maxInstances: 100
  weight: 1
basicAlgorithm:
  cooldownPeriod: 2m
  yarnConfig:
    scaleUpFactor: 0.05
    scaleDownFactor: 1.0
    scaleUpMinWorkerFraction: 0.0
    scaleDownMinWorkerFraction: 0.0
    gracefulDecommissionTimeout: 1h
```

Zero-scale clusters (do not include `workerConfig`):

```yaml
clusterType: ZERO_SCALE
secondaryWorkerConfig:
  minInstances: 0
  maxInstances: 100
  weight: 1
basicAlgorithm:
  cooldownPeriod: 2m
  yarnConfig:
    scaleUpFactor: 0.05
    scaleDownFactor: 1.0
    scaleUpMinWorkerFraction: 0.0
    scaleDownMinWorkerFraction: 0.0
    gracefulDecommissionTimeout: 1h
```

```bash
gcloud dataproc autoscaling-policies import policy-name \
    --source=filepath/filename.yaml \
    --region=region
```

### Create an autoscaling cluster / enable on an existing cluster

The cluster must be in the same region as the policy. The `--autoscaling-policy` value is the policy ID or the policy resource URI.

Adapted (not in the official docs): the placeholder `policy id or resource URI` contained spaces, which the shell splits into separate words; replaced by `POLICY_ID_OR_URI`.

```bash
gcloud dataproc clusters create cluster-name \
    --autoscaling-policy=POLICY_ID_OR_URI \
    --region=region
```

Adapted (not in the official docs): same placeholder fix as above.

```bash
gcloud dataproc clusters update cluster-name \
    --autoscaling-policy=POLICY_ID_OR_URI \
    --region=region
```

Get the full resource name (URI) of a policy:

```bash
gcloud dataproc autoscaling-policies \
    describe policy-id \
    --region=region
```

Disable autoscaling on a cluster:

```bash
gcloud dataproc clusters update cluster-name --disable-autoscaling \
    --region=region
```

### How autoscaling decides the change

```text
if estimated Δworkers > 0:
  actual Δworkers = ROUND_UP(estimated Δworkers * scaleUpFactor)
  # examples:
  # ROUND_UP(estimated Δworkers=5 * scaleUpFactor=0.5) = 3
  # ROUND_UP(estimated Δworkers=0.8 * scaleUpFactor=0.5) = 1
else:
  actual Δworkers = ROUND_DOWN(estimated Δworkers * scaleDownFactor)
  # examples:
  # ROUND_DOWN(estimated Δworkers=-5 * scaleDownFactor=0.5) = -2
  # ROUND_DOWN(estimated Δworkers=-0.8 * scaleDownFactor=0.5) = 0
  # ROUND_DOWN(estimated Δworkers=-1.5 * scaleDownFactor=0.5) = 0
```

```text
IF (Δworkers >  scaleUpMinWorkerFraction * current_worker_count) then scale up
```

```text
IF (abs(Δworkers) >  scaleDownMinWorkerFraction * current_worker_count),
THEN scale down.
```

Scale-down cancellation (clusters on image versions 2.0.57+, 2.1.5+ and later, when a scaledown with a non-zero graceful decommissioning timeout is in progress):

```text
IF (active workers + Δworkers ≥ active workers + decommissioning workers)
THEN cancel the scaledown operation
```

### Default properties on autoscaling clusters

Retries (increase max retries for tasks, application masters and stages):

```text
yarn:yarn.resourcemanager.am.max-attempts=10
mapred:mapreduce.map.maxattempts=10
mapred:mapreduce.reduce.maxattempts=10
spark:spark.task.maxFailures=10
spark:spark.stage.maxConsecutiveAttempts=10
```

Reset retry counters (useful for long-running Spark Streaming jobs):

```text
spark:spark.yarn.am.attemptFailuresValidityInterval=1h
spark:spark.yarn.executor.failuresValidityInterval=1h
```

Slow-start dynamic allocation from a small size:

```text
spark:spark.executor.instances=2
```

Cores-based autoscaling on image versions earlier than 2.2 (set at cluster creation):

```text
capacity-scheduler:yarn.scheduler.capacity.resource-calculator=org.apache.hadoop.yarn.util.resource.DominantResourceCalculator
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/autoscaling (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: `--autoscaling-policy=policy id or resource URI` (placeholder with spaces) became `--autoscaling-policy=POLICY_ID_OR_URI` in the create and update examples.
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- Policy fields: `scaleUpFactor` (0.0 to 1.0) is the fraction of YARN pending resource that causes node addition; start at `0.05` for MapReduce and Spark with dynamic allocation, `1.0` for Spark with a fixed executor count and Tez. `scaleDownFactor` (0.0 to 1.0) is the fraction of YARN available resource that causes node removal; leave `1.0` for most multi-job clusters, `0.0` prevents scale-down; if both factors are 0 the cluster will not scale.
- `scaleUpMinWorkerFraction` / `scaleDownMinWorkerFraction` default to `0.0` (no threshold) and set the minimum fractional change in cluster size needed to issue a request; higher `scaleDownMinWorkerFraction` thresholds on large clusters (> 100 nodes) are strongly recommended.
- `cooldownPeriod`: the minimum and default is two minutes. With a shorter period, set the two min-fraction fields to a non-zero value; workloads sensitive to size changes can use a longer period (for example, 10 minutes or more for a batch processing job).
- `gracefulDecommissionTimeout` is the upper bound YARN waits for running applications before removing nodes; set it longer than the longest job (for example, at least `1h` for a one-hour job).
- `minInstances` / `maxInstances` are hard limits per worker group; `minInstances` = `maxInstances` means the cluster will not scale. If the bounds are updated so the cluster is out of bounds, the autoscaler only avoids scaling further out of bounds. `weight` is only a hint for the target balance between the groups and can almost always be left at the default `1`. `clusterType` is `STANDARD` or `ZERO_SCALE` in the YAML examples.
- Parallelism: `mapreduce.job.reduces` increases reduce-phase parallelism; Spark SQL and DataFrame parallelism is `spark.sql.shuffle.partitions` (default 200); RDD functions default to `spark.default.parallelism`, set to the number of cores on the worker nodes when the job starts. To disable Spark dynamic allocation for separate jobs that don't benefit from it, set `spark.dynamicAllocation.enabled=false` and `spark.executor.instances`. Set `spark.dynamicAllocation.cachedExecutorIdleTimeout` or uncache datasets, because by default Spark does not remove executors that have cached data. For Spark Streaming set `spark.streaming.dynamicAllocation.enabled=true` and `spark.dynamicAllocation.enabled=false`, and don't use graceful decommissioning with Spark Streaming jobs (configure checkpointing instead).
- YARN memory defaults to 0.8 * total memory; override it with `yarn.nodemanager.resource.memory-mb`. Don't increase shuffle fetch retries above their defaults (`spark.shuffle.io.maxRetries=3`; `spark.shuffle.io.retryWaitMs=5000`).
- Not recommended: on-cluster HDFS scaling (HDFS utilization is not a signal, data lives on primary workers, decommissioning DataNodes can take hours), YARN Node Labels and `dataproc:am.primary_only` (YARN-9088), Spark Structured Streaming (no dynamic allocation, SPARK-24815), scaling down idle clusters (delete and recreate, use Workflows or scheduled deletion), and mixed-size workloads on one cluster (graceful decommissioning waits for large jobs).
- Autoscaling does not scale up during graceful decommissioning; it waits for the current update and the cooldown. If a process does not finish within the graceful decommission timeout the worker is shut down forcefully, potentially causing data loss.
- By default from image 2.2 the autoscaler evaluates YARN memory and cores and takes the larger worker count; for earlier image versions it uses YARN memory only unless cores-based autoscaling (Dominant Resource Calculator) is configured. Secondary workers, including those scheduled for creation, count in the current worker count.
- Primary workers run HDFS DataNodes; avoid scaling them (set `minInstances` = `maxInstances` and use `--num-workers` matching it, `--secondary-worker-type=non-preemptible` unless preemptible is wanted, and copy primary hardware config such as `--secondary-worker-boot-disk-size=1000GB` to secondary). The official page's inline example for this was mangled in the twin and is omitted.
- Use Enhanced Flexibility Mode with autoscaling for Spark batch jobs; the policy must then only autoscale secondary workers.
- A policy can be shared by multiple clusters; updating it immediately affects all of them (disable autoscaling on a cluster first to avoid that). A policy in use cannot be deleted. Policy and cluster must be in the same region.
- Enabling or disabling autoscaling on an existing cluster is not supported in the Google Cloud console. Autoscaling can be enabled on high availability clusters but not on single-node clusters. Clusters in `ERROR` status are not autoscaled; delete and recreate them.
- Manual resize of an autoscaling cluster is only temporary; prefer updating the policy or detaching it. Adding workers takes at least 1.5 minutes. Spark starts at 2 executors on autoscaling clusters and doubles while tasks are backlogged; MapReduce slow start defaults to 95% on this service.
- Logs: Cloud Logging log `dataproc.googleapis.com/autoscaler`; metrics in Cloud Monitoring. For Dataflow autoscaling see the Dataflow horizontal and vertical autoscaling pages.
- Omitted from the source: Console steps, REST prose (`autoscalingPolicies.create`, `clusters.patch` with `updateMask`, `policyUri` set to the empty string to disable), formulas rendered as LaTeX, the YARN metric definitions in detail, screenshots and the T1-T9 scaledown-cancellation walkthrough.

## Related

- [scaling-clusters.md](./scaling-clusters.md)
- [enhanced-flexibility-mode.md](./enhanced-flexibility-mode.md)
- [secondary-vms.md](./secondary-vms.md)
