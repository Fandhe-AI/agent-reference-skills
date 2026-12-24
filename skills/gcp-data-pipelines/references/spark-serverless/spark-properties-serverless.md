---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/spark-properties-serverless
---

# Spark properties for serverless batch workloads

Managed Service for Apache Spark uses Spark properties to determine the compute, memory and disk resources allocated to a batch workload. These settings affect workload quota consumption and cost. Properties are set when you submit a batch workload (console, gcloud CLI or Dataproc API).

## Signature / Usage

### Set properties with gcloud

Multiple properties are separated with commas. Workload properties do not take the leading `spark:` prefix that cluster properties require.

```text
gcloud dataproc batches submit spark \
    --properties=spark.checkpoint.compress=true,spark.driver.cores=8  \
    --region=REGION \
    other args ...
```

### Set properties with the API

Set `RuntimeConfig.properties` with supported Spark properties as part of a `batches.create` request.

## Options / Props

### Runtime environment properties

| Property | Description |
|----------|-------------|
| `spark.dataproc.driverEnv.ENVIRONMENT_VARIABLE_NAME` | Adds `ENVIRONMENT_VARIABLE_NAME` to the driver process. Multiple variables can be specified |
| `spark.executorEnv.ENVIRONMENT_VARIABLE_NAME` | Adds `ENVIRONMENT_VARIABLE_NAME` to the executor process. Multiple variables can be specified |

### Tier property

| Property | Description | Default |
|----------|-------------|---------|
| `dataproc.tier` | Tier on which a batch workload runs: `standard` or `premium`. Interactive sessions always run at premium. `standard` sets runtime and resource tier properties to the standard tier. `premium` sets `spark.dataproc.engine` to `lightningEngine`; in runtimes earlier than 4.0 it also sets `spark.dataproc.driver.compute.tier` and `spark.dataproc.executor.compute.tier` to `premium`. Most automatically set batch tier settings can be overridden, but the automatically set compute tier settings can't be overridden for batches using runtimes prior to `3.0`. In 4.0 and later runtimes, batches run in the premium tier unless set to `standard`; the property determines the compute and disk resources of driver and executors and replaces the (unsupported) compute and disk tier resource allocation properties | 4.0 and later runtimes: `premium`; earlier runtimes: `standard` |

### Engine and runtime properties

| Property | Description | Default |
|----------|-------------|---------|
| `spark.dataproc.engine` | `lightningEngine` or `default`. Batches with the standard `dataproc.tier`: automatically `default`, cannot be overridden. Batches with premium: automatically `lightningEngine`, can be changed to `default`. Interactive sessions: automatically `default`, can be changed to `lightningEngine` (sessions always run at premium). In the console, a new runtime profile selects Premium and Lightning Engine by default | Batches (standard tier): `default`; batches (premium tier): `lightningEngine`; sessions: `default` |
| `spark.dataproc.lightningEngine.runtime` | Runtime when Lightning Engine is selected: `default` or `native` (Native Query Execution) | `default` |

### Resource allocation properties

