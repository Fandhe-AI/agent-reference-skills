---
source: https://docs.cloud.google.com/managed-spark/docs/use-spark
---

# Run PySpark in BigQuery Studio notebooks

BigQuery Studio Python notebooks run PySpark code on serverless Apache Spark sessions (Spark Connect interactive sessions). Each notebook can have only one active Spark session. Sessions pre-configure the Spark BigQuery connector for DIRECT writes (BigQuery Storage Write API), whereas the default for Managed Service for Apache Spark batches is INDIRECT (via an intermediate Cloud Storage bucket).

## Signature / Usage

### Install the client and create a session

```text
%pip install 'google-cloud-spark-connect[interactive,spark]'
```

```python
from google.cloud.managed_spark_connect import ManagedSparkSession
from google.cloud.dataproc_v1 import Session

import pyspark.sql.functions as f

session = Session()

# Create the Spark session.
spark = (
   ManagedSparkSession.builder
     .sessionId("SESSION_ID")
     .sessionConfig(session)
     .getOrCreate()
)
```

### Create a session from an interactive session template

Settings you set in notebook code override the same settings in the template.

```python
from google.cloud.managed_spark_connect import ManagedSparkSession
from google.cloud.dataproc_v1 import Session
session = Session()
project_id = "PROJECT_ID"
location = "LOCATION"
# Configure the session with an existing session template.
session_template = "SESSION_TEMPLATE"
session.session_template = f"projects/{project_id}/locations/{location}/sessionTemplates/{session_template}"
# Create the Spark session.
spark = (
   ManagedSparkSession.builder
     .sessionId("SESSION_ID")
     .sessionConfig(session)
     .getOrCreate()
)
```

### Wordcount on a public dataset

```python
# Basic wordcount example
from google.cloud.managed_spark_connect import ManagedSparkSession
from google.cloud.dataproc_v1 import Session
import pyspark.sql.functions as f
session = Session()

# Create the Spark session.
spark = (
   ManagedSparkSession.builder
     .sessionId("SESSION_ID")
     .sessionConfig(session)
     .getOrCreate()
)
# Run a wordcount on the public Shakespeare dataset.
df = spark.read.format("bigquery").option("table", "bigquery-public-data.samples.shakespeare").load()
words_df = df.select(f.explode(f.split(f.col("word"), " ")).alias("word"))
word_counts_df = words_df.filter(f.col("word") != "").groupBy("word").agg(f.count("*").alias("count")).orderBy("word")
word_counts_df.show()
```

### Iceberg table with Lakehouse runtime catalog metadata

```python
from google.cloud.managed_spark_connect import ManagedSparkSession
from google.cloud.dataproc_v1 import Session
# Create the Dataproc Serverless session.
session = Session()
# Set the session configuration for BigLake Metastore with the Iceberg environment.
project_id = "PROJECT_ID"
region = "REGION"
subnet_name = "SUBNET_NAME"
location = "LOCATION"
session.environment_config.execution_config.subnetwork_uri = f"{subnet_name}"
warehouse_dir = "gs://BUCKET/WAREHOUSE_DIRECTORY"
catalog = "CATALOG"
namespace = "NAMESPACE"
session.runtime_config.properties[f"spark.sql.catalog.{catalog}"] = "org.apache.iceberg.spark.SparkCatalog"
session.runtime_config.properties[f"spark.sql.catalog.{catalog}.catalog-impl"] = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"
session.runtime_config.properties[f"spark.sql.catalog.{catalog}.gcp_project"] = f"{project_id}"
session.runtime_config.properties[f"spark.sql.catalog.{catalog}.gcp_location"] = f"{location}"
session.runtime_config.properties[f"spark.sql.catalog.{catalog}.warehouse"] = f"{warehouse_dir}"
# Create the Spark Connect session.
spark = (
   ManagedSparkSession.builder
     .sessionId("SESSION_ID")
     .sessionConfig(session)
     .getOrCreate()
)
# Create the namespace in BigQuery.
spark.sql(f"USE `{catalog}`;")
spark.sql(f"CREATE NAMESPACE IF NOT EXISTS `{namespace}`;")
spark.sql(f"USE `{namespace}`;")
# Create the Iceberg table.
spark.sql("DROP TABLE IF EXISTS `sample_iceberg_table`");
spark.sql("CREATE TABLE sample_iceberg_table (id int, data string) USING ICEBERG;")
spark.sql("DESCRIBE sample_iceberg_table;")
# Insert table data and query the table.
spark.sql("INSERT INTO sample_iceberg_table VALUES (1, \"first row\");")
# Alter table, then query and display table data and schema.
spark.sql("ALTER TABLE sample_iceberg_table ADD COLUMNS (newDoubleCol double);")
spark.sql("DESCRIBE sample_iceberg_table;")
df = spark.sql("SELECT * FROM sample_iceberg_table")
df.show()
df.printSchema()
```

