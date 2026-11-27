---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/add-job
---

# gcloud dataproc workflow-templates add-job (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc workflow-templates add-job hadoop

Adapted (not in the official docs): in this help text, the `hadoop` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job hadoop - add a hadoop job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job hadoop --step-id=STEP_ID
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]

DESCRIPTION
    Add a hadoop job to the workflow template.

EXAMPLES
    To add a Hadoop job executing 'my-jar' jar driver with 'my-class'
    containing the main method to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id' ,
    run:

        $ gcloud dataproc workflow-templates add-job hadoop \
            --step-id=my-step_id --class=my-class --jar=my-jar.jar \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [-- JOB_ARGS ...]
        The arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --class=MAIN_CLASS
          The class containing the main method of the driver. Must be in a
          provided jar or jar that is already on the classpath

       --jar=MAIN_JAR
          The HCFS URI of jar file containing the driver jar.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be provided to the job. must be one
        of the following file formats: .zip, .tar, .tar.gz, or .tgz.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job hadoop

        $ gcloud beta dataproc workflow-templates add-job hadoop
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud dataproc workflow-templates add-job hadoop \
    --step-id=my-step_id \
    --class=my-class \
    --jars=my-jar.jar \
    --workflow-template=WORKFLOW_TEMPLATE_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud dataproc workflow-templates add-job hive

Adapted (not in the official docs): in this help text, the `hive` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job hive - add a Hive job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job hive --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a Hive job to the workflow template.

EXAMPLES
    To add a Hive job executing query 'QUERY' to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id' ,
    run:

        $ gcloud dataproc workflow-templates add-job hive \
            --step-id=my-step_id -e=QUERY \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Hive query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Hive script to execute as the job.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --continue-on-failure
        Whether to continue if a single query fails.

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the Hive and MR.
        May contain UDFs.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job hive

        $ gcloud beta dataproc workflow-templates add-job hive
```

### gcloud dataproc workflow-templates add-job pig

Adapted (not in the official docs): in this help text, the `pig` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job pig - add a Pig job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job pig --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a Pig job to the workflow template.

EXAMPLES
    To add a Pig job executing query 'QUERY' to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id' ,
    run:

        $ gcloud dataproc workflow-templates add-job pig \
            --step-id=my-step_id -e=QUERY \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Pig query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Pig script to execute as the job.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --continue-on-failure
        Whether to continue if a single query fails.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to Pig and MR. May
        contain UDFs.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job pig

        $ gcloud beta dataproc workflow-templates add-job pig
```

### gcloud dataproc workflow-templates add-job presto

Adapted (not in the official docs): in this help text, the `presto` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job presto - add a Presto job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job presto --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a Presto job to the workflow template.

EXAMPLES
    To add a Presto job that executes query 'QUERY' to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id',

    run:

        $ gcloud dataproc workflow-templates add-job presto \
            --step-id=my-step_id -e=QUERY \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Presto query to execute.

       --file=FILE, -f FILE
          HCFS URI of file containing the Presto script to execute.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --client-tags=[CLIENT_TAG,...]
        A list of Presto client tags to attach to this query.

     --continue-on-failure
        Whether to continue if a query fails.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package-to-log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job presto

        $ gcloud beta dataproc workflow-templates add-job presto
```

### gcloud dataproc workflow-templates add-job pyspark

Adapted (not in the official docs): in this help text, the `pyspark` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job pyspark - add a PySpark job to
        the workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job pyspark PY_FILE
        --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--py-files=[PY_FILE,...]] [--start-after=STEP_ID,[STEP_ID,...]]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]

DESCRIPTION
    Add a PySpark job to the workflow template.

EXAMPLES
    To add a PySpark job with archives 'archive1.tgz' and 'archive2.zip' to a
    the workflow template 'WORKFLOW_TEMPLATE_ID' in region 'us-central1' with
    step-id 'my-step-id', run:

        $ gcloud dataproc workflow-templates add-job pyspark \
            --step-id=my-step_id --archives="archive1.tgz,archive2.zip" \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PY_FILE
        Main .py file to run as the driver.

     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of key value pairs to configure driver logging, where key is a
        package and value is the log4j log level. For example:
        root=FATAL,com.example=INFO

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job pyspark

        $ gcloud beta dataproc workflow-templates add-job pyspark
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud dataproc workflow-templates add-job pyspark PY_FILE \
    --step-id=my-step_id \
    --archives="archive1.tgz,archive2.zip" \
    --workflow-template=WORKFLOW_TEMPLATE_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud dataproc workflow-templates add-job spark

Adapted (not in the official docs): in this help text, the `spark` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job spark - add a Spark job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job spark --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]]
        [--class=MAIN_CLASS --jar=MAIN_JAR] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]

DESCRIPTION
    Add a Spark job to the workflow template.

EXAMPLES
    To add a Spark job with files 'file1' and 'file2' to a the workflow
    template 'WORKFLOW_TEMPLATE_ID' in region 'us-central1' with step-id
    'my-step-id' , run:

        $ gcloud dataproc workflow-templates add-job spark \
            --step-id=my-step_id --files="file1,file2" \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

     --class=MAIN_CLASS
        The class containing the main method of the driver. Must be in a
        provided jar or jar that is already on the classpath

     --jar=MAIN_JAR
        The HCFS URI of jar file containing the driver jar.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job spark

        $ gcloud beta dataproc workflow-templates add-job spark
```

