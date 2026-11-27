---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/submit
---

# gcloud dataproc jobs submit (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc jobs submit flink

Adapted (not in the official docs): in this help text, the `flink` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit flink - submit a Flink job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit flink (--class=MAIN_CLASS | --jar=MAIN_JAR)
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

DESCRIPTION
    Submit a Flink job to a cluster.

EXAMPLES
    To submit a Flink job that runs the main class of a jar, run:

        $ gcloud dataproc jobs submit flink --cluster=my-cluster \
            --region=us-central1 --jar=my_jar.jar --project=PROJECT_ID -- arg1 arg2

    To submit a Flink job that runs a specific class as an entrypoint:

        $ gcloud dataproc jobs submit flink --cluster=my-cluster \
            --region=us-central1 --class=org.my.main.Class \
            --jars=my_jar.jar --project=PROJECT_ID -- arg1 arg2

    To submit a Flink job that runs a jar that is on the cluster, run:

        $ gcloud dataproc jobs submit flink --cluster=my-cluster \
            --region=us-central1 \
            --jar=/usr/lib/flink/examples/streaming/TopSpeedWindowing.jar \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [-- JOB_ARGS ...]
        The job arguments to pass.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --class=MAIN_CLASS
          The class containing the main method of the driver. Must be in a
          provided jar or jar that is already on the classpath

       --jar=MAIN_JAR
          The HCFS URI of jar file containing the driver jar.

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

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO.

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --jars=[JAR,...]
        Comma-separated list of jar files to provide to the task manager
        classpaths.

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

     --properties=[PROPERTY=VALUE,...]
        List of key=value pairs to configure Flink. For a list of available
        properties, see:
        https://nightlies.apache.org/flink/flink-docs-master/docs/deployment/config/.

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

     --region=REGION
        Dataproc region to use. Each Dataproc region constitutes an independent
        resource namespace constrained to deploying instances into Compute
        Engine zones inside the region. Overrides the default dataproc/region
        property value for this command invocation.

     --savepoint=SAVEPOINT
        HCFS URI of the savepoint that is used to refer to the state of the
        previously stopped job. The new job will resume previous state from
        there.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc jobs submit flink

        $ gcloud beta dataproc jobs submit flink
```

### gcloud dataproc jobs submit hadoop

Adapted (not in the official docs): in this help text, the `hadoop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit hadoop - submit a Hadoop job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit hadoop (--class=MAIN_CLASS | --jar=MAIN_JAR)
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

DESCRIPTION
    Submit a Hadoop job to a cluster.

EXAMPLES
    To submit a Hadoop job that runs the main class of a jar, run:

        $ gcloud dataproc jobs submit hadoop --cluster=my-cluster \
            --jar=my_jar.jar --project=PROJECT_ID -- arg1 arg2

    To submit a Hadoop job that runs a specific class of a jar, run:

        $ gcloud dataproc jobs submit hadoop --cluster=my-cluster \
            --class=org.my.main.Class --jars=my_jar1.jar,my_jar2.jar \
            --project=PROJECT_ID -- arg1 arg2

    To submit a Hadoop job that runs a jar that is already on the cluster, run:

        $ gcloud dataproc jobs submit hadoop --cluster=my-cluster \
            --jar=file:///usr/lib/hadoop-op/hadoop-op-examples.jar \
            --project=PROJECT_ID -- wordcount gs://my_bucket/my_file.txt gs://my_bucket/output

POSITIONAL ARGUMENTS
     [-- JOB_ARGS ...]
        The arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --class=MAIN_CLASS
          The class containing the main method of the driver. Must be in a
          provided jar or jar that is already on the classpath

       --jar=MAIN_JAR
          The HCFS URI of jar file containing the driver jar.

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

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be provided to the job. must be one
        of the following file formats: .zip, .tar, .tar.gz, or .tgz.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --files=[FILE,...]
        Comma separated list of file paths to be provided to the job. A file
        path can either be a path to a local file or a path to a file already
        in a Cloud Storage bucket.

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the MR and driver
        classpaths.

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

     --properties=[PROPERTY=VALUE,...]
        A list of key value pairs to configure Hadoop.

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

        $ gcloud alpha dataproc jobs submit hadoop

        $ gcloud beta dataproc jobs submit hadoop
