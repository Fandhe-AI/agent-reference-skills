---
source: https://docs.cloud.google.com/managed-spark/docs/tiers
---

# Managed Service for Apache Spark tiers

Managed Service for Apache Spark offers a standard tier and a premium (high performance) tier, to align performance requirements and feature access with cost. The premium tier adds query acceleration and accelerated compute, disk and memory for complex or latency-sensitive workloads.

## Signature / Usage

The tier of a batch workload is set with the `dataproc.tier` Spark property (see [spark-properties-serverless.md](./spark-properties-serverless.md)). Both tiers run batch workloads; a batch submission example:

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --version=3.0 \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    -- 1000
```

## Options / Props

### Premium tier features and capabilities

| Feature | Standard | Premium |
|---------|----------|---------|
| Lightning Engine (Query Acceleration) | No | Yes (Default: Enabled, except for interactive sessions) |
| Interactive Workloads (Sessions) | No | Yes (Default: Enabled) |
| Shuffle-Intensive Jobs (premium Disk) | No | Yes (Default: Disabled) |
| Memory-Intensive Jobs (Extended Memory) | No | Yes (Default: Disabled) |
| GPU Support | No | Yes (Default: Disabled) |
| Batch workloads | Yes | Yes |
| Autoscaling | Yes | Yes |
| Serverless Spark UI | Yes | Yes |
| Lineage, Security and Compliance (VPC-SC, CMEK) | Yes | Yes |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/tiers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch (the source page has no code block).
- The average startup time for both standard and premium tier batches and sessions is `40` to `50` seconds. Startup times can be greater when using custom containers.
- Lightning Engine is exclusive to the premium tier. It is enabled by default when you select the premium tier for batch workloads by setting the `dataproc.tier` property to `premium`.
- Interactive sessions are automatically treated as a premium feature. They are initiated through the sessions API and charged at the premium DCU rate. For interactive sessions, enable Lightning Engine by setting `spark.dataproc.engine` to `lightningEngine`.
- GPU support is available only in the premium tier, disabled by default, enabled through configuration flags. It uses specialized infrastructure and is covered by the premium DCU rate with no additional compute cost.
- Premium pricing: the premium DCU rate covers Lightning Engine, Extended Memory and the infrastructure for shuffle-intensive jobs; enabling them through configuration flags incurs no additional compute cost. Prices are not copied here; see https://cloud.google.com/products/managed-service-for-apache-spark/pricing.
- Source inconsistency: the table above lists premium Disk and Extended Memory as "Default: Disabled", while the runtime `4.0` page says that in the premium tier the driver and executors use premium compute and disk resources by default, and the `highmem` memory shape by default, so the defaults differ on `4.0` (https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0, retrieved 2026-12-24).
- Formerly Dataproc Serverless; the `dataproc.tier` property and `dataproc` gcloud group keep the old name.

## Related

- [spark-properties-serverless.md](./spark-properties-serverless.md)
- [serverless-overview.md](./serverless-overview.md)
- [create-serverless-sessions-templates.md](./create-serverless-sessions-templates.md)
