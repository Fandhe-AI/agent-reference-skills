---
source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-connect-client
---

# Managed Service for Apache Spark Connect client

The `google-cloud-spark-connect` Python client library, built on the open-source Apache Spark Connect client, lets local applications, scripts and notebooks run PySpark workloads on a remote Managed Service for Apache Spark session over the Spark Connect protocol. With the `[client]` extra it installs only the lightweight `pyspark-client` package, so no local Spark or Java is needed.

## Signature / Usage

### Install and uninstall

```bash
pip install 'google-cloud-spark-connect[interactive,client]'
```

In managed notebook environments such as Colab Enterprise (full `pyspark` pre-installed), use the `spark` extra instead of `client`:

```text
%pip install 'google-cloud-spark-connect[interactive,spark]'
```

```bash
pip uninstall google-cloud-spark-connect pyspark-client
```

### Configure project and region

Set `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_REGION` environment variables (from the source's example `.env` file):

```text
# Your Google Cloud Project ID
GOOGLE_CLOUD_PROJECT="your-project-id"

# Google Cloud Region where Managed Spark sessions will be created
# Integration tests also accept a comma-separated ordered list of fallback regions
# (e.g. "us-east1,us-central1,us-west1") when using a short subnet name.
GOOGLE_CLOUD_REGION="us-central1"

# Path to service account key file (if using SERVICE_ACCOUNT auth)
GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
```

Or use the builder API:

```python
spark = (
    ManagedSparkSession.builder
    .projectId("my-project")
    .location("us-central1")
    .sessionId("my-spark-session")
    .getOrCreate()
)
```

### Start a session

Setting a custom `.sessionId()` lets re-runs and multiple notebooks reuse the active session within its TTL.

```python
from google.cloud.managed_spark_connect import ManagedSparkSession
spark = ManagedSparkSession.builder.sessionId("my-spark-session").getOrCreate()
```

### Configure Spark properties

```python
from google.cloud.managed_spark_connect import ManagedSparkSession

spark = (
    ManagedSparkSession.builder
    .sessionId('my-spark-session')
    .config('spark.executor.memory', '48g')
    .config('spark.executor.cores', '8')
    .getOrCreate()
)
```

### Advanced configuration

```python
import datetime
from google.cloud.managed_spark_connect import ManagedSparkSession

spark = (
    ManagedSparkSession.builder
    .projectId('my-project')
    .location('us-central1')
    .sessionId('my-spark-session')
    .runtimeVersion('3.0')
    .subnetwork('SUBNET')
    .idleTtl(datetime.timedelta(minutes=30))
    .getOrCreate()
)
```

For full customization pass a `google.cloud.dataproc_v1.Session` object to `.sessionConfig()`:

```python
from google.cloud.managed_spark_connect import ManagedSparkSession
from google.cloud.dataproc_v1 import Session

session_config = Session()
session_config.environment_config.execution_config.subnetwork_uri = 'SUBNET'
session_config.runtime_config.version = '3.0'

spark = (
    ManagedSparkSession.builder
    .projectId('my-project')
    .location('us-central1')
    .sessionId('my-spark-session')
    .sessionConfig(session_config)
    .getOrCreate()
)
```

### Reuse a named session

```python
from google.cloud.managed_spark_connect import ManagedSparkSession

session_id = 'my-ml-pipeline-session'
spark = ManagedSparkSession.builder.sessionId(session_id).getOrCreate()
df = spark.createDataFrame([(1, 'data')], ['id', 'value'])
df.show()
```

### Spark SQL magic commands

```text
%load_ext google.cloud.managed_spark_magics
```

```text
%%sparksql
SELECT * FROM your_table
```

```python
df = %sparksql SELECT * FROM your_table
```

Bind Python variables and DataFrames (`:name` for typed literals, `IDENTIFIER(:name)` for identifiers, `{df}` for DataFrames):

```python
min_id = 10
df = spark.createDataFrame([(5, 'a'), (15, 'b')], ['id', 'val'])
```

```text
%%sparksql
SELECT * FROM {df} WHERE id >= :min_id
```

```text
%%sparksql --cache --view result_view df
SELECT * FROM your_table WHERE condition = true
```

### Install PyPI packages on the remote session

```text
%dpip install scipy
```

```python
spark.addArtifacts("scipy", pypi=True)
```

## Notes

- Notebook cells that use IPython / Jupyter magics (`%pip`, `%load_ext`, `%%sparksql`, `%dpip`) are tagged `text`, because they are not plain Python; the cell contents are as in the source.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/spark-connect-client (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Extras: `interactive` installs the notebook extensions (`explore_dataframe()`, `%%sparksql` / `%sparksql`, `%dpip`) and may be omitted for standalone Python scripts outside a notebook; `client` installs the lightweight `pyspark-client` package, which doesn't require a local JVM; `spark` is used instead of `client` in managed notebook environments where full `pyspark` is pre-installed.
- `%%sparksql` options: `--cache` / `-c` caches the DataFrame; `--eager` / `-e` computes the result immediately using `localCheckpoint(eager=True)`; `--view VIEW` / `-v VIEW` creates a temporary view; `--limit N` / `-l N` overrides the default row display limit (cell magic only); `--display MODE` / `-d MODE` sets the display mode (`colabsqlviz` or `html`; cell magic only); `--quiet` / `-q` suppresses table display; `--explain [MODE]` prints the query plan instead of results; `--session NAME` / `-s NAME` runs against the `SparkSession` in variable `NAME`; `variable_name` stores the result in a variable (cell magic only; defaults to `_df`). Default settings can be configured, for example `%config SparkSql.limit=20`.
- Session IDs must be 4-63 characters long, start with a lowercase letter and contain only lowercase letters, numbers and hyphens; the ID cannot end with a hyphen. Named sessions persist until they are explicitly terminated or reach their configured TTL.
- Outside Google Cloud, provide authentication credentials and set `GOOGLE_APPLICATION_CREDENTIALS` to the path of a service account key file (the source's form).
- If an active session with the ID exists, the client connects to it and ignores the session configuration in your code; to apply changes call `spark.stop(terminate=True)` or use another session ID. A session in `TERMINATED`, `TERMINATING` or `FAILED` state is deleted and recreated with the same ID; deleting removes its metadata and Spark UI history, but logs remain in Cloud Logging. Deleting or terminating sessions is irreversible; try it in a disposable project first.
- `spark.stop()` without arguments only disconnects a named session; sessions created without `.sessionId()` are terminated by `spark.stop()`.
- Code written with `ManagedSparkSession` also runs unchanged as a batch workload if `google-cloud-spark-connect` is installed in the batch's Python environment.
- Runtime `3.0`+ supports single-node execution: set `spark.master=local` in the session config.
- Disable the automatic notebook extras with `MANAGED_SPARK_CONNECT_ENABLE_EXTRAS=false` or `%config ManagedSparkConnect.enable_extras = False` before importing. `MANAGED_SPARK_CONNECT_DEFAULT_DATASOURCE="bigquery"` sets the default data source for Spark SQL; the source's example file says it currently only supports `"bigquery"`.
- If you don't set a TTL, sessions default to a 1-hour idle TTL and a 1-hour maximum lifetime in runtime `4.0` or later; in earlier runtimes the default maximum lifetime is 24 hours. A session ends when either limit is reached first.
- `%dpip` installs only on the remote session; install the package locally too to import it in local code. `%pip` and `%dpip` lines are notebook magics, not plain Python.
- The source's example `.env` file (shown above in part) is tagged `python` in the source and also lists optional variables such as `MANAGED_SPARK_CONNECT_AUTH_TYPE`, `MANAGED_SPARK_CONNECT_SERVICE_ACCOUNT`, `MANAGED_SPARK_CONNECT_TTL_SECONDS`, `MANAGED_SPARK_CONNECT_IDLE_TTL_SECONDS`, `MANAGED_SPARK_CONNECT_SESSION_TERMINATE_AT_EXIT`, `MANAGED_SPARK_CONNECT_ACTIVE_SESSION_FILE_PATH`, `MANAGED_SPARK_CONNECT_SUBNET` and `GOOGLE_CLOUD_DATAPROC_API_ENDPOINT`.
- Formerly Dataproc Serverless; `google.cloud.dataproc_v1` keeps the old name.

## Related

- [create-serverless-sessions-templates.md](./create-serverless-sessions-templates.md)
- [serverless-overview.md](./serverless-overview.md)