```

### gcloud dataproc jobs submit hive

Adapted (not in the official docs): in this help text, the `hive` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit hive - submit a Hive job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit hive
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

DESCRIPTION
    Submit a Hive job to a cluster.

EXAMPLES
    To submit a Hive job with a local script, run:

        $ gcloud dataproc jobs submit hive --cluster=my-cluster \
            --file=my_queries.q \
            --project=PROJECT_ID

    To submit a Hive job with inline queries, run:

        $ gcloud dataproc jobs submit hive --cluster=my-cluster \
            -e="CREATE EXTERNAL TABLE foo(bar int) LOCATION \
        'gs://my_bucket/'" -e="SELECT * FROM foo WHERE bar > 2" \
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
          A Hive query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Hive script to execute as the job.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --continue-on-failure
        Whether to continue if a single query fails.

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the Hive and MR.
        May contain UDFs.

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

     --params=[PARAM=VALUE,...]
        A list of key value pairs to set variables in the Hive queries.

     --properties=[PROPERTY=VALUE,...]
        A list of key value pairs to configure Hive.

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

        $ gcloud alpha dataproc jobs submit hive

        $ gcloud beta dataproc jobs submit hive
```

### gcloud dataproc jobs submit pig

Adapted (not in the official docs): in this help text, the `pig` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit pig - submit a Pig job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit pig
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

DESCRIPTION
    Submit a Pig job to a cluster.

EXAMPLES
    To submit a Pig job with a local script, run:

        $ gcloud dataproc jobs submit pig --cluster=my-cluster \
            --file=my_queries.pig \
            --project=PROJECT_ID

    To submit a Pig job with inline queries, run:

        $ gcloud dataproc jobs submit pig --cluster=my-cluster \
            -e="LNS = LOAD 'gs://my_bucket/my_file.txt' AS (line)" \
            -e="WORDS = FOREACH LNS GENERATE FLATTEN(TOKENIZE(line)) AS \
        word" -e="GROUPS = GROUP WORDS BY word" \
            -e="WORD_COUNTS = FOREACH GROUPS GENERATE group, COUNT(WORDS)" \
            -e="DUMP WORD_COUNTS" \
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
          A Pig query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Pig script to execute as the job.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --continue-on-failure
        Whether to continue if a single query fails.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to Pig and MR. May
        contain UDFs.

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

     --params=[PARAM=VALUE,...]
        A list of key value pairs to set variables in the Pig queries.

     --properties=[PROPERTY=VALUE,...]
        A list of key value pairs to configure Pig.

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

        $ gcloud alpha dataproc jobs submit pig

        $ gcloud beta dataproc jobs submit pig
```

### gcloud dataproc jobs submit presto

Adapted (not in the official docs): in this help text, the `presto` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit presto - submit a Presto job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit presto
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
    Submit a Presto job to a cluster

EXAMPLES
    To submit a Presto job with a local script, run:

        $ gcloud dataproc jobs submit presto --cluster=my-cluster \
            --file=my_script.R \
            --project=PROJECT_ID

    To submit a Presto job with inline queries, run:

        $ gcloud dataproc jobs submit presto --cluster=my-cluster \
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
          A Presto query to execute.

       --file=FILE, -f FILE
          HCFS URI of file containing the Presto script to execute.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --client-tags=[CLIENT_TAG,...]
        A list of Presto client tags to attach to this query.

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
        A list of key value pairs to set Presto session properties.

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
        The query output display format. See the Presto documentation for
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

        $ gcloud alpha dataproc jobs submit presto

        $ gcloud beta dataproc jobs submit presto
```

### gcloud dataproc jobs submit pyspark

Adapted (not in the official docs): in this help text, the `pyspark` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit pyspark - submit a PySpark job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit pyspark PY_FILE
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

DESCRIPTION
    Submit a PySpark job to a cluster.

EXAMPLES
    To submit a PySpark job with a local script and custom flags, run:

        $ gcloud dataproc jobs submit pyspark --cluster=my-cluster \
            my_script.py --project=PROJECT_ID -- --custom-flag

    To submit a Spark job that runs a script that is already on the cluster,
    run:

        $ gcloud dataproc jobs submit pyspark --cluster=my-cluster \
            file:///usr/lib/spark/examples/src/main/python/pi.py --project=PROJECT_ID -- 100

