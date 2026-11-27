---
source: https://docs.cloud.google.com/managed-spark/docs/guides/submit-job
---

# Submit a job to a Managed Service for Apache Spark cluster

Submit a job to an existing Managed Service for Apache Spark cluster with the `jobs.submit` REST API, a client library, the `gcloud dataproc jobs submit` command, or the Google Cloud console. You can also SSH into the master node and run a job directly without using the service. This page also covers job concurrency, classpath isolation for custom JARs and running bash scripts as Pig jobs.

## Signature / Usage

### gcloud template

```text
gcloud dataproc jobs submit job-command \
    --cluster=cluster-name \
    --region=region \
    other dataproc-flags \
    -- job-args
```

Add `--cluster-labels` to submit to a cluster that matches one or more labels.

### PySpark job

```bash
gcloud storage cat gs://dataproc-examples/pyspark/hello-world/hello-world.py
```

```bash
gcloud dataproc jobs submit pyspark \
    gs://dataproc-examples/pyspark/hello-world/hello-world.py \
    --cluster=cluster-name  \
    --region=region
```

### Spark job (SparkPi)

The `file:///usr/lib/spark/examples/jars/spark-examples.jar` path is for pre-installed examples only.

```bash
gcloud dataproc jobs submit spark \
    --cluster=cluster-name \
    --region=region \
    --class=org.apache.spark.examples.SparkPi \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    -- 1000
```

View driver output of a submitted job:

```bash
gcloud dataproc jobs wait job-id \
    --project=project-id \
    --region=region
```

### Cluster-wide dependencies

Set when creating the cluster (shown in the source as a flag fragment):

Adapted (not in the official docs): the list starts with `^#^`, so that gcloud uses `#` instead of `,` to separate properties and keeps the comma inside the `spark.jars` value (see Notes).

```text
--properties="^#^spark:spark.jars=gs://YOUR_BUCKET/jar-1.jar,gs://YOUR_BUCKET/jar-2.jar"
```

### REST: jobs.submit

`POST https://dataproc.googleapis.com/v1/projects/project-id/regions/region/jobs:submit` with this request body (saved as `request.json`):

```json
{
  "job": {
    "placement": {
      "clusterName": "cluster-name"
    },
    "sparkJob": {
      "args": [
        "1000"
      ],
      "mainClass": "org.apache.spark.examples.SparkPi",
      "jarFileUris": [
        "file:///usr/lib/spark/examples/jars/spark-examples.jar"
      ]
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataproc.googleapis.com/v1/projects/project-id/regions/region/jobs:submit"
```

### Python client library

```python
import re


from google.cloud import dataproc_v1 as dataproc
from google.cloud import storage


def submit_job(project_id, region, cluster_name):
    # Create the job client.
    job_client = dataproc.JobControllerClient(
        client_options={"api_endpoint": f"{region}-dataproc.googleapis.com:443"}
    )

    # Create the job config. 'main_jar_file_uri' can also be a
    # Google Cloud Storage URL.
    job = {
        "placement": {"cluster_name": cluster_name},
        "spark_job": {
            "main_class": "org.apache.spark.examples.SparkPi",
            "jar_file_uris": ["file:///usr/lib/spark/examples/jars/spark-examples.jar"],
            "args": ["1000"],
        },
    }

    operation = job_client.submit_job_as_operation(
        request={"project_id": project_id, "region": region, "job": job}
    )
    response = operation.result()

    # Dataproc job output gets saved to the Google Cloud Storage bucket
    # allocated to the job. Use a regex to obtain the bucket and blob info.
    matches = re.match("gs://(.*?)/(.*)", response.driver_output_resource_uri)

    output = (
        storage.Client()
        .get_bucket(matches.group(1))
        .blob(f"{matches.group(2)}.000000000")
        .download_as_bytes()
        .decode("utf-8")
    )

    print(f"Job finished successfully: {output}")
```

### Run directly on the master node

After SSH to the master node:

```text
user@cluster-name-m:~$ spark-shell
...
scala> sc.textFile("gs://dataproc-examples"
+ "/pyspark/hello-world/hello-world.py").count
...
res0: Long = 7
scala> :quit
```

### Bash scripts as Pig jobs

Use a bash script as a job when an engine is not a top-level job type or you need setup before `hadoop` / `spark-submit`.

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud storage cp hello.sh "gs://${BUCKET}/hello.sh"
```

Copy the script to `file:///` so it is on the local filesystem instead of HDFS:

Adapted (not in the official docs): the variables are quoted, and the `-e` script is in double quotes instead of single quotes so that the local shell expands `${BUCKET}` (see Notes).

```bash
gcloud dataproc jobs submit pig --cluster="${CLUSTER}" --region="${REGION}" \
    -e="fs -cp -f gs://${BUCKET}/hello.sh file:///tmp/hello.sh; sh chmod 750 /tmp/hello.sh; sh /tmp/hello.sh"
```

