---
source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch
---

# Run a Spark batch workload

Submit a batch workload on Managed Service for Apache Spark compute infrastructure that scales resources as needed, using the Google Cloud console, the gcloud CLI or the REST API. The example computes an approximate value of pi with the `SparkPi` class from the pre-installed examples JAR.

## Signature / Usage

### Submit with gcloud

Run `gcloud dataproc batches submit spark` (https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/batches/submit). `REGION` is the region where the workload runs; the `1000` after `--` is the argument passed to SparkPi (iterations of the pi estimation).

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --version=3.0 \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    -- 1000
```

### External Hive Metastore

Configure a batch workload to use an external self-managed Hive Metastore with a standard Spark configuration (pseudo-code with the source's elision; see Notes):

```text
gcloud dataproc batches submit spark\
    --properties=spark.sql.catalogImplementation=hive,spark.hive.metastore.uris=METASTORE_URI,spark.hive.metastore.warehouse.dir=WAREHOUSE_DIR> \
    other args ...
```

### Persistent History Server

The PHS must be in the region where you run batch workloads, and the Cloud Storage `bucket-name` must exist. First create the PHS on a single-node cluster:

```bash
gcloud dataproc clusters create PHS_CLUSTER_NAME \
    --region=REGION \
    --single-node \
    --enable-component-gateway \
    --properties=spark:spark.history.fs.logDirectory=gs://bucket-name/phs/*/spark-job-history
```

Then submit a batch workload that names the running PHS:

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    --history-server-cluster=projects/project-id/regions/region/clusters/PHS-cluster-name \
    -- 1000
```

### Runtime version

Adapted (not in the official docs): added the missing `\` line continuation after `--version=VERSION`.

```bash
gcloud dataproc batches submit spark \
    --region=REGION \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --class=org.apache.spark.examples.SparkPi \
    --version=VERSION \
    -- 1000
```

### Submit with the REST API (`batches.create`)

`POST https://dataproc.googleapis.com/v1/projects/project-id/locations/region/batches`, where `project-id` is your project ID and `region` the Compute Engine region.

Adapted (not in the official docs): moved `runtimeConfig` out of `sparkBatch` to the top level of the `Batch` resource (`SparkBatch` has no `runtimeConfig` field in the Dataproc v1 Discovery document; `Batch` has it, and the response in the source shows it at the top level) and removed the trailing comma after `"version": "2.3"`, which made the JSON invalid. Save as `request.json`.

```json
{
  "runtimeConfig": {
    "version": "2.3"
  },
  "sparkBatch":{
    "args":[
      "1000"
    ],
    "jarFileUris":[
      "file:///usr/lib/spark/examples/jars/spark-examples.jar"
    ],
    "mainClass":"org.apache.spark.examples.SparkPi"
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataproc.googleapis.com/v1/projects/project-id/locations/region/batches"
```

### Submit a PySpark batch workload

```bash
gcloud dataproc batches submit pyspark MAIN_PYTHON_FILE \
    --region=REGION \
    --version=VERSION \
    --py-files=PYTHON_FILES \
    --deps-bucket=BUCKET_NAME \
    -- WORKLOAD_ARGUMENTS
```

`--py-files` takes a comma-separated list of `.py`, `.zip` or `.egg` files that are added to the Python module search path of the driver and executors. For third-party packages the source recommends custom container images (`--container-image`); `--archives` can't be used to substitute the runtime Python interpreter with a packaged virtual or Conda environment.

## Notes