### Add PyPI packages to the session

```python
spark.addArtifacts("textdistance==4.6.1", "random2", pypi=True)
```

### End the session

Run `spark.stop(terminate=True)` in a notebook cell. Because the session was created with a custom session ID, `spark.stop()` without arguments only disconnects the notebook and leaves the session running until its TTL expires. You can also terminate the session from the notebook runtime selector (Manage sessions, then Terminate).

### Run notebook code as a batch workload

Download the notebook as `.py` (File > Download > Download.py), then generate and upload `requirements.txt`.

```bash
pip install pipreqs
```

Adapted (not in the official docs): `pipreqs` takes a directory, not a file, so the downloaded file is copied into a directory of its own (`NOTEBOOK_DIR`) and `requirements.txt` is written to the current directory with `--savepath` (see Notes).

```bash
mkdir NOTEBOOK_DIR
cp filename.py NOTEBOOK_DIR/
pipreqs --savepath requirements.txt NOTEBOOK_DIR
```

```bash
gcloud storage cp requirements.txt gs://BUCKET/
```

Replace the notebook session code with plain session creation and pass settings as batch submit parameters (for example `--subnet` instead of `session.environment_config.execution_config.subnetwork_uri`):

```python
from pyspark.sql import SparkSession

spark = SparkSession \
.builder \
.getOrCreate()
```

The source's command below uploads `requirements.txt` to the bucket and passes `--deps-bucket`, but this does not install the packages in `requirements.txt` into the batch: the gcloud 593.0.0 help describes `--deps-bucket` only as "A Cloud Storage bucket to upload workload dependencies". To make Python dependencies available, use `--py-files` ("Comma-separated list of Python scripts to be passed to the PySpark framework. Supported file types: .py, .egg and .zip.") or `--container-image` ("Optional custom container image to use for the batch/session runtime environment"), with a custom container image that has the dependencies installed (see Notes).

```bash
gcloud dataproc batches submit pyspark FILENAME.py \
    --region=REGION \
    --deps-bucket=BUCKET \
    --version=3.0
```

## Notes