### gcloud dataproc workflow-templates add-job spark-r

Adapted (not in the official docs): in this help text, the `spark-r` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job spark-r - add a SparkR job to
        the workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job spark-r R_FILE --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]

DESCRIPTION
    Add a SparkR job to the workflow template.

EXAMPLES
    To add a SparkR job executing file 'test.r' to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id' ,
    run:

        $ gcloud dataproc workflow-templates add-job spark-r test.r \
            --step-id=my-step_id --workflow-template=WORKFLOW_TEMPLATE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     R_FILE
        Main .R file to run as the driver.

     [-- JOB_ARGS ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARGS on the right.

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Comma separated list of archives to be extracted into the working
        directory of each executor. Must be one of the following file formats:
        .zip, .tar, .tar.gz, or .tgz.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        List of key value pairs to configure driver logging, where key is a
        package and value is the log4j log level. For example:
        root=FATAL,com.example=INFO

     --files=[FILE,...]
        Comma separated list of files to be placed in the working directory of
        both the app driver and executors.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job spark-r

        $ gcloud beta dataproc workflow-templates add-job spark-r
```

### gcloud dataproc workflow-templates add-job spark-sql

Adapted (not in the official docs): in this help text, the `spark-sql` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job spark-sql - add a SparkSql job
        to the workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job spark-sql --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a SparkSql job to the workflow template.

EXAMPLES
    To add a SparkSql job executing query 'QUERY' to a the workflow template
    'my-workflow-template' in region 'us-central1' with step-id 'my-step-id' ,
    run:

        $ gcloud dataproc workflow-templates add-job spark-sql \
            --step-id=my-step_id -e=QUERY \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Spark SQL query to execute as part of the job.

       --file=FILE, -f FILE
          HCFS URI of file containing Spark SQL script to execute as the job.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package to log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --jars=[JAR,...]
        Comma separated list of jar files to be provided to the executor and
        driver classpaths. May contain UDFs.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job spark-sql

        $ gcloud beta dataproc workflow-templates add-job spark-sql
```

### gcloud dataproc workflow-templates add-job trino

Adapted (not in the official docs): in this help text, the `trino` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates add-job trino - add a Trino job to the
        workflow template

SYNOPSIS
    gcloud dataproc workflow-templates add-job trino --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a Trino job to the workflow template.

EXAMPLES
    To add a Trino job that executes 'QUERY' to the workflow template
    'my-workflow-template' in the 'us-central1' region with 'my-step-id',

    run:

        $ gcloud dataproc workflow-templates add-job trino \
            --step-id=my-step_id -e=QUERY \
            --workflow-template=WORKFLOW_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --step-id=STEP_ID
        The step ID of the job in the workflow template.

     Exactly one of these must be specified:

       --execute=QUERY, -e QUERY
          A Trino query to execute.

       --file=FILE, -f FILE
          HCFS URI of file containing the Trino script to execute.

     Template resource - The name of the workflow template to add job to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --workflow-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --workflow-template=WORKFLOW_TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --workflow-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --workflow-template on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --client-tags=[CLIENT_TAG,...]
        A list of Trino client tags to attach to this query.

     --continue-on-failure
        Whether to continue if a query fails.

     --driver-log-levels=[PACKAGE=LEVEL,...]
        A list of package-to-log4j log level pairs to configure driver logging.
        For example: root=FATAL,com.example=INFO

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     --start-after=STEP_ID,[STEP_ID,...]
        (Optional) List of step IDs to start this job after.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates add-job trino

        $ gcloud beta dataproc workflow-templates add-job trino
```

### gcloud beta dataproc workflow-templates add-job hadoop

```text
NAME
    gcloud beta dataproc workflow-templates add-job hadoop - add a hadoop job
        to the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job hadoop --step-id=STEP_ID
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud beta dataproc workflow-templates add-job hive

```text
NAME
    gcloud beta dataproc workflow-templates add-job hive - add a Hive job to
        the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job hive --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc workflow-templates add-job pig

```text
NAME
    gcloud beta dataproc workflow-templates add-job pig - add a Pig job to the
        workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job pig --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc workflow-templates add-job presto

```text
NAME
    gcloud beta dataproc workflow-templates add-job presto - add a Presto job
        to the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job presto --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc workflow-templates add-job pyspark

```text
NAME
    gcloud beta dataproc workflow-templates add-job pyspark - add a PySpark job
        to the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job pyspark PY_FILE
        --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--py-files=[PY_FILE,...]] [--start-after=STEP_ID,[STEP_ID,...]]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

