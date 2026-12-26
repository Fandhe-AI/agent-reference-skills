---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/configure-clusters
---

# Configure clusters in Cloud Data Fusion

Cluster configuration defines how pipelines use compute resources when running Spark jobs on Managed Service for Apache Spark (formerly Dataproc). The recommended approach is the default ephemeral cluster; static clusters and cluster reuse are alternatives for specific scenarios.

## Signature / Usage

### Default ephemeral clusters (recommended)

Cloud Data Fusion creates an ephemeral cluster at the start of each pipeline run and deletes it after the run completes. By default it uses the Managed Service for Apache Spark Autoscaling compute profile. Benefits: simplicity (no manual cluster configuration or management) and cost-effectiveness (you only pay for the resources used during pipeline execution).

### Static clusters

Use static clusters for long-running pipelines, centralized cluster management (for example with Terraform), or when cluster creation time is prohibitive. You must set these properties on the cluster:

```text
dataproc:dataproc.conscrypt.provider.enable=false
capacity-scheduler:yarn.scheduler.capacity.resource-calculator="org.apache.hadoop.yarn.util.resource.DefaultResourceCalculator"
```

Configuration options for static clusters:

- **Worker machine type**: the VM type for the worker nodes; determines the vCPUs and memory available for each worker.
- **Number of workers**: the initial number of worker nodes; Managed Service for Apache Spark might still autoscale this number, based on workload.
- **Zone**: the cluster's Google Cloud zone; location can affect data locality and network performance.
- **Additional configurations**: advanced options such as preemption settings, network settings, and initialization actions.

### Reusing clusters

In the Compute Config section of a deployed pipeline configuration, or when creating a compute profile, enable **Skip Cluster Delete** and set Max Idle Time (the time a cluster waits for the next pipeline to reuse it; default 30 minutes).

### Troubleshoot: container exit code 3

Problem: no autoscaling policy and static clusters hit memory pressure with `Container exited with a non-zero exit code 3`. Increase executor memory by adding this runtime argument (4096 MB):

```text
"task.executor.system.resources.memory": 4096
```

## Options / Props

### Static cluster best-practice parameters

| Parameters | Description |
|---|---|
| `yarn.nodemanager.delete.debug-delay-sec` | Retains YARN logs. Recommended value: `86400` (equivalent to one day) |
| `yarn.nodemanager.pmem-check-enabled` | Enables YARN to check for physical memory limits and kill containers if they go beyond physical memory. Recommended value: `false` |
| `yarn.nodemanager.vmem-check-enabled` | Enables YARN to check for virtual memory limits and kill containers if they go beyond physical memory. Recommended value: `false` |
| `dataproc.scheduler.driver-size-mb` | The average memory footprint of the driver makes Managed Service for Apache Spark queue the job if the master node lacks sufficient memory to run the driver process. This can impact job concurrency but can be mitigated by using a master node with more memory. Recommended value: `2048` |

### Cloud Data Fusion and Managed Service for Apache Spark image version compatibility

| Cloud Data Fusion version | Managed Service for Apache Spark version |
|---|---|
| 6.11.2 | 2.3, 2.2 `***`, 2.1 |
| 6.11.1 | 2.3, 2.2 `***`, 2.1 |
| 6.10.1.1 | 2.2 `***`, 2.1, 2.0 `*` |
| 6.10 | 2.1, 2.0 `*` |
| 6.9 | 2.1, 2.0, 1.5 `*` |
| 6.7-6.8 | 2.0, 1.5 `*` |
| 6.4-6.6 | 2.0 `*`, 1.3 `**` |
| 6.1-6.3 | 1.3 `**` |

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/configure-clusters (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/release-notes (6.11.2, 2026-12-23; retrieved 2026-12-26)
- `*`: Cloud Data Fusion versions 6.4 and later are compatible with supported Managed Service for Apache Spark versions. Unless specific OS features are needed, specify the `major.minor` image version. An OS version must be compatible with one of the supported versions for your Cloud Data Fusion version in the table.
- `**`: Cloud Data Fusion versions 6.1 to 6.6 are compatible with unsupported Managed Service for Apache Spark version 1.3. Earlier Cloud Data Fusion versions are only compatible with unsupported versions, which receive no updates or support; replace such clusters with ones on a supported version.
- `***`: Certain issues are detected with this image version (see the Cloud Data Fusion release notes for October 24, 2024). It is not recommended for production use.
- Recommended: upgrade to the latest Cloud Data Fusion version and use a supported Managed Service for Apache Spark version.
- Cloud Data Fusion 6.11.2 removes support for the Amazon EMR and Remote Hadoop provisioners; migrate those pipelines to the Managed Service for Apache Spark provisioner or existing Managed Service for Apache Spark clusters.
- Autoscaling is the default profile. Cluster reuse works like connection or thread pooling: a cluster stays up for the Max Idle Time after a run and an idle cluster matching the compute profile is reused, otherwise a new one starts.
- Clusters are not shared: a cluster runs a single pipeline run at a time and is reused only if idle. Cluster count is not directly controlled (for example, 100 runs with 7 maximum parallel runs gives up to 7 clusters at a given point of time); the source says you can still use Google Cloud quotas (written "quotes") to manage resources.
- Clusters are reused across pipelines that use the same profile and identical profile settings, including customizations such as cluster labeling.
- Cost: less resources go to cluster startup, more go to idle clusters. The suggested strategy is to enable reuse on the critical path of chained pipelines.
- Static clusters require more manual configuration and involve managing the cluster lifecycle yourself.
- The source also shows a Console flow and links to cluster sizing and "Run a pipeline against an existing cluster" pages that are not covered here.

## Related

- [manage-compute-profiles.md](./manage-compute-profiles.md)
- [troubleshoot-batch-pipelines.md](./troubleshoot-batch-pipelines.md)
- [transformation-pushdown.md](./transformation-pushdown.md)
