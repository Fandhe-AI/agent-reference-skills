---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/submit
---

# gcloud dataproc jobs submit (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc jobs submit trino

Adapted (not in the official docs): in this help text, the `trino` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit trino - submit a Trino job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit trino
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--client-tags=[CLIENT_TAG,...]]
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Submit a Trino job to a cluster

EXAMPLES
    To submit a Trino job with a local script, run:

        $ gcloud dataproc jobs submit trino --cluster=my-cluster \
            --file=my_script.R \
            --project=PROJECT_ID

    To submit a Trino job with inline queries, run:

        $ gcloud dataproc jobs submit trino --cluster=my-cluster \
            -e="SELECT * FROM foo WHERE bar > 2" \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --cluster=CLUSTER
          The Dataproc cluster to submit the job to.

       --cluster-labels=[KEY=VALUE,...]
          List of label KEY=VALUE pairs to add.

          Keys must start with a lowercase character and contain only hyphens
          (-), underscores (_), lowercase characters, and numbers. Values must
          contain only hyphens (-), underscores (_), lowercase characters, and
          numbers.

          Labels of Dataproc cluster on which to place the job.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Trino query to execute.

       --file=FILE, -f FILE
          HCFS URI of file containing the Trino script to execute.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --client-tags=[CLIENT_TAG,...]
        A list of Trino client tags to attach to this query.

     --continue-on-failure
        Whether to continue if a query fails.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package-to-log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-failures-per-hour=MAX_FAILURES_PER_HOUR
        Specifies the maximum number of times a job can be restarted per hour
        in event of failure. Default is 0 (no retries after job failure).

     --max-failures-total=MAX_FAILURES_TOTAL
        Specifies the maximum total number of times a job can be restarted
        after the job fails. Default is 0 (no retries after job failure).

     --properties=[PARAM=VALUE,...]
        A list of key value pairs to set Trino session properties.

     --properties-file=PROPERTIES_FILE
        Path to a local file or a file in a Cloud Storage bucket containing
        configuration properties for the job. The client machine running this
        command must have read permission to the file.

        Specify properties in the form of property=value in the text file. For
        example:

              # Properties to set for the job:
              key1=value1
              key2=value2
              # Comment out properties not used.
              # key3=value3

        If a property is set in both --properties and --properties-file, the
        value defined in --properties takes precedence.

     --query-output-format=QUERY_OUTPUT_FORMAT
        The query output display format. See the Trino documentation for
        supported output formats.

     --region=REGION
        Dataproc region to use. Each Dataproc region constitutes an independent
        resource namespace constrained to deploying instances into Compute
        Engine zones inside the region. Overrides the default dataproc/region
        property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc jobs submit trino

        $ gcloud beta dataproc jobs submit trino
```

### gcloud beta dataproc jobs submit flink

```text
NAME
    gcloud beta dataproc jobs submit flink - submit a Flink job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit flink
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...]) [--async]
        [--bucket=BUCKET] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [--savepoint=SAVEPOINT] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--class=MAIN_CLASS`, `--cluster=CLUSTER`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataproc jobs submit flink \
    --class=MAIN_CLASS \
    --cluster=CLUSTER \
    --project=PROJECT_ID
```

### gcloud beta dataproc jobs submit hadoop

```text
NAME
    gcloud beta dataproc jobs submit hadoop - submit a Hadoop job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit hadoop
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--class=MAIN_CLASS`, `--cluster=CLUSTER`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataproc jobs submit hadoop \
    --class=MAIN_CLASS \
    --cluster=CLUSTER \
    --project=PROJECT_ID
```

### gcloud beta dataproc jobs submit hive

```text
NAME
    gcloud beta dataproc jobs submit hive - submit a Hive job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit hive
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--continue-on-failure]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc jobs submit pig

```text
NAME
    gcloud beta dataproc jobs submit pig - submit a Pig job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit pig
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc jobs submit presto

```text
NAME
    gcloud beta dataproc jobs submit presto - submit a Presto job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit presto
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--client-tags=[CLIENT_TAG,...]]
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc jobs submit pyspark

```text
NAME
    gcloud beta dataproc jobs submit pyspark - submit a PySpark job to a
        cluster

SYNOPSIS
    gcloud beta dataproc jobs submit pyspark PY_FILE
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--py-files=[PY_FILE,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--cluster=CLUSTER`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataproc jobs submit pyspark PY_FILE_ID \
    --cluster=CLUSTER \
    --project=PROJECT_ID
```

### gcloud beta dataproc jobs submit spark

```text
NAME
    gcloud beta dataproc jobs submit spark - submit a Spark job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit spark
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--class=MAIN_CLASS`, `--cluster=CLUSTER`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataproc jobs submit spark \
    --class=MAIN_CLASS \
    --cluster=CLUSTER \
    --project=PROJECT_ID
```

