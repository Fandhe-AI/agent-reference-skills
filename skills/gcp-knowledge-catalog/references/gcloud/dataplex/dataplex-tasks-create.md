---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/tasks/create
---

# gcloud dataplex tasks create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex tasks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex tasks create - create a Dataplex task resource

SYNOPSIS
    gcloud dataplex tasks create (TASK : --lake=LAKE --location=LOCATION)
        (--execution-service-account=EXECUTION_SERVICE_ACCOUNT
          : --execution-args=[KEY=VALUE,...]
          --execution-project=EXECUTION_PROJECT --kms-key=KMS_KEY
          --max-job-execution-lifetime=MAX_JOB_EXECUTION_LIFETIME)
        ([--notebook=NOTEBOOK
          : --notebook-archive-uris=[NOTEBOOK_ARCHIVE_URIS,...]
          --notebook-file-uris=[NOTEBOOK_FILE_URIS,...]
          --notebook-batch-executors-count=NOTEBOOK_BATCH_EXECUTORS_COUNT
          --notebook-batch-max-executors-count=NOTEBOOK_BATCH_MAX_EXECUTORS_COUNT --notebook-container-image=NOTEBOOK_CONTAINER_IMAGE --notebook-container-image-java-jars=[NOTEBOOK_CONTAINER_IMAGE_JAVA_JARS,
          ...] --notebook-container-image-properties=[KEY=VALUE,...]
          --notebook-vpc-network-tags=[NOTEBOOK_VPC_NETWORK_TAGS,...]
          --notebook-vpc-network-name=NOTEBOOK_VPC_NETWORK_NAME
          | --notebook-vpc-sub-network-name=NOTEBOOK_VPC_SUB_NETWORK_NAME]
          | [(--spark-main-class=SPARK_MAIN_CLASS
          | --spark-main-jar-file-uri=SPARK_MAIN_JAR_FILE_URI
          | --spark-python-script-file=SPARK_PYTHON_SCRIPT_FILE
          | --spark-sql-script=SPARK_SQL_SCRIPT
          | --spark-sql-script-file=SPARK_SQL_SCRIPT_FILE)
          : --spark-archive-uris=[SPARK_ARCHIVE_URIS,...]
          --spark-file-uris=[SPARK_FILE_URIS,...]
          --batch-executors-count=BATCH_EXECUTORS_COUNT
          --batch-max-executors-count=BATCH_MAX_EXECUTORS_COUNT
          --container-image=CONTAINER_IMAGE
          --container-image-java-jars=[CONTAINER_IMAGE_JAVA_JARS,...]
          --container-image-properties=[KEY=VALUE,...]
          --container-image-python-packages=[CONTAINER_IMAGE_PYTHON_PACKAGES,
          ...] --vpc-network-tags=[VPC_NETWORK_TAGS,...]
          --vpc-network-name=VPC_NETWORK_NAME
          | --vpc-sub-network-name=VPC_SUB_NETWORK_NAME])
        (--trigger-type=TRIGGER_TYPE : --trigger-disabled
          --trigger-max-retires=TRIGGER_MAX_RETIRES
          --trigger-schedule=TRIGGER_SCHEDULE
          --trigger-start-time=TRIGGER_START_TIME) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Dataplex task resource.

    A task represents a user visible job that you want Dataplex to perform on a
    schedule. It encapsulates your code, your parameters and the schedule.

    This task ID must follow these rules: o Must contain only lowercase
    letters, numbers, and hyphens. o Must start with a letter. o Must end with
    a number or a letter. o Must be between 1-63 characters. o Must be unique
    within the customer project / location.

