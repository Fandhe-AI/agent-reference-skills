---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/connectors/cloud-storage
---

# Cloud Storage connector for Spark and Hadoop

The Cloud Storage connector is an open source Java library that lets Apache Hadoop or Apache Spark jobs run directly on data in Cloud Storage through the `gs://` prefix. It is installed by default on all Managed Service for Apache Spark cluster nodes in `/usr/local/share/google/managed-spark/lib/`. By default it uses the Cloud Storage JSON API; gRPC can be enabled at cluster or job level.

## Signature / Usage

### Custom service account on a 2.2+ image version cluster

If you select a custom service account when creating a Managed Service for Apache Spark `2.2`+ image version cluster that you submit Spark jobs to, and the jobs read from or write to Cloud Storage, add the following configuration to the Spark session creation code to avoid permission problems that can cause job failures. Check that the custom service account has the `storage.objects.get` and `storage.objects.create` permissions. The block is a fragment of your session creation code (`appName` and the `SparkSession` import come from your application):

```text
spark = SparkSession.builder \
.appName(appName) \
.config("fs.gs.auth.type", "SERVICE_ACCOUNT_JSON_KEYFILE") \
.config("fs.gs.auth.service.account.json.keyfile", "path/to/your/keyfile.json") \
.getOrCreate()
```

### Enable gRPC on a cluster

Once enabled at cluster level, connector read requests made by jobs on the cluster use gRPC.

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --project=PROJECT_ID \
    --region=REGION \
    --properties=core:fs.gs.client.type=STORAGE_CLIENT
```

### Enable gRPC for one job

Create a local PySpark script, upload it, and submit it with the job-level property. Read requests use gRPC for that job only.

```bash
cat <<EOF >"/tmp/line-count.py"
#!/usr/bin/python
import sys
from pyspark.sql import SparkSession
path = sys.argv[1]
spark = SparkSession.builder.getOrCreate()
rdd = spark.read.text(path)
lines_counter = rdd.count()
print("There are {} lines in file: {}".format(lines_counter,path))
EOF
```

```bash
gcloud storage cp /tmp/line-count* gs://BUCKET
```

```bash
gcloud dataproc jobs submit pyspark gs://BUCKET/line-count.py \
--cluster=CLUSTER_NAME \
--project=PROJECT_ID  \
--region=REGION \
--properties=spark.hadoop.fs.gs.client.type=STORAGE_CLIENT \
-- gs://BUCKET/line-count-sample.txt
```

## Notes

- `google.cloud.auth.service.account.enable` is set to `false` by default when the connector runs on cluster nodes and other Compute Engine VMs, so you don't need to configure VM service account credentials for the connector; they are provided by the VM metadata server. The VM service account must have permission to access your Cloud Storage bucket.
- Non-default connector version on a cluster: create the cluster with `--metadata=GCS_CONNECTOR_VERSION=x.y.z`, which updates the connector used by applications running on the cluster to the specified version.
- gRPC is enabled with the cluster property `core:fs.gs.client.type=STORAGE_CLIENT` (all connector read requests of jobs on the cluster) or the job property `spark.hadoop.fs.gs.client.type=STORAGE_CLIENT` (that job only).
- gRPC requirements: the cluster VPC network must support direct connectivity, so its routes and firewall rules must allow egress traffic to reach `34.126.0.0/18` and `2001:4860:8040::/42`; with IPv6 networking, set up an IPv6 subnet for VM instances; use Cloud Storage connector `2.2.23` or later with image version `2.1.56+`, or connector v3.0.0 or later with image version 2.2.0+; for a Managed Service for Apache Spark on GKE virtual cluster, GKE version `1.28.5-gke.1199000` with `gke-metadata-server 0.4.285` is recommended (supports direct connectivity); roles can include Dataproc Editor (`roles/dataproc.editor`) for users who create clusters and submit jobs and Storage Object User for the VM service account. The Cloud Storage connector requires Java 8.
- gRPC usage considerations: gRPC can improve read latencies only when Compute Engine VMs and buckets are in the same Compute Engine region; it can help long-running, read-intensive workloads but is not recommended for applications that create a gRPC channel, run a short computation, and then close the channel; gRPC does not support unauthenticated requests.
- Lightning Engine private preview: Lightning Engine enhances connectivity to Cloud Storage (fewer metadata operations, an optimized file output committer); the source says to complete the Early Access form to request access to this private preview feature.
- Non-Managed Spark clusters: download a `latest` jar (`gcs-connector-hadoop1/2/3-latest.jar` under `storage.googleapis.com/hadoop-lib/gcs/`, not recommended for production), a specific version named `gcs-connector-HADOOP_VERSION-CONNECTOR_VERSION.jar` (for example `gs://hadoop-lib/gcs/gcs-connector-hadoop2-2.1.1.jar`), or a `-shaded` jar from Maven; then follow the GitHub `INSTALL.md`.
- To use a non-default connector version you can also relocate the connector classes into your application jar to avoid conflicts with the installed version.
- The source's "Replace the following" lists `PROJECT_NAME` while the commands use `PROJECT_ID`; both mean the project ID.
- The custom service account snippet points at a service account key file path (`path/to/your/keyfile.json`) as shown in the source; the source does not show Secret Manager for it. It is shown as `text` because it is a fragment (`appName` is not defined in it).
- Managed Service for Apache Spark was formerly named Dataproc; the gcloud group is still `dataproc`.
- Omitted: the Maven POM dependency snippets (plain and shaded), the sample text file step, Console and client-side metrics links.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/connectors/cloud-storage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [bigquery.md](./bigquery.md)
- [spark-bigquery-connector.md](./spark-bigquery-connector.md)
