---
source: https://docs.cloud.google.com/composer/docs/composer-3/run-dataproc-workloads
---

# Run Managed Service for Apache Spark workloads from Managed Airflow

Shows how to create, delete, list and get Managed Service for Apache Spark (formerly Dataproc Serverless) batch workloads from Airflow DAGs with `DataprocCreateBatchOperator`, `DataprocDeleteBatchOperator`, `DataprocListBatchesOperator` and `DataprocGetBatchOperator`. It also covers custom container images, Dataproc Metastore and a Persistent History Server for these DAGs.

## Signature / Usage

### Enable the API and choose a location for the workload file

```bash
gcloud services enable dataproc.googleapis.com
```

Save any pyspark script as `spark-job.py` (the source suggests a sample `pyspark_sort.py`) and upload it to a Cloud Storage bucket: a new bucket, your environment's bucket (use a subfolder outside `/dags` and `/data`, for example `/batches`), or an existing bucket. The DAG below reads `spark-job.py` from the top level of the bucket in the `bucket_name` variable (`PYTHON_FILE_LOCATION = "gs://{{var.value.bucket_name }}/spark-job.py"`); if you put the file in a subfolder such as `/batches`, change `PYTHON_FILE_LOCATION` to that path (see Notes).

### DAG with create, list, get and delete operators

Set the Airflow variables listed in Options / Props first, and create a Persistent History Server cluster for `phs_cluster`. This is an Airflow 2 example: it uses `schedule_interval` and `airflow.utils.dates.days_ago`, which Airflow 3 removed (see Notes).

```python
"""
Examples below show how to use operators for managing Dataproc Serverless batch workloads.
 You use these operators in DAGs that create, delete, list, and get a Dataproc Serverless Spark batch workload.
https://airflow.apache.org/docs/apache-airflow/stable/concepts/variables.html
* project_id is the Google Cloud Project ID to use for the Cloud Dataproc Serverless.
* bucket_name is the URI of a bucket where the main python file of the workload (spark-job.py) is located.
* phs_cluster is the Persistent History Server cluster name.
* image_name is the name and tag of the custom container image (image:tag).
* metastore_cluster is the Dataproc Metastore service name.
* region_name is the region where the Dataproc Metastore service is located.
"""

import datetime

from airflow import models
from airflow.providers.google.cloud.operators.dataproc import (
    DataprocCreateBatchOperator,
    DataprocDeleteBatchOperator,
    DataprocGetBatchOperator,
    DataprocListBatchesOperator,
)
from airflow.utils.dates import days_ago

PROJECT_ID = "{{ var.value.project_id }}"
REGION = "{{ var.value.region_name}}"
BUCKET = "{{ var.value.bucket_name }}"
PHS_CLUSTER = "{{ var.value.phs_cluster }}"
METASTORE_CLUSTER = "{{var.value.metastore_cluster}}"
DOCKER_IMAGE = "{{var.value.image_name}}"

PYTHON_FILE_LOCATION = "gs://{{var.value.bucket_name }}/spark-job.py"
# for e.g.  "gs//my-bucket/spark-job.py"
# Start a single node Dataproc Cluster for viewing Persistent History of Spark jobs
PHS_CLUSTER_PATH = "projects/{{ var.value.project_id }}/regions/{{ var.value.region_name}}/clusters/{{ var.value.phs_cluster }}"
# for e.g. projects/my-project/regions/my-region/clusters/my-cluster"
SPARK_BIGQUERY_JAR_FILE = "gs://spark-lib/bigquery/spark-bigquery-latest_2.12.jar"
# use this for those pyspark jobs that need a spark-bigquery connector
# https://cloud.google.com/dataproc/docs/tutorials/bigquery-connector-spark-example
# Start a Dataproc MetaStore Cluster
METASTORE_SERVICE_LOCATION = "projects/{{var.value.project_id}}/locations/{{var.value.region_name}}/services/{{var.value.metastore_cluster }}"
# for e.g. projects/my-project/locations/my-region/services/my-cluster
CUSTOM_CONTAINER = "us.gcr.io/{{var.value.project_id}}/{{ var.value.image_name}}"
# for e.g. "us.gcr.io/my-project/quickstart-image",

default_args = {
    # Tell airflow to start one day ago, so that it runs as soon as you upload it
    "start_date": days_ago(1),
    "project_id": PROJECT_ID,
    "region": REGION,
}
with models.DAG(
    "dataproc_batch_operators",  # The id you will see in the DAG airflow page
    default_args=default_args,  # The interval with which to schedule the DAG
    schedule_interval=datetime.timedelta(days=1),  # Override to match your needs
) as dag:
    create_batch = DataprocCreateBatchOperator(
        task_id="batch_create",
        batch={
            "pyspark_batch": {
                "main_python_file_uri": PYTHON_FILE_LOCATION,
                "jar_file_uris": [SPARK_BIGQUERY_JAR_FILE],
            },
            "environment_config": {
                "peripherals_config": {
                    "spark_history_server_config": {
                        "dataproc_cluster": PHS_CLUSTER_PATH,
                    },
                },
            },
        },
        batch_id="batch-create-phs",
    )
    list_batches = DataprocListBatchesOperator(
        task_id="list-all-batches",
    )

    get_batch = DataprocGetBatchOperator(
        task_id="get_batch",
        batch_id="batch-create-phs",
    )
    delete_batch = DataprocDeleteBatchOperator(
        task_id="delete_batch",
        batch_id="batch-create-phs",
    )
    create_batch >> list_batches >> get_batch >> delete_batch
```