POSITIONAL ARGUMENTS
     PY_FILE
        Main .py file to run as the driver.

     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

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

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of key value pairs to configure driver logging, where key is a
        package and value is the log4j log level. For example:
        root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --files=[FILE,...]
        Comma separated list of files to be placed in the working directory of
        both the app driver and executors.

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the executor and
        driver classpaths.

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

     --properties=[PROPERTY=VALUE,...]
        List of key value pairs to configure PySpark. For a list of available
        properties, see:
        https://spark.apache.org/docs/latest/configuration.html#available-properties.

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

     --py-files=[PY_FILE,...]
        Comma separated list of Python files to be provided to the job. Must be
        one of the following file formats ".py, .zip, or .egg".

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

        $ gcloud alpha dataproc jobs submit pyspark

        $ gcloud beta dataproc jobs submit pyspark
```

### gcloud dataproc jobs submit spark

Adapted (not in the official docs): in this help text, the `spark` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit spark - submit a Spark job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit spark (--class=MAIN_CLASS | --jar=MAIN_JAR)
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

DESCRIPTION
    Submit a Spark job to a cluster.

EXAMPLES
    To submit a Spark job that runs the main class of a jar, run:

        $ gcloud dataproc jobs submit spark --cluster=my-cluster \
            --region=us-central1 --jar=my_jar.jar --project=PROJECT_ID -- arg1 arg2

    To submit a Spark job that runs a specific class of a jar, run:

        $ gcloud dataproc jobs submit spark --cluster=my-cluster \
            --region=us-central1 --class=org.my.main.Class \
            --jars=my_jar1.jar,my_jar2.jar --project=PROJECT_ID -- arg1 arg2

    To submit a Spark job that runs a jar that is already on the cluster, run:

        $ gcloud dataproc jobs submit spark --cluster=my-cluster \
            --region=us-central1 --class=org.apache.spark.examples.SparkPi \
            --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
            --project=PROJECT_ID -- 1000

POSITIONAL ARGUMENTS
     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --class=MAIN_CLASS
          The class containing the main method of the driver. Must be in a
          provided jar or jar that is already on the classpath

       --jar=MAIN_JAR
          The HCFS URI of jar file containing the driver jar.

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

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --files=[FILE,...]
        Comma separated list of files to be placed in the working directory of
        both the app driver and executors.

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the executor and
        driver classpaths.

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

     --properties=[PROPERTY=VALUE,...]
        List of key value pairs to configure Spark. For a list of available
        properties, see:
        https://spark.apache.org/docs/latest/configuration.html#available-properties.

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

        $ gcloud alpha dataproc jobs submit spark

        $ gcloud beta dataproc jobs submit spark
```

### gcloud dataproc jobs submit spark-r

Adapted (not in the official docs): in this help text, the `spark-r` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit spark-r - submit a SparkR job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit spark-r R_FILE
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

DESCRIPTION
    Submit a SparkR job to a cluster.

EXAMPLES
    To submit a SparkR job with a local script, run:

        $ gcloud dataproc jobs submit spark-r --cluster=my-cluster \
            my_script.R \
            --project=PROJECT_ID

    To submit a Spark job that runs a script already on the cluster, run:

        $ gcloud dataproc jobs submit spark-r --cluster=my-cluster \
            file:///.../my_script.R --project=PROJECT_ID -- gs://my_bucket/data.csv

POSITIONAL ARGUMENTS
     R_FILE
        Main .R file to run as the driver.

     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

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

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of key value pairs to configure driver logging, where key is a
        package and value is the log4j log level. For example:
        root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --files=[FILE,...]
        Comma separated list of files to be placed in the working directory of
        both the app driver and executors.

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

     --properties=[PROPERTY=VALUE,...]
        List of key value pairs to configure SparkR. For a list of available
        properties, see:
        https://spark.apache.org/docs/latest/configuration.html#available-properties.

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

        $ gcloud alpha dataproc jobs submit spark-r

        $ gcloud beta dataproc jobs submit spark-r