Or stage the script with `--jars` (staged into a temporary directory for the lifetime of the job):

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataproc jobs submit pig --cluster="${CLUSTER}" --region="${REGION}" \
    --jars="gs://${BUCKET}/hello.sh" \
    -e='sh chmod 750 ${PWD}/hello.sh; sh ${PWD}/hello.sh'
```

`--jars` can also reference a local script:

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataproc jobs submit pig --cluster="${CLUSTER}" --region="${REGION}" \
    --jars=hello.sh \
    -e='sh chmod 750 ${PWD}/hello.sh; sh ${PWD}/hello.sh'
```

## Notes

- Job concurrency: set the maximum number of concurrent jobs with the `dataproc:dataproc.scheduler.max-concurrent-jobs` cluster property when you create a cluster. If it is not set, the upper limit is `max((masterMemoryMb - 3584) / masterMemoryMbPerJob, 5)`; `masterMemoryMb` is determined by the master VM's machine type, and `masterMemoryMbPerJob` is `1024` by default, configurable at cluster creation with the `dataproc:dataproc.scheduler.driver-size-mb` cluster property.
- Supported ways to provide JARs: job-specific dependencies with the Cloud Storage path of your JARs in `--jars` (gcloud), the **Jar files** field (console) or `jarFileUris` (API); Spark distributes them to the driver and executors without polluting the agent's classpath. Cluster-wide dependencies with the `spark:spark.jars` cluster property at cluster creation, which configures `/etc/spark/conf/spark-defaults.conf` and distributes the dependencies to the Spark driver and executor classpaths for all jobs.
- Caution: a race condition that leads to job failures can occur when jobs are submitted at the same time. Separate consecutive job submissions by at least a fraction of a second.
- Do not copy custom "fat JARs" or bundle JARs (for example Apache Iceberg runtime or Google Cloud bundles) into cluster system directories such as `/usr/lib/spark/jars/`. They pollute the classpath of the Managed Service for Apache Spark agent with conflicting transitive dependencies (for example Guava or Hadoop libraries), which can cause `ClassNotFoundException` / `NoClassDefFoundError` when canceling a job, crash the agent and leave YARN applications orphaned.
- `file:///` paths refer to a local file on the cluster's primary node and are typically used only for pre-installed files provided on the cluster.
- To add more arguments in the console, each argument goes in a separate text box.
- Suspected issue left verbatim: the Pig examples put `${BUCKET}` inside single quotes, so the local shell does not expand it; check how the value reaches the Pig job before reuse.
- Formerly called Dataproc / Google Cloud Serverless for Apache Spark (Dataproc Serverless); the gcloud group stays `dataproc` and the API host stays `dataproc.googleapis.com`.
- The source also shows Console, Java, Go and Node.js forms, a PowerShell request and a sample JSON response; they are omitted here.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/submit-job (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the cluster-wide fragment is `--properties="spark:spark.jars=gs://YOUR_BUCKET/jar-1.jar,gs://YOUR_BUCKET/jar-2.jar"`. gcloud splits a `--properties` list at commas, so `gs://YOUR_BUCKET/jar-2.jar` would be read as a second property without `=`. The gcloud `topic escaping` help says "In order to include commas in your arguments, specify an alternate delimiter" with `^DELIM^` (for example `--dict-flag=^:^a=b,c:d=f,g # => {'a': 'b,c', 'd': 'f,g'}`; https://docs.cloud.google.com/sdk/gcloud/reference/topic/escaping, covered by the gcp-cli skill), and the cluster properties page shows `--properties ^#^file_prefix1:property1=part1,part2#file_prefix2:property2=value2`. The fragment uses `^#^`; `#` does not occur in the value.
- Adapted from the official docs: the source writes `gs://${BUCKET}/hello.sh`, `--cluster=${CLUSTER} --region=${REGION}` and `--jars=gs://${BUCKET}/hello.sh` without quotes; the variables are quoted. The first Pig job's script is `-e='fs -cp -f gs://${BUCKET}/hello.sh file:///tmp/hello.sh; sh chmod 750 /tmp/hello.sh; sh /tmp/hello.sh'` in the source: inside single quotes the shell does not expand `${BUCKET}`, so Pig would receive the literal `${BUCKET}`; the script is in double quotes here. The `${PWD}` in the `--jars` examples stays in single quotes because it is meant to be expanded by `sh` on the cluster, in the job's working directory.

## Related

- [life-of-a-job.md](./life-of-a-job.md)
- [restartable-jobs.md](./restartable-jobs.md)
- [troubleshoot-jobs.md](./troubleshoot-jobs.md)
- [spark-lineage.md](./spark-lineage.md)