### Custom container image

Create a custom container image, upload it, and put `image:tag` into the `image_name` Airflow variable. Container Registry is shut down, so push new images to Artifact Registry; the `us.gcr.io/...` path in the DAG works only with a `us.gcr.io` repository in Artifact Registry in the same project (see Notes). Then pass it in `runtime_config`:

```text
create_batch_with_custom_container = DataprocCreateBatchOperator(
    task_id="dataproc_custom_container",
    batch={
        "pyspark_batch": {
            "main_python_file_uri": PYTHON_FILE_LOCATION,
            "jar_file_uris": [SPARK_BIGQUERY_JAR_FILE],
        },
        "environment_config": {
            "peripherals_config": {
                "spark_history_server_config": {
                    "dataproc_cluster": PHS_CLUSTER_PATH,
                },
            },
        },
        "runtime_config": {
            "container_image": CUSTOM_CONTAINER,
        },
    },
    batch_id="batch-custom-container",
)
get_batch_custom = DataprocGetBatchOperator(
    task_id="get_batch_custom",
    batch_id="batch-custom-container",
)
delete_batch_custom = DataprocDeleteBatchOperator(
    task_id="delete_batch_custom",
    batch_id="batch-custom-container",
)
create_batch_with_custom_container >> get_batch_custom >> delete_batch_custom
```

### Dataproc Metastore service

Make sure the metastore service is already started, then set `metastore_cluster` (service name) and `region_name` (its region):

```text
create_batch_with_metastore = DataprocCreateBatchOperator(
    task_id="dataproc_metastore",
    batch={
        "pyspark_batch": {
            "main_python_file_uri": PYTHON_FILE_LOCATION,
            "jar_file_uris": [SPARK_BIGQUERY_JAR_FILE],
        },
        "environment_config": {
            "peripherals_config": {
                "metastore_service": METASTORE_SERVICE_LOCATION,
                "spark_history_server_config": {
                    "dataproc_cluster": PHS_CLUSTER_PATH,
                },
            },
        },
    },
    batch_id="dataproc-metastore",
)
get_batch_metastore = DataprocGetBatchOperator(
    task_id="get_batch_metatstore",
    batch_id="dataproc-metastore",
)
delete_batch_metastore = DataprocDeleteBatchOperator(
    task_id="delete_batch_metastore",
    batch_id="dataproc-metastore",
)

create_batch_with_metastore >> get_batch_metastore >> delete_batch_metastore
```

## Options / Props

### Airflow variables

| Variable | Value |
|---|---|
| `project_id` | Project ID |
| `bucket_name` | Name of the bucket (without `gs://`, for example `example-bucket`) where the main python file of the workload (`spark-job.py`) is located; the DAG builds `gs://BUCKET_NAME/spark-job.py` from it |
| `phs_cluster` | Persistent History Server cluster name (set when you create a Persistent History Server) |
| `image_name` | Name and tag of the custom container image (`image:tag`) |
| `metastore_cluster` | Dataproc Metastore service name |
| `region_name` | Region where the Dataproc Metastore service is located |

### Operators

| Operator | Purpose |
|---|---|
| `DataprocCreateBatchOperator` | Starts a batch workload; the `batch` parameter takes the attributes of the `Batch` class |
| `DataprocDeleteBatchOperator` | Deletes a batch based on the batch id of the workload |
| `DataprocListBatchesOperator` | Lists batches that exist within a given `project_id` and region |
| `DataprocGetBatchOperator` | Fetches one particular batch workload |

## Notes