- Runtime `4.0` doesn't support the Persistent History Server, so the PHS steps above apply to earlier runtimes (https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0, retrieved 2026-12-24).
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-batch (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The source also shows Console steps (Jobs page, Submit job, runtime profile with Tier Premium or Standard, Spark runtime version `3.0`, Lakehouse catalog or self-managed Dataproc Metastore, service account, subnetwork), a PowerShell request and an example JSON response (left out because the response sample contains an elided `gs://dataproc-.../driveroutput` value).
- Workloads consume Data Compute Unit (DCU) and shuffle storage resources; prices are not copied (see https://cloud.google.com/managed-spark/pricing).
- Corrected from the official docs: the request body places `"runtimeConfig": {` / `"version": "2.3",` / `},` inside `"sparkBatch":{`.
- Corrected from the official docs: the runtime version example has `--version=VERSION` with no trailing `\`, so `-- 1000` would run as a separate shell command.
- The Hive Metastore example is kept verbatim as text: it has a stray `>` after `WAREHOUSE_DIR` (a shell redirection if pasted) and `other args ...` for the remaining arguments. A complete command also needs `--region` (or the `dataproc/region` property) and exactly one of `--class=MAIN_CLASS` or `--jar=MAIN_JAR` per the gcloud 593.0.0 help for `gcloud dataproc batches submit spark`.
- IAM roles as the source writes them (the pre-`3.0` runtime model, with the Compute Engine default service account): the submitting user needs Dataproc Editor (`roles/dataproc.editor`) on the project and Service Account User (`roles/iam.serviceAccountUser`) on the Compute Engine default service account; the Compute Engine default service account needs Dataproc Worker (`roles/dataproc.worker`) on the project. Grant Dataproc Worker to the service account, not to your user account, or permission errors can result.
- Source inconsistency: the example submits with `--version=3.0`, but the source describes only the Compute Engine default service account as the workload's identity (the console steps say "by default, the workload runs using the Compute Engine default service account"). The IAM and service account pages for serverless say that `3.0`+ runtimes default to End User Credentials (EUC): "If you select Service Account credentials instead of accepting the default `3.0`+ runtime End User Credentials (EUC)" (https://docs.cloud.google.com/managed-spark/docs/concepts/iam-serverless, retrieved 2026-11-28), and "Spark runtime versions `3.0` and later with service account credentials use a user-specified custom service account" (https://docs.cloud.google.com/managed-spark/docs/concepts/service-accounts-serverless, retrieved 2026-11-28). For `3.0`+: grant users Dataproc Serverless Editor (`roles/dataproc.serverlessEditor`) to submit batches (Dataproc Serverless Viewer, `roles/dataproc.serverlessViewer`, to get and list them); with Service Account credentials, also grant users Service Account User (`roles/iam.serviceAccountUser`) on the custom service account and grant that service account Dataproc Serverless Node (`roles/dataproc.serverlessNode`) and Dataproc Resource Manager Node Service Agent (`roles/dataprocrm.nodeServiceAgent`). With EUC, dataplane system operations run as the Dataproc Resource Manager Node Service Agent. See [service-accounts-serverless.md](./service-accounts-serverless.md) and the serverless IAM page above.
- Flags: with `--jars`, the example JAR is pre-installed in the Spark execution environment, and the `1000` argument after `-- ` sets 1000 iterations of the pi estimation; `--subnet` takes the name or URI of a regional subnet (in runtime `4.0` and later it must be IPv4-only or internal IPv6-only; if omitted, `4.0` and later use a Google-managed network with an internal IPv6-only regional subnet and earlier runtimes select the `default` subnet; Private Google Access is enabled on subnets in the workload project, and for Shared VPC subnets you enable it in the host project; see [network-serverless.md](./network-serverless.md)); `--tags` sets network tags for traffic control (in production, limit firewall rules to the IP addresses used by your Spark workloads); `--properties` sets supported Spark properties; `--deps-bucket` names a Cloud Storage bucket (bucket path or name, `gs://` prefix optional) where local dependencies are uploaded to a `/dependencies` folder, and is required if the workload references files on your local machine; `--service-account` sets the workload service account (default: the Compute Engine default service account, which must have the Dataproc Worker role); `--history-server-cluster` names a running Persistent History Server; `--version` sets the runtime version.
- `--ttl` sets the batch lifetime: when exceeded, the workload is terminated unconditionally without waiting for ongoing work to finish. Use an `s`, `m`, `h` or `d` suffix; minimum `10m`, maximum `14d`. If `--ttl` is not set, 1.0, 1.1 or 2.0 runtime batches run until they exit naturally (or indefinitely if they don't exit), 1.2 and 2.1 through 3.0 runtime batches default to `4h`, and 4.0 and later runtime batches default to `1h`. `ttl` is measured from submission and includes queued provisioning wait time, so set it explicitly for workloads that need more than 1 hour (https://docs.cloud.google.com/managed-spark/docs/concepts/versions/spark-runtime-4.0, retrieved 2026-12-24).
- Console Job ID: 4 to 63 lowercase characters, starting and ending with a lowercase letter or number, containing only lowercase letters, numbers and hyphens (`/[a-z0-9-]/`).
- The source uses `project-id` and `region` lower-case placeholders in the REST URL.
- Formerly Dataproc Serverless; the gcloud group, API host and role names keep the `dataproc` name.
- The persistent history server example opens a Component Gateway on a cluster; try it in a disposable project first.

## Related

- [spark-properties-serverless.md](./spark-properties-serverless.md)
- [service-accounts-serverless.md](./service-accounts-serverless.md)
- [network-serverless.md](./network-serverless.md)
- [monitor-troubleshoot-batches.md](./monitor-troubleshoot-batches.md)