- Credentials and roles: by default the notebook session uses your user credentials, which need Managed Service for Apache Spark Editor (`roles/dataproc.editor`), BigQuery Studio User (`roles/bigquery.studioUser`) and Service Account User (`roles/iam.serviceAccountUser`) on the session service account (it contains the required `iam.serviceAccounts.actAs` permission). With session service account credentials instead, the session service account needs Dataproc Worker (`roles/dataproc.worker`).
- `SESSION_ID`: a custom ID (4-63 characters, lowercase letters, numbers, and hyphens, starting with a lowercase letter and not ending with a hyphen) that lets you reuse an active session across notebook runs or notebooks within the session's time-to-live (TTL). If a session with that ID has already terminated, a new session is created with the same ID; if an active session with that ID exists, the client connects to it and ignores the session configuration in your code (to apply changes, run `spark.stop(terminate=True)` or use a different session ID).
- Optional `Session` settings include `session.runtime_config.properties` (Spark properties), `session.runtime_config.container_image`, `session.environment_config.execution_config.subnetwork_uri` (subnet name), `session.environment_config.execution_config.ttl = {"seconds": VALUE}` and `session.environment_config.execution_config.service_account`.
- Templated session: `LOCATION` is the Compute Engine region where the notebook session runs (if not supplied, the region of the VM that creates the notebook is used); `SESSION_TEMPLATE` is an existing interactive session template, which must specify runtime version `3.0`+ and notebook type `Spark Connect`.
- Runtime: the notebook uses a default Vertex AI runtime unless you select another; with NumPy use version 1.26 (supported by Spark 3.5). A runtime created with Python `3.10` or `3.11` can cause a `PYTHON_VERSION_MISMATCH` error when connecting to the Spark session; recreate the runtime with Python `3.12`.
- Spark Connect supports most PySpark APIs (DataFrame, Functions, Column) but not `SparkContext` and `RDD` and other PySpark APIs; a supported API's Spark documentation says "Supports Spark Connect."
- Managed Service for Apache Spark extends `addArtifacts` to add `PyPI` packages (`version-scheme` format, like `pip install`) on all cluster nodes for UDFs.
- Iceberg example: Private Google Access (PGA) is enabled on the specified subnet; the default `BigQuery_metastore_config.location` and `spark.sql.catalog.{catalog}.gcp_location` is `US`, but any supported BigQuery location works; the warehouse directory is a Cloud Storage bucket and folder. The example runs `DROP TABLE IF EXISTS` on `sample_iceberg_table`; try it in a disposable project first.
- Gemini Code Assist PySpark generation is Preview ("Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). Include `spark` or `pyspark` in the prompt; turn on Data Catalog sync for Dataproc Metastore instances (an earlier procedure: Data Catalog metadata search and cataloging were shut down on June 1, 2026, see the Deprecated line below) and grant the role the source writes as `DataCatalog.Viewer` (role ID `roles/datacatalog.viewer`).
- Batch workload runs: remove shell commands and the session-configuration code from the downloaded file; the source says to include `--deps-bucket` "to point to the Cloud Storage bucket that contains your `requirements.txt` file" (see the Source inconsistency line); `--version=3.0` selects Spark runtime version 3.0. Schedule it with Managed Service for Apache Airflow (formerly Cloud Composer). Notebook code can also be scheduled from the Console (notebook pricing applies; batch workloads use Managed Service for Apache Spark pricing).
- Managed Service for Apache Spark was formerly named Dataproc; the gcloud group is still `dataproc`.
- Omitted: Console click-paths, screenshots, sample output, other DataFrame examples, the `--subnet` batch fragment (it has no main file argument) and the before-simplification session code.
- The notebook cell that uses the IPython / Jupyter `%pip` magic is tagged `text`, because it is not plain Python; the cell content is as in the source.
- Source: https://docs.cloud.google.com/managed-spark/docs/use-spark (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source runs `pipreqs filename.py`. The pipreqs usage is `pipreqs [options] [<path>]`, where `<path>` is "The path to the directory containing the application files for which a requirements file should be generated (defaults to the current working directory)", and without `--savepath` it writes `requirements.txt` into that path (https://raw.githubusercontent.com/bndr/pipreqs/v0.5.0/pipreqs/pipreqs.py, retrieved 2026-11-28), so a file path does not work. The example copies `filename.py` into its own directory `NOTEBOOK_DIR` (a placeholder for a new, empty directory), scans that directory and saves `requirements.txt` in the current directory for the `gcloud storage cp` step.
- Source inconsistency: the source says to include `--deps-bucket` to point to the bucket that contains `requirements.txt`, while the gcloud 593.0.0 help for `gcloud dataproc batches submit pyspark` describes `--deps-bucket=DEPS_BUCKET` only as "A Cloud Storage bucket to upload workload dependencies" (a staging location for local files). Neither the source nor the help says that a `requirements.txt` in that bucket is installed. The help's options for Python dependencies are `--py-files` ("Comma-separated list of Python scripts to be passed to the PySpark framework. Supported file types: .py, .egg and .zip.") and `--container-image` ("Optional custom container image to use for the batch/session runtime environment").
- Deprecated: Data Catalog metadata search and cataloging are shut down. The Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says the deprecation "applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates)" while "The Policy Tag Manager service (taxonomies and policy tags) ... isn't deprecated" (https://docs.cloud.google.com/data-catalog/docs/deprecations, as recorded in the gcp-knowledge-catalog skill, retrieved 2026-11-19). The Data Catalog sync of Dataproc Metastore described here is the earlier procedure; metadata search and cataloging now belong to Knowledge Catalog (formerly Dataplex Universal Catalog, see the gcp-knowledge-catalog skill).

## Related

- [spark-bigquery-connector.md](./spark-bigquery-connector.md)
- [bigquery.md](./bigquery.md)