| Property | Description | Default | Examples |
|----------|-------------|---------|----------|
| `spark.driver.cores` | Cores (vCPUs) for the Spark driver. Valid values: `4`, `8`, `16` | `4` | |
| `spark.driver.memory` | Driver process memory (JVM memory string, suffix "m", "g" or "t"). Total driver memory per driver core, including overhead, must be between `1024m` and `7424m` for the Standard compute tier (`24576m` for Premium). If `spark.driver.cores = 4`, then `4096m <= spark.driver.memory + spark.driver.memoryOverhead <= 29696m` | | `512m`, `2g` |
| `spark.driver.memoryOverhead` | Additional JVM (non-heap) memory for the driver, same format and same per-core limits as `spark.driver.memory` | 10% of driver memory, except PySpark batch workloads: 40% | `512m`, `2g` |
| `spark.driver.memoryOverheadFactor` | 4.0 and later runtimes only. Fraction of driver memory used as overhead if `spark.driver.memoryOverhead` isn't set; greater than `0` and at most `1.0`. With a memory shape, splits the shape's memory between `spark.driver.memory` and `spark.driver.memoryOverhead` without changing the shape | `0.1`, except PySpark batch workloads: `0.4` | `0.2`, `0.3` |
| `spark.dataproc.driver.memory.shape` | 4.0 and later runtimes only. `highmem` (7.75 GiB per vCPU) or `standard` (3.75 GiB per vCPU). Can't be set together with `spark.driver.memory` or `spark.driver.memoryOverhead` | `highmem` | `highmem`, `standard` |
| `spark.dataproc.driver.compute.tier` | 3.0 and earlier runtimes only. Compute tier on the driver; Premium has higher per-core performance at a higher rate. In 4.0+ use `dataproc.tier` | standard | standard, premium |
| `spark.dataproc.driver.disk.size` | Driver disk (suffix "k", "m", "g" or "t"). At least `250GiB`. With Premium disk tier: 375g, 750g, 1500g, 3000g, 6000g or 9000g; with Premium disk tier and 16 driver cores, minimum 750g. In 4.0+ the workload tier determines the default | 4.0+: depends on the tier; earlier: `100GiB` per core | `1024g`, `2t` |
| `spark.dataproc.driver.disk.tier` | 3.0 and earlier runtimes only. Disk tier for driver local and shuffle storage. Premium requires `spark.dataproc.driver.compute.tier=premium` and `spark.dataproc.driver.disk.size`; adds 50GiB of system disk not usable by applications. In 4.0+ use `dataproc.tier` | standard | standard, premium |
| `spark.executor.cores` | Cores (vCPUs) per executor. Valid values: `4`, `8`, `16` | `4` | |
| `spark.executor.memory` | Executor process memory; same per-core limits as the driver (`1024m` to `7424m` Standard, `24576m` Premium; `4096m <= spark.executor.memory + spark.executor.memoryOverhead <= 29696m` for 4 cores) | | `512m`, `2g` |
| `spark.executor.memoryOverhead` | Additional JVM (non-heap) memory per executor, including PySpark executor memory; same limits | 10% of executor memory, except PySpark batch workloads: 40% | `512m`, `2g` |
| `spark.executor.memoryOverheadFactor` | 4.0 and later runtimes only. Same semantics as the driver factor; greater than `0` and at most `1.0` | `0.1`, except PySpark batch workloads: `0.4` | `0.2`, `0.3` |
| `spark.dataproc.executor.memory.shape` | 4.0 and later runtimes only. `highmem` (7.75 GiB per vCPU) or `standard` (3.75 GiB per vCPU). Can't be set together with `spark.executor.memory` or `spark.executor.memoryOverhead` | `highmem` | `highmem`, `standard` |
| `spark.dataproc.executor.compute.tier` | 3.0 and earlier runtimes only. In 4.0+ use `dataproc.tier` | standard | standard, premium |
| `spark.dataproc.executor.disk.size` | Executor disk (shuffle data, staged dependencies). At least `250GiB`. Premium disk tier: 375g, 750g, 1500g, 3000g, 6000g or 9000g; with 16 executor cores, minimum 750g | 4.0+: depends on the tier; earlier: `100GiB` per core | `1024g`, `2t` |
| `spark.dataproc.executor.disk.tier` | 3.0 and earlier runtimes only. Premium requires `spark.dataproc.executor.compute.tier=premium` and `spark.dataproc.executor.disk.size`; adds 50GiB of system disk per executor. In 4.0+ use `dataproc.tier` | standard | standard, premium |
| `spark.executor.instances` | Initial number of executors. Autoscaling may change it after start. At least `2` and at most `2000` | | |

### Logging properties

| Property | Description | Default | Examples |
|----------|-------------|---------|----------|
| `spark.log.level` | Overrides user-defined log settings, like `SparkContext.setLogLevel()` at startup. Levels: `ALL`, `DEBUG`, `ERROR`, `FATAL`, `INFO`, `OFF`, `TRACE`, `WARN` | | `INFO`, `DEBUG` |
| `spark.executor.syncLogLevel.enabled` | When `true`, the level set with `SparkContext.setLogLevel()` propagates to all executors | `false` | `true`, `false` |
| `spark.log.level.PackageName` | Like `SparkContext.setLogLevel(PackageName, level)` at startup; same levels | | `spark.log.level.org.apache.spark=error` |

### Scheduling properties