### gcloud beta dataproc workflow-templates add-job spark

```text
NAME
    gcloud beta dataproc workflow-templates add-job spark - add a Spark job to
        the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job spark --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]]
        [--class=MAIN_CLASS --jar=MAIN_JAR] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud beta dataproc workflow-templates add-job spark-r

```text
NAME
    gcloud beta dataproc workflow-templates add-job spark-r - add a SparkR job
        to the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job spark-r R_FILE
        --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud beta dataproc workflow-templates add-job spark-sql

```text
NAME
    gcloud beta dataproc workflow-templates add-job spark-sql - add a SparkSql
        job to the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job spark-sql --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc workflow-templates add-job trino

```text
NAME
    gcloud beta dataproc workflow-templates add-job trino - add a Trino job to
        the workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates add-job trino --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates add-job hadoop

```text
NAME
    gcloud alpha dataproc workflow-templates add-job hadoop - add a hadoop job
        to the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job hadoop --step-id=STEP_ID
        (--class=MAIN_CLASS | --jar=MAIN_JAR)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud alpha dataproc workflow-templates add-job hive

```text
NAME
    gcloud alpha dataproc workflow-templates add-job hive - add a Hive job to
        the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job hive --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates add-job pig

```text
NAME
    gcloud alpha dataproc workflow-templates add-job pig - add a Pig job to the
        workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job pig --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--continue-on-failure] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--params=[PARAM=VALUE,...]] [--properties=[PROPERTY=VALUE,...]]
        [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates add-job presto

```text
NAME
    gcloud alpha dataproc workflow-templates add-job presto - add a Presto job
        to the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job presto --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates add-job pyspark

