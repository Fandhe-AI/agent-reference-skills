---
source: https://docs.cloud.google.com/bigquery/docs/spark-procedures
---

# BigQuery stored procedures for Apache Spark

Spark stored procedures in BigQuery run Python, Java and Scala Spark workloads inside the data warehouse using standard GoogleSQL, like SQL stored procedures. An administrator first creates a Spark connection and shares it with you; the procedure runs in the same location as that connection. If the procedure body is more than 1 MB, put it in a Cloud Storage file instead of inline code.

## Signature / Usage

### Create a procedure (Python)

Adapted (not in the official docs): `main_file_uri` is a `STRING` option, so it is written as a string instead of a one-element array, and the `;` before `LANGUAGE` is removed because `LANGUAGE` is part of the same `CREATE PROCEDURE` statement (see Notes).

```text
CREATE OR REPLACE PROCEDURE `PROJECT_ID`.DATASET.PROCEDURE_NAME(PROCEDURE_ARGUMENT)
 WITH CONNECTION `CONNECTION_PROJECT_ID.CONNECTION_REGION.CONNECTION_ID`
 OPTIONS (
     engine="SPARK", runtime_version="RUNTIME_VERSION",
     main_file_uri="MAIN_PYTHON_FILE_URI")
 LANGUAGE PYTHON [AS PYSPARK_CODE]
```

### Create a procedure (Java or Scala, main_class and jar_uris)

Adapted (not in the official docs): `main_class` is a `STRING` option, so it is written as a string instead of a one-element array (`jar_uris` stays an `ARRAY<STRING>`), and the `;` before `LANGUAGE` is removed because `LANGUAGE` is part of the same `CREATE PROCEDURE` statement (see Notes).

```text
CREATE [OR REPLACE] PROCEDURE `PROJECT_ID`.DATASET.PROCEDURE_NAME(PROCEDURE_ARGUMENT)
 WITH CONNECTION `CONNECTION_PROJECT_ID.CONNECTION_REGION.CONNECTION_ID`
 OPTIONS (
     engine="SPARK", runtime_version="RUNTIME_VERSION",
     main_class="CLASS_NAME",
     jar_uris=["URI"])
 LANGUAGE JAVA|SCALA
```

### Examples

```sql
CREATE PROCEDURE my_bq_project.my_dataset.spark_proc()
WITH CONNECTION `my-project-id.us.my-connection`
OPTIONS(engine="SPARK", runtime_version="2.2", main_file_uri="gs://my-bucket/my-pyspark-main.py")
LANGUAGE PYTHON
```

Inline PySpark code:

```sql
CREATE OR REPLACE PROCEDURE my_bq_project.my_dataset.spark_proc()
WITH CONNECTION `my-project-id.us.my-connection`
OPTIONS(engine="SPARK", runtime_version="2.2")
LANGUAGE PYTHON AS R"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("spark-bigquery-demo").getOrCreate()

# Load data from BigQuery.
words = spark.read.format("bigquery") \
  .option("table", "bigquery-public-data:samples.shakespeare") \
  .load()
words.createOrReplaceTempView("words")

# Perform word count.
word_count = words.select('word', 'word_count').groupBy('word').sum('word_count').withColumnRenamed("sum(word_count)", "sum_word_count")
word_count.show()
word_count.printSchema()

# Saving the data to BigQuery
word_count.write.format("bigquery") \
  .option("writeMethod", "direct") \
  .save("wordcount_dataset.wordcount_output")
"""
```

### Call a procedure

```sql
CALL `PROJECT_ID`.DATASET.PROCEDURE_NAME()
```

### Pass an IN parameter (environment variable, Python)

The name of the environment variable is `BIGQUERY_PROC_PARAM.PARAMETER_NAME`; values are JSON encoded.

```sql
CREATE OR REPLACE PROCEDURE my_bq_project.my_dataset.spark_proc(num INT64)
WITH CONNECTION `my-project-id.us.my-connection`
OPTIONS(engine="SPARK", runtime_version="2.2")
LANGUAGE PYTHON AS R"""
from pyspark.sql import SparkSession
import os
import json

spark = SparkSession.builder.appName("spark-bigquery-demo").getOrCreate()
sc = spark.sparkContext

# Get the input parameter num in JSON string and convert to a Python variable
num = int(json.loads(os.environ["BIGQUERY_PROC_PARAM.num"]))

"""
```

### Pass OUT and INOUT parameters (PySpark only)

