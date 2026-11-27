---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/serverless-spark-compare
---

# Compare serverless and cluster deployments

Managed Service for Apache Spark includes the previous "Managed Service for Apache Spark on Compute Engine" (cluster deployment) and the previous "Managed Service for Apache Spark" (serverless deployment) options. Both are managed, scalable, production-ready Spark environments; they differ in infrastructure management and billing.

## Signature / Usage

### Serverless deployment: submit a Spark batch workload

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --version=3.0 \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    -- 1000
```

### Cluster deployment: create a cluster

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-machine-type=MASTER_MACHINE_TYPE \
    --worker-machine-type=WORKER_MACHINE_TYPE
```

## Options / Props

### Deployment comparison

| Deployment | Serverless | Cluster |
|---|---|---|
| Processing frameworks | Batch workloads and interactive sessions: Spark | Spark. Other open source frameworks, such as Hive, Flink, Trino, and Kafka |
| Serverless | Yes | No |
| Startup time | 50s | 120s |
| Infrastructure control | No | Yes |
| Resource management | Serverless | YARN |
| GPU support | Yes | Yes |
| Interactive sessions | Yes | No |
| Custom containers | Yes | No |
| VM access (SSH) | No | Yes |
| Java versions | Java 17, 21 | Java 17 and previous versions |

### Use cases

| Deployment | Use cases |
|---|---|
| serverless | Different dedicated job environments; scheduled batch workloads; code management prioritized over infrastructure management |
| cluster | Long-running, shared environments; workloads requiring granular control over infrastructure; migrating legacy Hadoop and Spark environments |

### Key differences

| Feature | serverless deployment | cluster deployment |
|---|---|---|
| Management model | Fully managed, serverless execution environment. | Cluster-based. You provision and manage clusters. |
| Control & customization | Less infrastructure control; submit code and specify Spark parameters. | Greater control over cluster configuration, machine types, software. Can use spot VMs and reuse reservations and Compute Engine resource capacity. Suitable for workloads that depend on specific VM shapes such as CPU architectures. |
| Use cases | Ad-hoc queries, interactive analysis, new Spark pipelines, and workloads with unpredictable resource needs. | Long-running, shared clusters, migrating existing Hadoop and Spark workloads with custom configs, workloads requiring deep customization. |
| Operational overhead | Lower; Google Cloud manages infrastructure, scaling and provisioning (`NoOps`). Gemini Cloud Assist eases troubleshooting; serverless autotuning helps performance. | Higher; cluster management, scaling and maintenance. |
| Efficiency model | No idle compute overhead; resources allocated only while the job runs. No startup and shutdown cost. Shared interactive sessions supported. | Efficiency from sharing clusters across jobs and teams (multi-tenancy model). |
| Location control | Regional workloads supported without extra cost for reliability and obtainability. | Clusters are zonal. The zone can be auto-selected at creation. |
| Cost | Billed for Spark job execution duration only (not startup and teardown), as Data Compute Units (DCU) used plus other infrastructure costs. | Billed for the time the cluster runs, including startup and teardown, based on number of nodes: license fee plus infrastructure cost. |
| Committed Usage Discounts (CUDs) | BigQuery spend-based CUDs apply to jobs. | Compute Engine CUDs apply to all resource usage. |
| Image and runtime control | Pin to minor runtime versions; subminor versions are managed by the service. | Pin to minor and subminor image versions. |
| Java versions | Java `17`, `21` | Previous versions supported |

## Notes

- Choose serverless for ad-hoc and interactive analysis, new Spark applications and pipelines, sporadic or unpredictable demand, developer productivity and reduced operations. Choose cluster for migrating Hadoop and Spark workloads (especially older Spark versions), deep customization (machine types, disk sizes, networking), long-running persistent shared clusters, the Hadoop ecosystem (Hive, Pig, Presto), security compliance needs (for example PII / PHI) and infrastructure flexibility (Spot VMs, reservations).
- The source's key-differences table also repeats the Resource management, GPU support, Interactive sessions, Custom containers, VM access (SSH) and Startup time rows of the deployment comparison table with the same values.
- Prices are not copied; see the pricing pages linked from the source.
- Naming: formerly Dataproc on Compute Engine (cluster) and Dataproc Serverless / Google Cloud Serverless for Apache Spark (serverless).
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch (batch submit) and https://docs.cloud.google.com/managed-spark/docs/guides/create-cluster (cluster create); the compare page has no code block.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/serverless-spark-compare (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [key-concepts.md](./key-concepts.md)
- [clusters-overview.md](./clusters-overview.md)