EXAMPLES
    To create a Dataplex task test-task with ON_DEMAND trigger type,
    dataplex-demo-test@test-project.iam.gserviceaccount.com as execution
    service account and gs://test-bucket/test-file.py as spark python script
    file within lake test-lake in location us-central1.

        $ gcloud dataplex tasks create test-task --location=us-central1 \
          --lake=test-lake \
          --execution-service-account=dataplex-demo-test@test-project.iam.gserviceaccount.com \
            --spark-python-script-file=gs://test-bucket/test-file.py \
            --trigger-type=ON_DEMAND \
            --project=PROJECT_ID

    To create a Dataplex task test-task with RECURRING trigger type starting
    every hour at minute 0,
    dataplex-demo-test@test-project.iam.gserviceaccount.com as execution
    service account and gs://test-bucket/test-file.py as spark python script
    file within lake test-lake in location us-central1.

        $ gcloud dataplex tasks create test-task --location=us-central1 \
            --lake=test-lake \
            --execution-service-account=dataplex-demo-test@test-project.iam.gserviceaccount.com \
            --spark-python-script-file=gs://test-bucket/test-file.py \
            --trigger-type=RECURRING --trigger-schedule="0 * * * *" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Task resource - Arguments and flags that specify the Dataplex Task you
     want to create. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument task on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TASK
          ID of the task or fully qualified identifier for the task.

          To set the task attribute:
          + provide the argument task on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --lake=LAKE
          Identifier of the Dataplex lake resource.

          To set the lake attribute:
          + provide the argument task on the command line with a fully
            specified name;
          + provide the argument --lake on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument task on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     Spec related to how a task is executed.

     This must be specified.

       --execution-service-account=EXECUTION_SERVICE_ACCOUNT
          Service account to use to execute a task.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --execution-args=[KEY=VALUE,...]
          The arguments to pass to the task. The args can use placeholders of
          the format ${placeholder} as part of key/value string. These will be
          interpolated before passing the args to the driver. Currently
          supported placeholders:
          + ${task_id}
          + ${job_time} To pass positional args, set the key as TASK_ARGS.
            The value should be a comma-separated string of all the positional
            arguments. See
            https://cloud.google.com/sdk/gcloud/reference/topic/escaping for
            details on using a delimiter other than a comma. In case of other
            keys being present in the args, then TASK_ARGS will be passed as
            the last argument.

       --execution-project=EXECUTION_PROJECT
          The project in which jobs are run. By default, the project containing
          the Lake is used. If a project is provided, the
          --execution-service-account must belong to this same project.

       --kms-key=KMS_KEY
          The Cloud KMS key to use for encryption, of the form:
          projects/{project_number}/locations/{location_id}/keyRings/{key-ring-name}/cryptoKeys/{key-name}

       --max-job-execution-lifetime=MAX_JOB_EXECUTION_LIFETIME
          The maximum duration before the job execution expires.

     Select which task you want to schedule and provide the required arguments
     for the task. The 2 types of tasks supported are:-
      * spark tasks
      * notebook tasks

     Exactly one of these must be specified:

       Config related to running custom notebook tasks.

       --notebook=NOTEBOOK
          Path to input notebook. This can be the Google Cloud Storage URI of
          the notebook file or the path to a Notebook Content. The execution
          args are accessible as environment variables (TASK_key=value).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --notebook-archive-uris=[NOTEBOOK_ARCHIVE_URIS,...]
          Google Cloud Storage URIs of archives to be extracted into the
          working directory of each executor. Supported file types: .jar, .tar,
          .tar.gz, .tgz, and .zip.

       --notebook-file-uris=[NOTEBOOK_FILE_URIS,...]
          Google Cloud Storage URIs of files to be placed in the working
          directory of each executor.

       Compute resources needed for a Task when using Dataproc Serverless.

       --notebook-batch-executors-count=NOTEBOOK_BATCH_EXECUTORS_COUNT
          Total number of job executors.

       --notebook-batch-max-executors-count=NOTEBOOK_BATCH_MAX_EXECUTORS_COUNT
          Max configurable executors. If max_executors_count > executors_count,
          then auto-scaling is enabled.

       Container Image Runtime Configuration.

       --notebook-container-image=NOTEBOOK_CONTAINER_IMAGE
          Optional custom container image for the job.

       --notebook-container-image-java-jars=[NOTEBOOK_CONTAINER_IMAGE_JAVA_JARS,...]
          A list of Java JARS to add to the classpath. Valid input includes
          Cloud Storage URIs to Jar binaries. For example,
          gs://bucket-name/my/path/to/file.jar

       --notebook-container-image-properties=[KEY=VALUE,...]
          The properties to set on daemon config files. Property keys are
          specified in prefix:property format, for example core:hadoop.tmp.dir.
          For more information, see Cluster properties
          (https://cloud.google.com/dataproc/docs/concepts/cluster-properties)

       Cloud VPC Network used to run the infrastructure.

       --notebook-vpc-network-tags=[NOTEBOOK_VPC_NETWORK_TAGS,...]
          List of network tags to apply to the job.

       The Cloud VPC network identifier.

       At most one of these can be specified:

         --notebook-vpc-network-name=NOTEBOOK_VPC_NETWORK_NAME
            The Cloud VPC network in which the job is run. By default, the
            Cloud VPC network named Default within the project is used.

         --notebook-vpc-sub-network-name=NOTEBOOK_VPC_SUB_NETWORK_NAME
            The Cloud VPC sub-network in which the job is run.

       Config related to running custom Spark tasks.

       --spark-archive-uris=[SPARK_ARCHIVE_URIS,...]
          Google Cloud Storage URIs of archives to be extracted into the
          working directory of each executor. Supported file types: .jar, .tar,
          .tar.gz, .tgz, and .zip.

       --spark-file-uris=[SPARK_FILE_URIS,...]
          Google Cloud Storage URIs of files to be placed in the working
          directory of each executor.

       The specification of the main method to call to drive the job. Specify
       either the jar file that contains the main class or the main class name.

       Exactly one of these must be specified:

         --spark-main-class=SPARK_MAIN_CLASS
            The name of the driver's main class. The jar file that contains the
            class must be in the default CLASSPATH or specified in
            jar_file_uris. The execution args are passed in as a sequence of
            named process arguments (--key=value).

         --spark-main-jar-file-uri=SPARK_MAIN_JAR_FILE_URI
            The Google Cloud Storage URI of the jar file that contains the main
            class. The execution args are passed in as a sequence of named
            process arguments (--key=value).

         --spark-python-script-file=SPARK_PYTHON_SCRIPT_FILE
            The Google Cloud Storage URI of the main Python file to use as the
            driver. Must be a .py file.

         --spark-sql-script=SPARK_SQL_SCRIPT
            The SQL query text.

         --spark-sql-script-file=SPARK_SQL_SCRIPT_FILE
            A reference to a query file. This can be the Google Cloud Storage
            URI of the query file or it can the path to a SqlScript Content.

       Compute resources needed for a Task when using Dataproc Serverless.

       --batch-executors-count=BATCH_EXECUTORS_COUNT
          Total number of job executors.

       --batch-max-executors-count=BATCH_MAX_EXECUTORS_COUNT
          Max configurable executors. If max_executors_count > executors_count,
          then auto-scaling is enabled.

       Container Image Runtime Configuration.

       --container-image=CONTAINER_IMAGE
          Optional custom container image for the job.

       --container-image-java-jars=[CONTAINER_IMAGE_JAVA_JARS,...]
          A list of Java JARS to add to the classpath. Valid input includes
          Cloud Storage URIs to Jar binaries. For example,
          gs://bucket-name/my/path/to/file.jar

       --container-image-properties=[KEY=VALUE,...]
          The properties to set on daemon config files. Property keys are
          specified in prefix:property format, for example core:hadoop.tmp.dir.
          For more information, see Cluster properties
          (https://cloud.google.com/dataproc/docs/concepts/cluster-properties)

       --container-image-python-packages=[CONTAINER_IMAGE_PYTHON_PACKAGES,...]
          A list of python packages to be installed. Valid formats include
          Cloud Storage URI to a PIP installable library. For example,
          gs://bucket-name/my/path/to/lib.tar.gz

       Cloud VPC Network used to run the infrastructure.

       --vpc-network-tags=[VPC_NETWORK_TAGS,...]
          List of network tags to apply to the job.

       The Cloud VPC network identifier.

       At most one of these can be specified:

         --vpc-network-name=VPC_NETWORK_NAME
            The Cloud VPC network in which the job is run. By default, the
            Cloud VPC network named Default within the project is used.

         --vpc-sub-network-name=VPC_SUB_NETWORK_NAME
            The Cloud VPC sub-network in which the job is run.

     Spec related to Dataplex task scheduling and frequency settings.

     This must be specified.

       --trigger-type=TRIGGER_TYPE
          Trigger type of the user-specified Dataplex Task. TRIGGER_TYPE must
          be one of:

           on-demand
              The ON_DEMAND trigger type runs the Dataplex task one time
              shortly after task creation.

           recurring
              The RECURRING trigger type makes the task scheduled to run
              periodically.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --trigger-disabled
          Prevent the task from executing. This does not cancel already running
          tasks. It is intended to temporarily disable RECURRING tasks.

       --trigger-max-retires=TRIGGER_MAX_RETIRES
          Number of retry attempts before aborting. Set to zero to never
          attempt to retry a failed task.

       --trigger-schedule=TRIGGER_SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) for running tasks
          periodically.

       --trigger-start-time=TRIGGER_START_TIME
          The first run of the task begins after this time. If not specified,
          an ON_DEMAND task runs when it is submitted and a RECURRING task runs
          based on the trigger schedule.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the Dataplex task.

     --display-name=DISPLAY_NAME
        Display name of the Dataplex task.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex tasks create
```

### gcloud alpha dataplex tasks create

```text
NAME
    gcloud alpha dataplex tasks create - create a Dataplex task resource

SYNOPSIS
    gcloud alpha dataplex tasks create (TASK : --lake=LAKE --location=LOCATION)
        (--execution-service-account=EXECUTION_SERVICE_ACCOUNT
          : --execution-args=[KEY=VALUE,...]
          --execution-project=EXECUTION_PROJECT --kms-key=KMS_KEY
          --max-job-execution-lifetime=MAX_JOB_EXECUTION_LIFETIME)
        ([--notebook=NOTEBOOK
          : --notebook-archive-uris=[NOTEBOOK_ARCHIVE_URIS,...]
          --notebook-file-uris=[NOTEBOOK_FILE_URIS,...]
          --notebook-batch-executors-count=NOTEBOOK_BATCH_EXECUTORS_COUNT
          --notebook-batch-max-executors-count=NOTEBOOK_BATCH_MAX_EXECUTORS_COUNT --notebook-container-image=NOTEBOOK_CONTAINER_IMAGE --notebook-container-image-java-jars=[NOTEBOOK_CONTAINER_IMAGE_JAVA_JARS,
          ...] --notebook-container-image-properties=[KEY=VALUE,...]
          --notebook-vpc-network-tags=[NOTEBOOK_VPC_NETWORK_TAGS,...]
          --notebook-vpc-network-name=NOTEBOOK_VPC_NETWORK_NAME
          | --notebook-vpc-sub-network-name=NOTEBOOK_VPC_SUB_NETWORK_NAME]
          | [(--spark-main-class=SPARK_MAIN_CLASS
          | --spark-main-jar-file-uri=SPARK_MAIN_JAR_FILE_URI
          | --spark-python-script-file=SPARK_PYTHON_SCRIPT_FILE
          | --spark-sql-script=SPARK_SQL_SCRIPT
          | --spark-sql-script-file=SPARK_SQL_SCRIPT_FILE)
          : --spark-archive-uris=[SPARK_ARCHIVE_URIS,...]
          --spark-file-uris=[SPARK_FILE_URIS,...]
          --batch-executors-count=BATCH_EXECUTORS_COUNT
          --batch-max-executors-count=BATCH_MAX_EXECUTORS_COUNT
          --container-image=CONTAINER_IMAGE
          --container-image-java-jars=[CONTAINER_IMAGE_JAVA_JARS,...]
          --container-image-properties=[KEY=VALUE,...]
          --container-image-python-packages=[CONTAINER_IMAGE_PYTHON_PACKAGES,
          ...] --vpc-network-tags=[VPC_NETWORK_TAGS,...]
          --vpc-network-name=VPC_NETWORK_NAME
          | --vpc-sub-network-name=VPC_SUB_NETWORK_NAME])
        (--trigger-type=TRIGGER_TYPE : --trigger-disabled
          --trigger-max-retires=TRIGGER_MAX_RETIRES
          --trigger-schedule=TRIGGER_SCHEDULE
          --trigger-start-time=TRIGGER_START_TIME) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex tasks create` | `TASK` | POSITIONAL ARGUMENTS | ID of the task or fully qualified identifier for the task. |
| `gcloud dataplex tasks create` | `--lake=LAKE` | POSITIONAL ARGUMENTS | Identifier of the Dataplex lake resource. |
| `gcloud dataplex tasks create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex tasks create` | `--execution-service-account=EXECUTION_SERVICE_ACCOUNT` | REQUIRED FLAGS | Service account to use to execute a task. |
| `gcloud dataplex tasks create` | `--execution-args=[KEY=VALUE,...]` | REQUIRED FLAGS | The arguments to pass to the task. |
| `gcloud dataplex tasks create` | `--execution-project=EXECUTION_PROJECT` | REQUIRED FLAGS | The project in which jobs are run. |
| `gcloud dataplex tasks create` | `--kms-key=KMS_KEY` | REQUIRED FLAGS | The Cloud KMS key to use for encryption, of the form: projects/{project\_number}/locations/{location\_id}/keyRings/{key-ring-name}/cryptoKeys/{key-name} |
| `gcloud dataplex tasks create` | `--max-job-execution-lifetime=MAX_JOB_EXECUTION_LIFETIME` | REQUIRED FLAGS | The maximum duration before the job execution expires. |
| `gcloud dataplex tasks create` | `--notebook=NOTEBOOK` | REQUIRED FLAGS | Path to input notebook. |
| `gcloud dataplex tasks create` | `--notebook-archive-uris=[NOTEBOOK_ARCHIVE_URIS,...]` | REQUIRED FLAGS | Google Cloud Storage URIs of archives to be extracted into the working directory of each executor. |
| `gcloud dataplex tasks create` | `--notebook-file-uris=[NOTEBOOK_FILE_URIS,...]` | REQUIRED FLAGS | Google Cloud Storage URIs of files to be placed in the working directory of each executor. |
| `gcloud dataplex tasks create` | `--notebook-batch-executors-count=NOTEBOOK_BATCH_EXECUTORS_COUNT` | REQUIRED FLAGS | Total number of job executors. |
| `gcloud dataplex tasks create` | `--notebook-batch-max-executors-count=NOTEBOOK_BATCH_MAX_EXECUTORS_COUNT` | REQUIRED FLAGS | Max configurable executors. |
| `gcloud dataplex tasks create` | `--notebook-container-image=NOTEBOOK_CONTAINER_IMAGE` | REQUIRED FLAGS | Optional custom container image for the job. |
| `gcloud dataplex tasks create` | `--notebook-container-image-java-jars=[NOTEBOOK_CONTAINER_IMAGE_JAVA_JARS,...]` | REQUIRED FLAGS | A list of Java JARS to add to the classpath. |
| `gcloud dataplex tasks create` | `--notebook-container-image-properties=[KEY=VALUE,...]` | REQUIRED FLAGS | The properties to set on daemon config files. |
| `gcloud dataplex tasks create` | `--notebook-vpc-network-tags=[NOTEBOOK_VPC_NETWORK_TAGS,...]` | REQUIRED FLAGS | List of network tags to apply to the job. |
| `gcloud dataplex tasks create` | `--notebook-vpc-network-name=NOTEBOOK_VPC_NETWORK_NAME` | REQUIRED FLAGS | The Cloud VPC network in which the job is run. |
| `gcloud dataplex tasks create` | `--notebook-vpc-sub-network-name=NOTEBOOK_VPC_SUB_NETWORK_NAME` | REQUIRED FLAGS | The Cloud VPC sub-network in which the job is run. |
| `gcloud dataplex tasks create` | `--spark-archive-uris=[SPARK_ARCHIVE_URIS,...]` | REQUIRED FLAGS | Google Cloud Storage URIs of archives to be extracted into the working directory of each executor. |
| `gcloud dataplex tasks create` | `--spark-file-uris=[SPARK_FILE_URIS,...]` | REQUIRED FLAGS | Google Cloud Storage URIs of files to be placed in the working directory of each executor. |
| `gcloud dataplex tasks create` | `--spark-main-class=SPARK_MAIN_CLASS` | REQUIRED FLAGS | The name of the driver's main class. |
| `gcloud dataplex tasks create` | `--spark-main-jar-file-uri=SPARK_MAIN_JAR_FILE_URI` | REQUIRED FLAGS | The Google Cloud Storage URI of the jar file that contains the main class. |
| `gcloud dataplex tasks create` | `--spark-python-script-file=SPARK_PYTHON_SCRIPT_FILE` | REQUIRED FLAGS | The Google Cloud Storage URI of the main Python file to use as the driver. |
| `gcloud dataplex tasks create` | `--spark-sql-script=SPARK_SQL_SCRIPT` | REQUIRED FLAGS | The SQL query text. |
| `gcloud dataplex tasks create` | `--spark-sql-script-file=SPARK_SQL_SCRIPT_FILE` | REQUIRED FLAGS | A reference to a query file. |
| `gcloud dataplex tasks create` | `--batch-executors-count=BATCH_EXECUTORS_COUNT` | REQUIRED FLAGS | Total number of job executors. |
| `gcloud dataplex tasks create` | `--batch-max-executors-count=BATCH_MAX_EXECUTORS_COUNT` | REQUIRED FLAGS | Max configurable executors. |
| `gcloud dataplex tasks create` | `--container-image=CONTAINER_IMAGE` | REQUIRED FLAGS | Optional custom container image for the job. |
| `gcloud dataplex tasks create` | `--container-image-java-jars=[CONTAINER_IMAGE_JAVA_JARS,...]` | REQUIRED FLAGS | A list of Java JARS to add to the classpath. |
| `gcloud dataplex tasks create` | `--container-image-properties=[KEY=VALUE,...]` | REQUIRED FLAGS | The properties to set on daemon config files. |
| `gcloud dataplex tasks create` | `--container-image-python-packages=[CONTAINER_IMAGE_PYTHON_PACKAGES,...]` | REQUIRED FLAGS | A list of python packages to be installed. |
| `gcloud dataplex tasks create` | `--vpc-network-tags=[VPC_NETWORK_TAGS,...]` | REQUIRED FLAGS | List of network tags to apply to the job. |
| `gcloud dataplex tasks create` | `--vpc-network-name=VPC_NETWORK_NAME` | REQUIRED FLAGS | The Cloud VPC network in which the job is run. |
| `gcloud dataplex tasks create` | `--vpc-sub-network-name=VPC_SUB_NETWORK_NAME` | REQUIRED FLAGS | The Cloud VPC sub-network in which the job is run. |
| `gcloud dataplex tasks create` | `--trigger-type=TRIGGER_TYPE` | REQUIRED FLAGS | Trigger type of the user-specified Dataplex Task. |
| `gcloud dataplex tasks create` | `--trigger-disabled` | REQUIRED FLAGS | Prevent the task from executing. |
| `gcloud dataplex tasks create` | `--trigger-max-retires=TRIGGER_MAX_RETIRES` | REQUIRED FLAGS | Number of retry attempts before aborting. |
| `gcloud dataplex tasks create` | `--trigger-schedule=TRIGGER_SCHEDULE` | REQUIRED FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) for running tasks periodically. |
| `gcloud dataplex tasks create` | `--trigger-start-time=TRIGGER_START_TIME` | REQUIRED FLAGS | The first run of the task begins after this time. |
| `gcloud dataplex tasks create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex tasks create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the Dataplex task. |
| `gcloud dataplex tasks create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the Dataplex task. |
| `gcloud dataplex tasks create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/tasks/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