### gcloud beta dataproc jobs submit spark-r

```text
NAME
    gcloud beta dataproc jobs submit spark-r - submit a SparkR job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit spark-r R_FILE
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--cluster=CLUSTER`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataproc jobs submit spark-r R_FILE_ID \
    --cluster=CLUSTER \
    --project=PROJECT_ID
```

### gcloud beta dataproc jobs submit spark-sql

```text
NAME
    gcloud beta dataproc jobs submit spark-sql - submit a Spark SQL job to a
        cluster

SYNOPSIS
    gcloud beta dataproc jobs submit spark-sql
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc jobs submit trino

```text
NAME
    gcloud beta dataproc jobs submit trino - submit a Trino job to a cluster

SYNOPSIS
    gcloud beta dataproc jobs submit trino
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--client-tags=[CLIENT_TAG,...]]
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs submit flink

```text
NAME
    gcloud alpha dataproc jobs submit flink - submit a Flink job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit flink
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...]) [--async]
        [--bucket=BUCKET] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [--savepoint=SAVEPOINT] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud alpha dataproc jobs submit hadoop

```text
NAME
    gcloud alpha dataproc jobs submit hadoop - submit a Hadoop job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit hadoop
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

### gcloud alpha dataproc jobs submit hive

```text
NAME
    gcloud alpha dataproc jobs submit hive - submit a Hive job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit hive
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--continue-on-failure]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs submit pig

```text
NAME
    gcloud alpha dataproc jobs submit pig - submit a Pig job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit pig
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs submit presto

```text
NAME
    gcloud alpha dataproc jobs submit presto - submit a Presto job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit presto
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--client-tags=[CLIENT_TAG,...]]
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs submit pyspark

```text
NAME
    gcloud alpha dataproc jobs submit pyspark - submit a PySpark job to a
        cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit pyspark PY_FILE
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--py-files=[PY_FILE,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud alpha dataproc jobs submit spark

```text
NAME
    gcloud alpha dataproc jobs submit spark - submit a Spark job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit spark
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

### gcloud alpha dataproc jobs submit spark-r

```text
NAME
    gcloud alpha dataproc jobs submit spark-r - submit a SparkR job to a
        cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit spark-r R_FILE
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        [--archives=[ARCHIVE,...]] [--async] [--bucket=BUCKET]
        [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--files=[FILE,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

### gcloud alpha dataproc jobs submit spark-sql

```text
NAME
    gcloud alpha dataproc jobs submit spark-sql - submit a Spark SQL job to a
        cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit spark-sql
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs submit trino

```text
NAME
    gcloud alpha dataproc jobs submit trino - submit a Trino job to a cluster

SYNOPSIS
    gcloud alpha dataproc jobs submit trino
        (--cluster=CLUSTER | --cluster-labels=[KEY=VALUE,...])
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE) [--async]
        [--bucket=BUCKET] [--client-tags=[CLIENT_TAG,...]]
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB]
        [--driver-required-vcores=DRIVER_REQUIRED_VCORES]
        [--labels=[KEY=VALUE,...]]
        [--max-failures-per-hour=MAX_FAILURES_PER_HOUR]
        [--max-failures-total=MAX_FAILURES_TOTAL]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc jobs submit trino` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit trino` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit trino` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Trino query to execute. |
| `gcloud dataproc jobs submit trino` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing the Trino script to execute. |
| `gcloud dataproc jobs submit trino` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit trino` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit trino` | `--client-tags=[CLIENT_TAG,...]` | OPTIONAL FLAGS | A list of Trino client tags to attach to this query. |
| `gcloud dataproc jobs submit trino` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a query fails. |
| `gcloud dataproc jobs submit trino` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package-to-log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit trino` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit trino` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit trino` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit trino` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit trino` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit trino` | `--properties=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set Trino session properties. |
| `gcloud dataproc jobs submit trino` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit trino` | `--query-output-format=QUERY_OUTPUT_FORMAT` | OPTIONAL FLAGS | The query output display format. |
| `gcloud dataproc jobs submit trino` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta dataproc jobs submit flink` / `gcloud beta dataproc jobs submit hadoop` / `gcloud beta dataproc jobs submit pyspark` / `gcloud beta dataproc jobs submit spark` / `gcloud beta dataproc jobs submit spark-r` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta dataproc jobs submit flink` / `gcloud beta dataproc jobs submit hadoop` / `gcloud beta dataproc jobs submit pyspark` / `gcloud beta dataproc jobs submit spark` / `gcloud beta dataproc jobs submit spark-r`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `trino` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/submit (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