```sql
CREATE OR REPLACE PROCEDURE my_bq_project.my_dataset.pyspark_proc(IN int INT64, INOUT datetime DATETIME,OUT b BOOL, OUT info ARRAY<STRUCT<a INT64, b STRING>>, OUT time TIME, OUT f FLOAT64, OUT bs BYTES, OUT date DATE, OUT ts TIMESTAMP, OUT js JSON)
WITH CONNECTION `my_bq_project.my_dataset.my_connection`
OPTIONS(engine="SPARK", runtime_version="2.2") LANGUAGE PYTHON AS
R"""
from pyspark.sql.session import SparkSession
import datetime
from bigquery.spark.procedure import SparkProcParamContext

spark = SparkSession.builder.appName("bigquery-pyspark-demo").getOrCreate()
spark_proc_param_context = SparkProcParamContext.getOrCreate(spark)

# Reading the IN and INOUT parameter values.
int = spark_proc_param_context.int
dt = spark_proc_param_context.datetime
print("IN parameter value: ", int, ", INOUT parameter value: ", dt)

# Returning the value of the OUT and INOUT parameters.
spark_proc_param_context.datetime = datetime.datetime(1970, 1, 1, 0, 20, 0, 2, tzinfo=datetime.timezone.utc)
spark_proc_param_context.b = True
spark_proc_param_context.info = [{"a":2, "b":"dd"}, {"a":2, "b":"dd"}]
spark_proc_param_context.time = datetime.time(23, 20, 50, 520000)
spark_proc_param_context.f = 20.23
spark_proc_param_context.bs = b"hello"
spark_proc_param_context.date = datetime.date(1985, 4, 12)
spark_proc_param_context.ts = datetime.datetime(1970, 1, 1, 0, 20, 0, 2, tzinfo=datetime.timezone.utc)
spark_proc_param_context.js = {"name": "Alice", "age": 30}
""";
```

### Use a custom service account

Create the procedure with `EXTERNAL SECURITY INVOKER`, then set the service account when you invoke it.

Adapted (not in the official docs): `main_file_uri` is a `STRING` option, so it is written as a string instead of a one-element array, and the `;` that ends the `CREATE PROCEDURE` statement is moved from before `LANGUAGE` to after the `LANGUAGE` clause, because `LANGUAGE` is part of the statement and the `SET` statement follows (see Notes).

```text
CREATE OR REPLACE PROCEDURE `PROJECT_ID`.DATASET.PROCEDURE_NAME(PROCEDURE_ARGUMENT)
  EXTERNAL SECURITY INVOKER
  WITH CONNECTION `CONNECTION_PROJECT_ID.CONNECTION_REGION.CONNECTION_ID`
  OPTIONS (
      engine="SPARK", runtime_version="RUNTIME_VERSION",
      main_file_uri="MAIN_PYTHON_FILE_URI")
  LANGUAGE PYTHON [AS PYSPARK_CODE];

SET @@spark_proc_properties.service_account='CUSTOM_SERVICE_ACCOUNT';
CALL PROJECT_ID.DATASET_ID.PROCEDURE_NAME();
```

Optional staging settings:

```sql
SET @@spark_proc_properties.staging_bucket='BUCKET_NAME';
SET @@spark_proc_properties.staging_dataset_id='DATASET';
```

### Customer-managed encryption key (CMEK)

Through the connection (when the procedure does not use `INVOKER` security mode):

Adapted (not in the official docs): wrote the JSON property as `"kms_key_name":"..."` instead of `"kms_key_name"="..."`, because `=` is not valid JSON.

```bash
bq mk --connection --connection_type='SPARK' \
 --properties='{"kms_key_name":"projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KMS_KEY_NAME"}' \
 --project_id=PROJECT_ID \
 --location=LOCATION \
 CONNECTION_NAME
```

Through the SQL system variable when calling a procedure that uses `INVOKER` security mode:

Adapted (not in the official docs): closed the unterminated `kms_key_name` string literal on the second `SET` line.

```sql
SET @@spark_proc_properties.service_account='CUSTOM_SERVICE_ACCOUNT';
SET @@spark_proc_properties.kms_key_name='projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KMS_KEY_NAME';
CALL PROJECT_ID.DATASET_ID.PROCEDURE_NAME();
```

### View log filters

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
bq ls -j --parent_job_id="${parent_job_id}"
```

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
bq show --format=prettyjson --job "${child_job_id}"
```

Build Cloud Logging filters from the `sparkStatistics` fields of the child job:

```text
resource.type = sparkStatistics.loggingInfo.resourceType
resource.labels.resource_container=sparkStatistics.loggingInfo.projectId
resource.labels.spark_job_id=sparkStatistics.sparkJobId
resource.labels.location=sparkStatistics.sparkJobLocation
```

## Options / Props

### Built-in library type mapping (IN, OUT, INOUT)