```

### gcloud dataproc jobs submit spark-sql

Adapted (not in the official docs): in this help text, the `spark-sql` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs submit spark-sql - submit a Spark SQL job to a cluster

SYNOPSIS
    gcloud dataproc jobs submit spark-sql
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

DESCRIPTION
    Submit a Spark SQL job to a cluster.

EXAMPLES
    To submit a Spark SQL job with a local script, run:

        $ gcloud dataproc jobs submit spark-sql --cluster=my-cluster \
            --file=my_queries.ql \
            --project=PROJECT_ID

    To submit a Spark SQL job with inline queries, run:

        $ gcloud dataproc jobs submit spark-sql --cluster=my-cluster \
            -e="CREATE EXTERNAL TABLE foo(bar int) LOCATION \
        'gs://my_bucket/'" -e="SELECT * FROM foo WHERE bar > 2" \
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
          A Spark SQL query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Spark SQL script to execute as the job.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bucket=BUCKET
        The Cloud Storage bucket to stage files in. Defaults to the cluster's
        configured bucket.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB
        The memory allocation requested by the job driver in megabytes (MB) for
        execution on the driver node group (it is used only by clusters with a
        driver node group).

     --driver-required-vcores=DRIVER_REQUIRED_VCORES
        The vCPU allocation requested by the job driver for execution on the
        driver node group (it is used only by clusters with a driver node
        group).

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the executor and
        driver classpaths. May contain UDFs.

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

     --params=[PARAM=VALUE,...]
        A list of key value pairs to set variables in the Hive queries.

     --properties=[PROPERTY=VALUE,...]
        A list of key value pairs to configure Hive.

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

        $ gcloud alpha dataproc jobs submit spark-sql

        $ gcloud beta dataproc jobs submit spark-sql
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc jobs submit flink` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | The job arguments to pass. |
| `gcloud dataproc jobs submit flink` | `--class=MAIN_CLASS` | REQUIRED FLAGS | The class containing the main method of the driver. |
| `gcloud dataproc jobs submit flink` | `--jar=MAIN_JAR` | REQUIRED FLAGS | The HCFS URI of jar file containing the driver jar. |
| `gcloud dataproc jobs submit flink` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit flink` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit flink` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit flink` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit flink` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit flink` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit flink` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit flink` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma-separated list of jar files to provide to the task manager classpaths. |
| `gcloud dataproc jobs submit flink` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit flink` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit flink` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit flink` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key=value pairs to configure Flink. |
| `gcloud dataproc jobs submit flink` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit flink` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit flink` | `--savepoint=SAVEPOINT` | OPTIONAL FLAGS | HCFS URI of the savepoint that is used to refer to the state of the previously stopped job. |
| `gcloud dataproc jobs submit hadoop` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | The arguments to pass to the driver. |
| `gcloud dataproc jobs submit hadoop` | `--class=MAIN_CLASS` | REQUIRED FLAGS | The class containing the main method of the driver. |
| `gcloud dataproc jobs submit hadoop` | `--jar=MAIN_JAR` | REQUIRED FLAGS | The HCFS URI of jar file containing the driver jar. |
| `gcloud dataproc jobs submit hadoop` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit hadoop` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit hadoop` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be provided to the job. must be one of the following file formats: .zip, .tar, .tar.gz, or .tgz. |
| `gcloud dataproc jobs submit hadoop` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit hadoop` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit hadoop` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit hadoop` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit hadoop` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit hadoop` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of file paths to be provided to the job. |
| `gcloud dataproc jobs submit hadoop` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the MR and driver classpaths. |
| `gcloud dataproc jobs submit hadoop` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit hadoop` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit hadoop` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit hadoop` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hadoop. |
| `gcloud dataproc jobs submit hadoop` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit hadoop` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit hive` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit hive` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit hive` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Hive query to execute as part of the job. |
| `gcloud dataproc jobs submit hive` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Hive script to execute as the job. |
| `gcloud dataproc jobs submit hive` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit hive` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit hive` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a single query fails. |
| `gcloud dataproc jobs submit hive` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit hive` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit hive` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the Hive and MR. |
| `gcloud dataproc jobs submit hive` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit hive` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit hive` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit hive` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Hive queries. |
| `gcloud dataproc jobs submit hive` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hive. |
| `gcloud dataproc jobs submit hive` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit hive` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit pig` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit pig` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit pig` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Pig query to execute as part of the job. |
| `gcloud dataproc jobs submit pig` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Pig script to execute as the job. |
| `gcloud dataproc jobs submit pig` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit pig` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit pig` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a single query fails. |
| `gcloud dataproc jobs submit pig` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit pig` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit pig` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit pig` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to Pig and MR. |
| `gcloud dataproc jobs submit pig` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit pig` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit pig` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit pig` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Pig queries. |
| `gcloud dataproc jobs submit pig` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Pig. |
| `gcloud dataproc jobs submit pig` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit pig` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit presto` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit presto` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit presto` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Presto query to execute. |
| `gcloud dataproc jobs submit presto` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing the Presto script to execute. |
| `gcloud dataproc jobs submit presto` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit presto` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit presto` | `--client-tags=[CLIENT_TAG,...]` | OPTIONAL FLAGS | A list of Presto client tags to attach to this query. |
| `gcloud dataproc jobs submit presto` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a query fails. |
| `gcloud dataproc jobs submit presto` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package-to-log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit presto` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit presto` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit presto` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit presto` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit presto` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit presto` | `--properties=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set Presto session properties. |
| `gcloud dataproc jobs submit presto` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit presto` | `--query-output-format=QUERY_OUTPUT_FORMAT` | OPTIONAL FLAGS | The query output display format. |
| `gcloud dataproc jobs submit presto` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit pyspark` | `PY_FILE` | POSITIONAL ARGUMENTS | Main .py file to run as the driver. |
| `gcloud dataproc jobs submit pyspark` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc jobs submit pyspark` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit pyspark` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit pyspark` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc jobs submit pyspark` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit pyspark` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit pyspark` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of key value pairs to configure driver logging, where key is a package and value is the log4j log level. |
| `gcloud dataproc jobs submit pyspark` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit pyspark` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit pyspark` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc jobs submit pyspark` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc jobs submit pyspark` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit pyspark` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit pyspark` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit pyspark` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure PySpark. |
| `gcloud dataproc jobs submit pyspark` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit pyspark` | `--py-files=[PY_FILE,...]` | OPTIONAL FLAGS | Comma separated list of Python files to be provided to the job. |
| `gcloud dataproc jobs submit pyspark` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit spark` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc jobs submit spark` | `--class=MAIN_CLASS` | REQUIRED FLAGS | The class containing the main method of the driver. |
| `gcloud dataproc jobs submit spark` | `--jar=MAIN_JAR` | REQUIRED FLAGS | The HCFS URI of jar file containing the driver jar. |
| `gcloud dataproc jobs submit spark` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit spark` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc jobs submit spark` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit spark` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit spark` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit spark` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc jobs submit spark` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc jobs submit spark` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit spark` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit spark` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure Spark. |
| `gcloud dataproc jobs submit spark` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit spark` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit spark-r` | `R_FILE` | POSITIONAL ARGUMENTS | Main .R file to run as the driver. |
| `gcloud dataproc jobs submit spark-r` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc jobs submit spark-r` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit spark-r` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark-r` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc jobs submit spark-r` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit spark-r` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit spark-r` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of key value pairs to configure driver logging, where key is a package and value is the log4j log level. |
| `gcloud dataproc jobs submit spark-r` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark-r` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark-r` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc jobs submit spark-r` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark-r` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit spark-r` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit spark-r` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure SparkR. |
| `gcloud dataproc jobs submit spark-r` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit spark-r` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs submit spark-sql` | `--cluster=CLUSTER` | REQUIRED FLAGS | The Dataproc cluster to submit the job to. |
| `gcloud dataproc jobs submit spark-sql` | `--cluster-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark-sql` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Spark SQL query to execute as part of the job. |
| `gcloud dataproc jobs submit spark-sql` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Spark SQL script to execute as the job. |
| `gcloud dataproc jobs submit spark-sql` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc jobs submit spark-sql` | `--bucket=BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to stage files in. |
| `gcloud dataproc jobs submit spark-sql` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc jobs submit spark-sql` | `--driver-required-memory-mb=DRIVER_REQUIRED_MEMORY_MB` | OPTIONAL FLAGS | The memory allocation requested by the job driver in megabytes (MB) for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark-sql` | `--driver-required-vcores=DRIVER_REQUIRED_VCORES` | OPTIONAL FLAGS | The vCPU allocation requested by the job driver for execution on the driver node group (it is used only by clusters with a driver node group). |
| `gcloud dataproc jobs submit spark-sql` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc jobs submit spark-sql` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc jobs submit spark-sql` | `--max-failures-per-hour=MAX_FAILURES_PER_HOUR` | OPTIONAL FLAGS | Specifies the maximum number of times a job can be restarted per hour in event of failure. |
| `gcloud dataproc jobs submit spark-sql` | `--max-failures-total=MAX_FAILURES_TOTAL` | OPTIONAL FLAGS | Specifies the maximum total number of times a job can be restarted after the job fails. |
| `gcloud dataproc jobs submit spark-sql` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Hive queries. |
| `gcloud dataproc jobs submit spark-sql` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hive. |
| `gcloud dataproc jobs submit spark-sql` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc jobs submit spark-sql` | `--region=REGION` | OPTIONAL FLAGS | Dataproc region to use. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `flink` / `hadoop` / `hive` / `pig` / `presto` / `pyspark` / `spark` / `spark-r` / `spark-sql` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/submit (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