| Property | Description | Default | Examples |
|----------|-------------|---------|----------|
| `spark.scheduler.excludeShuffleSkewExecutors` | Exclude shuffle map skewed executors when scheduling | `false` | `true` |
| `spark.scheduler.shuffleSkew.minFinishedTasks` | Minimum finished shuffle map tasks on an executor to treat as skew | `10` | `100` |
| `spark.scheduler.shuffleSkew.maxExecutorsNumber` | Maximum executors treated as skew (excluded from the current round) | 5 | `10` |
| `spark.scheduler.shuffleSkew.maxExecutorsRatio` | Maximum ratio of total executors treated as skew | 0.05 | `0.1` |
| `spark.scheduler.shuffleSkew.ratio` | Multiple of the average finished shuffle map tasks on an executor to treat as skew | 1.5 | `2.0` |

### Lakehouse catalog properties

| Property | Description | Default |
|----------|-------------|---------|
| `dataproc.lakehouse.defaultCatalog` | Default Lakehouse runtime catalog: `standard-lh-catalog-REGION` (regional starter catalog) or `projects/PROJECT_ID/catalogs/CATALOG_ID` | `standard-lh-catalog-REGION` on `4.0` and later runtimes; unset on earlier runtimes |
| `dataproc.lakehouse.catalog.CATALOG_NAME` | Registers a Lakehouse catalog under `CATALOG_NAME` and generates the Apache Iceberg REST catalog Spark properties | Unset |
| `spark.dataproc.lakehouse.project` | `2.3` and later runtimes. Loads Iceberg catalogs from the project on demand and enables `CREATE`, `DESCRIBE`, `ALTER` and `DROP CATALOG` | Unset |
| `spark.dataproc.lakehouse.catalog.sql.enabled` | `2.3` and later runtimes. Enables or disables catalog management SQL when `spark.dataproc.lakehouse.project` is set | `true` |

### Other properties

| Property | Description |
|----------|-------------|
| `dataproc.diagnostics.enabled` | Supported in 2.3 and earlier runtimes only. Runs diagnostics on batch failure or cancellation; resources stay in use until diagnostics finish. The tar file URI is in `Batch.RuntimeInfo.diagnosticOutputUri`. On `3.0` and later use Cloud Logging and the Spark UI |
| `dataproc.gcsConnector.version` | Supported in 2.3 and earlier runtimes only. Upgrade to a different Cloud Storage connector version than the runtime's |
| `dataproc.sparkBqConnector.version` | Supported in 2.3 and earlier runtimes only. Upgrade to a different Spark BigQuery connector version than the runtime's |
| `dataproc.profiling.enabled` | Supported in 2.3 and earlier runtimes only. `true` enables profiling |
| `dataproc.profiling.name` | Supported in 2.3 and earlier runtimes only. Profile name on the Profiler service |
| `spark.jars` | Comma-separated list of jars on the driver and executor classpaths |
| `spark.archives` | Comma-separated archives extracted into each executor's working directory (.jar, .tar.gz, .tgz, .zip). For interactive sessions, add it when creating the session or runtime profile |
| `dataproc.artifacts.remove` | Removes default artifacts from runtimes. Supported: `conscrypt`, `delta-lake`, `iceberg`, `rapids`, `spark-bigquery-connector`. After removing `spark-bigquery-connector`, add your own connector JAR with `spark.jars` |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/spark-properties-serverless (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The source also shows Console steps. Autoscaling properties are on the autoscaling page (Spark dynamic allocation properties).
- The gcloud example is kept verbatim as text: `other args ...` stands for the remaining arguments, and the gcloud 593.0.0 help for `gcloud dataproc batches submit spark` requires exactly one of `--class=MAIN_CLASS` or `--jar=MAIN_JAR` (see the complete SparkPi example in [spark-batch.md](./spark-batch.md)).
- The service supports most Spark properties, but not YARN-related and shuffle-related properties such as `spark.master=yarn` and `spark.shuffle.service.enabled`. If application code sets a YARN or shuffle property, the application fails.
- Resource allocation properties must be fully configured before workload execution starts: set them when you submit a batch workload or create a session or runtime profile (session template), not on the `SparkContext` / `SparkSession` during execution.
- In 4.0 and later runtimes, the driver and executors use the `highmem` memory shape by default, which determines their memory. A driver or executor doesn't use a memory shape if you set its memory or memory overhead, or if it uses a GPU accelerator.
- The Spark property names keep the `dataproc` prefix after the rename to Managed Service for Apache Spark (formerly Dataproc Serverless).

## Related

- [autoscaling-serverless.md](./autoscaling-serverless.md)
- [tiers.md](./tiers.md)
- [spark-batch.md](./spark-batch.md)