- Airflow 2 only: the DAG passes `schedule_interval`. The Apache Airflow 3.0.0 release notes say "``schedule_interval`` and ``timetable`` are removed; use ``schedule`` exclusively." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28); the argument was deprecated in Airflow 2.4.0 in favor of `schedule`. Managed Airflow (Gen 3) provides environments with Airflow 2 and Airflow 3 (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28), so run the example in an environment with Airflow 2, or pass `schedule=` instead of `schedule_interval=` in an environment with Airflow 3. The DAG is kept verbatim.
- Airflow 2 only: the DAG imports `days_ago` from `airflow.utils.dates`. In Airflow 2.10.5 the function warns "Function `days_ago` is deprecated and will be removed in Airflow 3.0. You can achieve equivalent behavior with `pendulum.today('UTC').add(days=-N, ...)`" (https://raw.githubusercontent.com/apache/airflow/2.10.5/airflow/utils/dates.py, retrieved 2026-11-28), and `airflow.utils.dates` in Airflow 3.0.0 no longer defines it (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/utils/dates.py, retrieved 2026-11-28), so the import fails in an environment with Airflow 3.
- Names: the source uses Managed Service for Apache Spark, while the DAG docstring still says Dataproc Serverless. The release notes announce on April 03, 2026 that "**Dataproc** and **Google Cloud Serverless for Apache Spark** are now unified in the Google Cloud console under the **Managed Service for Apache Spark** brand" (https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The API stays `dataproc.googleapis.com` and the operator names stay `Dataproc*`.
- The custom container and Dataproc Metastore snippets are excerpts of a DAG file without their imports or variable definitions, as the source shows them, so they are tagged `text` here; the imports of `DataprocCreateBatchOperator` and the other operators are in the full DAG above.
- Custom containers: "To execute DAGs that run Managed Service for Apache Spark runs with custom Docker containers, your Managed Airflow environment must use Managed Airflow 2.0.6 and Airflow 2.2.3, or later versions."
- Source inconsistency: this is the Managed Airflow (Gen 3) page, but the introduction reads "This page describes how to use Managed Airflow (Gen 2) to run ...", and the page header shows Managed Airflow (Legacy Gen 1) without a link. Copied as written.
- Corrected from the official docs: the source describes `bucket_name` as the "URI of a bucket where the main python file of the workload (spark-job.py) is located", but `PYTHON_FILE_LOCATION = "gs://{{var.value.bucket_name }}/spark-job.py"` adds `gs://` in front of it, so a value such as `gs://example-bucket` would produce `gs://gs://example-bucket/spark-job.py`. The table here asks for the bucket name without `gs://`. The variable list in the summary and the comment `for e.g.  "gs//my-bucket/spark-job.py"` in the DAG are kept verbatim.
- The DAG block sets `project_id` and `region` in `default_args`. The source shows the custom-container and metastore snippets without the DAG context; they reuse `PYTHON_FILE_LOCATION`, `SPARK_BIGQUERY_JAR_FILE`, `PHS_CLUSTER_PATH`, `CUSTOM_CONTAINER` and `METASTORE_SERVICE_LOCATION` defined in the DAG block.
- The custom-image example uses a `us.gcr.io` image path, and the source's step reads "Create a custom container image and upload it to Container Registry"; both are kept as written in the source. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). Store new images in Artifact Registry. Artifact Registry serves a Container Registry hostname such as `us.gcr.io` only from the `gcr.io` repository of that name (`us.gcr.io`, location `us`) in the same project; a host can't be mapped to a repository in a different project (https://docs.cloud.google.com/artifact-registry/docs/transition/gcr-repositories, retrieved 2026-11-19, gcp-devops skill). Without such a repository, use an Artifact Registry path of the form `LOCATION-docker.pkg.dev/PROJECT/REPOSITORY/IMAGE` in `CUSTOM_CONTAINER`.
- Source inconsistency: the source suggests a subfolder such as `/batches` in the environment's bucket for `spark-job.py`, while the DAG reads `gs://{{var.value.bucket_name }}/spark-job.py` at the top level of the bucket. The DAG is kept verbatim; the instruction above says to match `PYTHON_FILE_LOCATION` to the folder you use.
- The DAG uses the `region_name` variable for the batch region (`default_args`), the Persistent History Server cluster path (`PHS_CLUSTER_PATH`) and the Dataproc Metastore service path (`METASTORE_SERVICE_LOCATION`), while the source describes `region_name` only as "the region where the Dataproc Metastore service is located". With this DAG, create the Persistent History Server cluster and the Dataproc Metastore service in the region that the batches use. `SPARK_BIGQUERY_JAR_FILE` points to the public `gs://spark-lib/bigquery/` bucket and does not depend on `bucket_name`.
- Create and delete operations act on real batch workloads; run them in a disposable project first.
- The source also shows Console steps for enabling the API and setting Airflow variables, the Persistent History Server setup link, standalone `DataprocDeleteBatchOperator` / `DataprocListBatchesOperator` / `DataprocGetBatchOperator` snippets (the same tasks appear in the full DAG).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/run-dataproc-workloads (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [launch-dataflow-pipelines.md](./launch-dataflow-pipelines.md)
- [use-kubernetes-pod-operator.md](./use-kubernetes-pod-operator.md)
- [orchestrate-dags.md](./orchestrate-dags.md)