```text
NAME
    gcloud alpha dataproc workflow-templates add-job pyspark - add a PySpark
        job to the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job pyspark PY_FILE
        --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--py-files=[PY_FILE,...]] [--start-after=STEP_ID,[STEP_ID,...]]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARGS ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc workflow-templates add-job hadoop` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | The arguments to pass to the driver. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--class=MAIN_CLASS` | REQUIRED FLAGS | The class containing the main method of the driver. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--jar=MAIN_JAR` | REQUIRED FLAGS | The HCFS URI of jar file containing the driver jar. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be provided to the job. must be one of the following file formats: .zip, .tar, .tar.gz, or .tgz. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of file paths to be provided to the job. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the MR and driver classpaths. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hadoop. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job hadoop` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job hive` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job hive` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Hive query to execute as part of the job. |
| `gcloud dataproc workflow-templates add-job hive` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Hive script to execute as the job. |
| `gcloud dataproc workflow-templates add-job hive` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job hive` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job hive` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a single query fails. |
| `gcloud dataproc workflow-templates add-job hive` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the Hive and MR. |
| `gcloud dataproc workflow-templates add-job hive` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job hive` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Hive queries. |
| `gcloud dataproc workflow-templates add-job hive` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hive. |
| `gcloud dataproc workflow-templates add-job hive` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job hive` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job pig` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job pig` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Pig query to execute as part of the job. |
| `gcloud dataproc workflow-templates add-job pig` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Pig script to execute as the job. |
| `gcloud dataproc workflow-templates add-job pig` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job pig` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job pig` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a single query fails. |
| `gcloud dataproc workflow-templates add-job pig` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job pig` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to Pig and MR. |
| `gcloud dataproc workflow-templates add-job pig` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job pig` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Pig queries. |
| `gcloud dataproc workflow-templates add-job pig` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Pig. |
| `gcloud dataproc workflow-templates add-job pig` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job pig` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job presto` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job presto` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Presto query to execute. |
| `gcloud dataproc workflow-templates add-job presto` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing the Presto script to execute. |
| `gcloud dataproc workflow-templates add-job presto` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job presto` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job presto` | `--client-tags=[CLIENT_TAG,...]` | OPTIONAL FLAGS | A list of Presto client tags to attach to this query. |
| `gcloud dataproc workflow-templates add-job presto` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a query fails. |
| `gcloud dataproc workflow-templates add-job presto` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package-to-log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job presto` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job presto` | `--properties=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set Presto session properties. |
| `gcloud dataproc workflow-templates add-job presto` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job presto` | `--query-output-format=QUERY_OUTPUT_FORMAT` | OPTIONAL FLAGS | The query output display format. |
| `gcloud dataproc workflow-templates add-job presto` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job pyspark` | `PY_FILE` | POSITIONAL ARGUMENTS | Main .py file to run as the driver. |
| `gcloud dataproc workflow-templates add-job pyspark` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of key value pairs to configure driver logging, where key is a package and value is the log4j log level. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure PySpark. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--py-files=[PY_FILE,...]` | OPTIONAL FLAGS | Comma separated list of Python files to be provided to the job. |
| `gcloud dataproc workflow-templates add-job pyspark` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job spark` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc workflow-templates add-job spark` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job spark` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job spark` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job spark` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc workflow-templates add-job spark` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job spark` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc workflow-templates add-job spark` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc workflow-templates add-job spark` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job spark` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure Spark. |
| `gcloud dataproc workflow-templates add-job spark` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job spark` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job spark` | `--class=MAIN_CLASS` | OPTIONAL FLAGS | The class containing the main method of the driver. |
| `gcloud dataproc workflow-templates add-job spark` | `--jar=MAIN_JAR` | OPTIONAL FLAGS | The HCFS URI of jar file containing the driver jar. |
| `gcloud dataproc workflow-templates add-job spark-r` | `R_FILE` | POSITIONAL ARGUMENTS | Main .R file to run as the driver. |
| `gcloud dataproc workflow-templates add-job spark-r` | `[-- JOB_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Comma separated list of archives to be extracted into the working directory of each executor. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | List of key value pairs to configure driver logging, where key is a package and value is the log4j log level. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--files=[FILE,...]` | OPTIONAL FLAGS | Comma separated list of files to be placed in the working directory of both the app driver and executors. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | List of key value pairs to configure SparkR. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job spark-r` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Spark SQL query to execute as part of the job. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing Spark SQL script to execute as the job. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package to log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma separated list of jar files to be provided to the executor and driver classpaths. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--params=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set variables in the Hive queries. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to configure Hive. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job spark-sql` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |
| `gcloud dataproc workflow-templates add-job trino` | `--step-id=STEP_ID` | REQUIRED FLAGS | The step ID of the job in the workflow template. |
| `gcloud dataproc workflow-templates add-job trino` | `--execute=QUERY, -e QUERY` | REQUIRED FLAGS | A Trino query to execute. |
| `gcloud dataproc workflow-templates add-job trino` | `--file=FILE, -f FILE` | REQUIRED FLAGS | HCFS URI of file containing the Trino script to execute. |
| `gcloud dataproc workflow-templates add-job trino` | `--workflow-template=WORKFLOW_TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates add-job trino` | `--region=REGION` | REQUIRED FLAGS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates add-job trino` | `--client-tags=[CLIENT_TAG,...]` | OPTIONAL FLAGS | A list of Trino client tags to attach to this query. |
| `gcloud dataproc workflow-templates add-job trino` | `--continue-on-failure` | OPTIONAL FLAGS | Whether to continue if a query fails. |
| `gcloud dataproc workflow-templates add-job trino` | `--driver-log-levels=[PACKAGE=LEVEL,...]` | OPTIONAL FLAGS | A list of package-to-log4j log level pairs to configure driver logging. |
| `gcloud dataproc workflow-templates add-job trino` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc workflow-templates add-job trino` | `--properties=[PARAM=VALUE,...]` | OPTIONAL FLAGS | A list of key value pairs to set Trino session properties. |
| `gcloud dataproc workflow-templates add-job trino` | `--properties-file=PROPERTIES_FILE` | OPTIONAL FLAGS | Path to a local file or a file in a Cloud Storage bucket containing configuration properties for the job. |
| `gcloud dataproc workflow-templates add-job trino` | `--query-output-format=QUERY_OUTPUT_FORMAT` | OPTIONAL FLAGS | The query output display format. |
| `gcloud dataproc workflow-templates add-job trino` | `--start-after=STEP_ID,[STEP_ID,...]` | OPTIONAL FLAGS | (Optional) List of step IDs to start this job after. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `hadoop` / `hive` / `pig` / `presto` / `pyspark` / `spark` / `spark-r` / `spark-sql` / `trino` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WORKFLOW_TEMPLATE_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the Hadoop example passes both `--class` and `--jar`, which the SYNOPSIS makes mutually exclusive (`(--class=MAIN_CLASS | --jar=MAIN_JAR)`; gcloud 593.0.0: "Exactly one of (--class | --jar) must be specified."). The text runs the main method of `my-class` from `my-jar`, so the runnable form passes the class with `--class` and the jar with `--jars` (the jar files on the classpath).
- Corrected from the official docs (runnable form only; the help text above is verbatim): the PySpark example gives no main Python file, but the SYNOPSIS requires the `PY_FILE` positional argument (gcloud 593.0.0: "argument PY_FILE: Must be specified."); the runnable form adds `PY_FILE` (replace it with the main `.py` file of the job).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/add-job (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