| BigQuery | Python |
|----------|--------|
| `BOOL` | `bool` |
| `STRING` | `str` |
| `FLOAT64` | `float` |
| `INT64` | `int` |
| `BYTES` | `bytes` |
| `DATE` | `datetime.date` |
| `TIMESTAMP` | `datetime.datetime` |
| `TIME` | `datetime.time` |
| `DATETIME` | `datetime.datetime` |
| `Array` | `Array` |
| `Struct` | `Struct` |
| `JSON` | `Object` |
| `NUMERIC` | Unsupported |
| `BIGNUMERIC` | Unsupported |
| `INTERVAL` | Unsupported |
| `GEOGRAPHY` | Unsupported |

## Notes

- Placeholders: `PROCEDURE_ARGUMENT` is `ARGUMENT_MODE ARGUMENT_NAME ARGUMENT_TYPE`, where the mode is `IN`, `OUT` or `INOUT` (default `IN`), for example `myproject.mydataset.mysparkproc(num INT64)`. `CONNECTION_REGION` is the region of the connection (for example `us`); `CONNECTION_ID` is the last section of the fully qualified connection ID (for example `myconnection`). `RUNTIME_VERSION` is the Spark runtime version, for example `2.2`. `MAIN_PYTHON_FILE_URI` is the path to a PySpark file, for example `gs://mybucket/mypysparkmain.py`. `MAIN_JAR_URI` is the path of the JAR file that contains the `main` class. `CLASS_NAME` is the fully qualified name of a class in a JAR set with `jar_uris`, for example `com.example.wordcount`; `URI` is the path of that JAR file.
- `PYSPARK_CODE` is the inline PySpark application as a string literal; quotation marks and backslashes must be escaped or represented as a raw string. For the code `return "\n";`: quoted string `"return \"\\n\";"`, triple-quoted string `"""return "\\n";"""`, or raw string `r"""return "\n";"""`.
- `container_image` (custom containers): path of an image in Artifact Registry that must only contain libraries to use in your procedure; if not specified, the system default container image associated with the runtime version is used. See the procedure option list for other `OPTIONS`.
- Custom service account placeholders: `CUSTOM_SERVICE_ACCOUNT` (required); `BUCKET_NAME` (optional) is the Cloud Storage bucket used as the default Spark application file system, and if it is not provided a default bucket is created in your project and shared by all jobs in the project; `DATASET` (optional) stores the temporary data produced by invoking the procedure, cleaned up after the job completes, and if it is not provided a default temporary dataset is created for the job.
- Required roles: to create a procedure, BigQuery Data Editor (`roles/bigquery.dataEditor`) on the dataset, BigQuery Connection Admin (`roles/bigquery.connectionAdmin`) on the connection and BigQuery Job User (`roles/bigquery.jobUser`) on your project; to call a procedure, BigQuery Metadata Viewer (`roles/bigquery.metadataViewer`) on the dataset, BigQuery Connection User (`roles/bigquery.connectionUser`) on the connection and BigQuery Job User on your project. Required permissions: create a connection `bigquery.connections.create`, `bigquery.connections.list`; create a procedure `bigquery.routines.create`, `bigquery.connections.delegate`, `bigquery.jobs.create`; call a procedure `bigquery.routines.get`, `bigquery.connections.use`, `bigquery.jobs.create`.
- Custom service account permissions: for the staging bucket used as the default Spark application file system, `storage.objects.*` or `roles/storage.objectAdmin` on the staging bucket, plus `storage.buckets.*` or the role the source writes as `roles/storage.Admin` (role ID `roles/storage.admin`) on the project if the staging bucket is not specified; optionally, to read and write BigQuery, `bigquery.tables.*` on your tables and `bigquery.readsessions.*` on your project (`roles/bigquery.admin` includes them), plus `bigquery.jobs.create` on your project if the procedure writes to a temporary Cloud Storage bucket and then loads the data to BigQuery; optionally, to read and write Cloud Storage, `storage.objects.*` or `roles/storage.objectAdmin` on your objects; optionally, for the staging dataset used for `INOUT` / `OUT` parameters, `bigquery.tables.*` or `roles/bigquery.dataEditor` on the staging dataset, plus `bigquery.datasets.create` or `roles/bigquery.dataEditor` on the project if the staging dataset is not specified.
- VPC Service Controls: add the BigQuery API (`bigquery.googleapis.com`) and Cloud Logging API (`logging.googleapis.com`) to the service perimeter; also the Cloud Storage API (`storage.googleapis.com`) if you use Cloud Storage, the Artifact Registry API (`artifactregistry.googleapis.com`) or Container Registry API (`containerregistry.googleapis.com`) if you use a custom container, and the Dataproc Metastore API (`metastore.googleapis.com`) and Cloud Run Admin API (`run.googleapis.com`) if you use Dataproc Metastore.
- Best practices: specify a runtime version for production use and prefer the Long-Term Support (LTS) version.
- Location: the procedure must be created in the same location as the connection (a US multi-region connection for a US multi-region procedure).
- Pricing: charges are similar to Managed Service for Apache Spark and are billed at BigQuery Enterprise edition pay-as-you-go in all cases, with the on-demand model or any edition; reservations and commitments are not supported for Spark procedures; there is no free tier. Reading BigQuery tables incurs no Storage Read API charges (standard network egress applies across regions).
- First use of a connection in a project takes about an extra minute to provision; reuse an existing Spark connection.
- First run with a custom service account: BigQuery creates a Spark service agent and grants it the required permissions; do not modify this grant before invoking. To use Spark code from Cloud Storage, grant the connection's service identity `storage.objects.get` or `roles/storage.objectViewer`.
- CMEK: first trigger creation of the BigQuery encryption service account and grant the required permissions; CMEK organization policies are supported. CMEK is available only for single-region Spark procedures; global-region and multi-region keys (`EU`, `US`) are not supported.
- Limitations: only the gRPC endpoint protocol is supported for Dataproc Metastore; passing output parameters is supported only for PySpark; if the dataset is replicated cross-region the procedure can only be queried in the region it was created in; Spark does not support HTTP endpoints in your private VPC Service Controls network. Add the procedure's query project and the projects hosting your Spark code or data to the perimeter. `TIME` and `DATETIME` OUT / INOUT values are converted to UTC.
- Custom containers: use Artifact Registry and image streaming; for performance you can set Spark resource allocation properties (same list as Managed Service for Apache Spark).
- Logs are written to the `bigquery.googleapis.com/SparkJob` monitored resource, labelled `INFO`, `DRIVER` and `EXECUTOR`; add `labels.component = "DRIVER"` or `labels.component = "EXECUTOR"` to filter. Quotas: see the BigQuery quotas page, section "spark-procedure".
- Java and Scala read parameters from the same environment variable (`System.getenv("BIGQUERY_PROC_PARAM.input_param")` in Java, `sys.env.get("BIGQUERY_PROC_PARAM.input_param").get` in Scala); the built-in library is Python only.
- Corrected from the official docs: the connection example wrote `--properties='{"kms_key_name"="projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KMS_KEY_NAME"}'`; `=` is not valid JSON, and the connection page of the same docs set says `--properties` takes connection-specific parameters "in JSON format" and writes them with `:`.
- Corrected from the official docs: the CMEK line `SET @@spark_proc_properties.kms_key_name='projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KMS_KEY_NAME;` lacked the closing quote of the string literal.
- The custom service account block is kept as one `text` fence, as the source writes it (the `CREATE` template, then `SET` and `CALL`).
- The source tags its SQL blocks as `bash`; they are tagged `sql` here, and the templates with `[...]` or `JAVA|SCALA` placeholders are tagged `text`.
- Omitted: Console and PySpark editor steps, the custom container `CREATE` variant, the Java / Scala `main_file_uri` template and the Java / Scala `main_file_uri` and `main_class` examples, the built-in library input parameter example, the Hive Metastore example, `bq show` sample output, and the Scala / Java parameter snippets.
- Managed Service for Apache Spark was formerly named Dataproc.
- Source: https://docs.cloud.google.com/bigquery/docs/spark-procedures (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the procedure templates write `main_file_uri=["MAIN_PYTHON_FILE_URI"]);` and `main_class=["CLASS_NAME"],` ... `jar_uris=["URI"]);`, followed by `LANGUAGE ...`. The `procedure_option_list` table of the BigQuery DDL reference types `main_file_uri` and `main_class` as `STRING` and `py_file_uris`, `jar_uris`, `file_uris` and `archive_uris` as `ARRAY<STRING>`, and its Spark syntax is `[OPTIONS(procedure_option_list)]` followed by `LANGUAGE language [AS pyspark_code]` (https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language, retrieved 2026-11-19; covered by the gcp-bigquery skill). The source's own examples on this page write `main_file_uri="gs://my-bucket/my-pyspark-main.py"` and `main_class="com.example.wordcount", jar_uris=["gs://my-bucket/wordcount.jar"]`. The templates use strings for the two `STRING` options and keep `jar_uris` as an array.
- Adapted from the official docs: the source writes `bq ls -j --parent_job_id=$parent_job_id` and `bq show --format=prettyjson --job $child_job_id` without quotes; the variables are quoted as `"${VAR}"` (in a Dockerfile `RUN` line the shell expands them the same way).
- Quotas and limits for stored procedures for Spark: https://docs.cloud.google.com/bigquery/quotas#spark-procedure (linked from the source page; that page is not among the retrieved twins).
- The VPC Service Controls list names the Container Registry API as the source writes it. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). Use Artifact Registry for custom container images, as the source recommends.

## Related

- [connect-to-spark.md](./connect-to-spark.md)
- [bigquery.md](./bigquery.md)
