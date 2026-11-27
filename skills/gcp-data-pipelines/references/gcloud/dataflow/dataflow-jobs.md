---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs
---

# gcloud dataflow jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataflow jobs archive

Adapted (not in the official docs): in this help text, the `archive` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow jobs archive - archives a job

SYNOPSIS
    gcloud dataflow jobs archive JOB_ID [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Archives a single job. The job must be in a terminal state, otherwise the
    request will be rejected.

    This command will require confirmation to run.

EXAMPLES
    To archive job 2025-03-15_14_23_56-1234567890123456, run:

        $ gcloud dataflow jobs archive 2025-03-15_14_23_56-1234567890123456 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_ID
        Job ID to operate on.

FLAGS
     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs archive
```

### gcloud dataflow jobs cancel

```text
NAME
    gcloud dataflow jobs cancel - cancels all jobs that match the command line
        arguments

SYNOPSIS
    gcloud dataflow jobs cancel JOB_ID [JOB_ID ...] [--force]
        [--region=REGION_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancels all jobs that match the command line arguments.

POSITIONAL ARGUMENTS
     JOB_ID [JOB_ID ...]
        Job IDs to operate on.

FLAGS
     --force
        Forcibly cancels a Dataflow job. Regular cancel must have been
        attempted at least 30 minutes prior for a job to be force cancelled.

     --region=REGION_ID
        Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs cancel
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud dataflow jobs cancel JOB_ID \
    --project=PROJECT_ID
```

### gcloud dataflow jobs describe

```text
NAME
    gcloud dataflow jobs describe - outputs the Job object resulting from the
        Get API

SYNOPSIS
    gcloud dataflow jobs describe JOB_ID [--full] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    By default this will display the Summary view which includes:
      o Project ID
      o Regional Endpoint
      o Job ID
      o Job Name
      o Job Type (Batch vs. Streaming)
      o Job Create Time
      o Job Status (Running, Done, Cancelled, Failed)
      o Job Status Time

    Notable values that are only in the full view:
      o Environment (staging Jars, information about workers, etc.)
      o Steps from the workflow graph

POSITIONAL ARGUMENTS
     JOB_ID
        Job ID to operate on.

FLAGS
     --full
        Retrieve the full Job rather than the summary view

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud dataflow jobs describe JOB_ID \
    --project=PROJECT_ID
```

### gcloud dataflow jobs drain

```text
NAME
    gcloud dataflow jobs drain - drains all jobs that match the command line
        arguments

SYNOPSIS
    gcloud dataflow jobs drain JOB_ID [JOB_ID ...] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Once Drain is triggered, the pipeline will stop accepting new inputs. The
    input watermark will be advanced to infinity. Elements already in the
    pipeline will continue to be processed. Drained jobs can safely be
    cancelled.

POSITIONAL ARGUMENTS
     JOB_ID [JOB_ID ...]
        Job IDs to operate on.

FLAGS
     --region=REGION_ID
        Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs drain
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud dataflow jobs drain JOB_ID \
    --project=PROJECT_ID
```

### gcloud dataflow jobs list

```text
NAME
    gcloud dataflow jobs list - lists all jobs in a particular project,
        optionally filtered by region

SYNOPSIS
    gcloud dataflow jobs list [--created-after=CREATED_AFTER]
        [--created-before=CREATED_BEFORE] [--region=REGION] [--status=STATUS]
        [--filter=EXPRESSION] [--limit=LIMIT; default=100]
        [--page-size=PAGE_SIZE; default=20] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    By default, 100 jobs in the current project are listed; this can be
    overridden with the gcloud --project flag, and the --limit flag.

    Using the --region flag will only list jobs from the given regional
    endpoint.

EXAMPLES
    Filter jobs with the given name:

        $ gcloud dataflow jobs list --filter="name=my-wordcount"

    List jobs with from a given region:

        $ gcloud dataflow jobs list --region="europe-west1"

    List jobs created this year:

        $ gcloud dataflow jobs list --created-after=2018-01-01

    List jobs created more than a week ago:

        $ gcloud dataflow jobs list --created-before=-P1W

FLAGS
     --created-after=CREATED_AFTER
        Filter the jobs to those created after the given time. See $ gcloud
        topic datetimes for information on time formats. For example,
        2018-01-01 is the first day of the year, and -P2W is 2 weeks ago.

     --created-before=CREATED_BEFORE
        Filter the jobs to those created before the given time. See $ gcloud
        topic datetimes for information on time formats.

     --region=REGION
        Only resources from the given region are queried. If not provided, an
        attempt will be made to query from all available regions. In the event
        of an outage, jobs from certain regions may not be available.

     --status=STATUS
        Filter the jobs to those with the selected status. STATUS must be one
        of:

         active
            Filters the jobs that are running ordered on the creation
            timestamp.
         all
            Returns running jobs first, ordered on creation timestamp, then,
            returns all terminated jobs ordered on the termination timestamp.
         terminated
            Filters the jobs that have a terminated state, ordered on the
            termination timestamp. Example terminated states: Done, Updated,
            Cancelled, etc.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT; default=100
        Maximum number of resources to list. The default is 100. This flag
        interacts with other flags that are applied in this order: --flatten,
        --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE; default=20
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 20.
        Paging may be applied before or after --filter and --limit depending on
        the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs list
```

### gcloud dataflow jobs pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow jobs pause - starts pausing all given jobs

SYNOPSIS
    gcloud dataflow jobs pause JOB_ID [JOB_ID ...] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Once pause is triggered, if eligible, the job will enter the
    JOB_STATE_PAUSING state, and eventually transition into the
    JOB_STATE_PAUSED state if the operation is successful. If the operation is
    not successful, the job will remain in JOB_STATE_RUNNING state. If a job is
    already in the JOB_STATE_PAUSED state, the command will succeed and do
    nothing.

EXAMPLES
    To pause a single job, run:

        $ gcloud dataflow jobs pause \
            2000-01-02_03_04_05-12345678901234567890 --region=us-central1 \
            --project=PROJECT_ID

    To pause multiple jobs, run:

        $ gcloud dataflow jobs pause \
            2000-01-02_03_04_05-12345678901234567890 \
            2000-12-11_10_09_08-09876543210987654321 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_ID [JOB_ID ...]
        Job IDs to operate on.

FLAGS
     --region=REGION_ID
        Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud dataflow jobs resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow jobs resume - starts resuming all given jobs

SYNOPSIS
    gcloud dataflow jobs resume JOB_ID [JOB_ID ...] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Once resume is triggered, if eligible, the job will enter the
    JOB_STATE_RUNNING state if the operation is successful. If the operation is
    not successful or the job is already running, the job state will be
    unchanged. If a job is already in the JOB_STATE_RUNNING state, the command
    will succeed and do nothing.

EXAMPLES
    To resume a single job, run:

        $ gcloud dataflow jobs resume \
            2000-01-02_03_04_05-12345678901234567890 --region=us-central1 \
            --project=PROJECT_ID

    To resume multiple jobs, run:

        $ gcloud dataflow jobs resume \
            2000-01-02_03_04_05-12345678901234567890 \
            2000-12-11_10_09_08-09876543210987654321 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_ID [JOB_ID ...]
        Job IDs to operate on.

FLAGS
     --region=REGION_ID
        Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud dataflow jobs run

```text
NAME
    gcloud dataflow jobs run - runs a job from the specified path

SYNOPSIS
    gcloud dataflow jobs run JOB_NAME --gcs-location=GCS_LOCATION
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--[no-]enable-turnkey-alerts]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE
          | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Runs a job from the specified path.

POSITIONAL ARGUMENTS
     JOB_NAME
        The unique name to assign to the job.

REQUIRED FLAGS
     --gcs-location=GCS_LOCATION
        The Google Cloud Storage location of the job template to run. (Must be
        a URL beginning with 'gs://'.)

OPTIONAL FLAGS
     --additional-experiments=[ADDITIONAL_EXPERIMENTS,...]
        Additional experiments to pass to the job. These experiments are
        appended to any experiments already set by the template.

     --additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]
        Additional pipeline options to pass to the job for launching a Dataflow
        template. Example:
        --additional-pipeline-options=option1=value1,option2=value2

     --additional-user-labels=[ADDITIONAL_USER_LABELS,...]
        Additional user labels to pass to the job. Example:
        --additional-user-labels='key1=value1,key2=value2'

     --dataflow-kms-key=DATAFLOW_KMS_KEY
        The Cloud KMS key to protect the job resources.

     --disable-public-ips
        The Cloud Dataflow workers must not use public IP addresses. Overrides
        the default dataflow/disable_public_ips property value for this command
        invocation.

     --enable-streaming-engine
        Enabling Streaming Engine for the streaming job. Overrides the default
        dataflow/enable_streaming_engine property value for this command
        invocation.

     --[no-]enable-turnkey-alerts
        Enable Turnkey Alerts for this job. Disabled by default. Use
        --enable-turnkey-alerts to enable and --no-enable-turnkey-alerts to
        disable.

     --max-workers=MAX_WORKERS
        The maximum number of workers to run.

     --network=NETWORK
        The Compute Engine network for launching instances to run your
        pipeline.

     --num-workers=NUM_WORKERS
        The initial number of workers to use.

     --parameters=[PARAMETERS,...]
        The parameters to pass to the job.

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

     --service-account-email=SERVICE_ACCOUNT_EMAIL
        The service account to run the workers as.

     --staging-location=STAGING_LOCATION
        The Google Cloud Storage location to stage temporary files. (Must be a
        URL beginning with 'gs://'.)

     --subnetwork=SUBNETWORK
        The Compute Engine subnetwork for launching instances to run your
        pipeline.

     --worker-machine-type=WORKER_MACHINE_TYPE
        The type of machine to use for workers. Defaults to server-specified.

     --[no-]update
        Set this to true for streaming update jobs. Use --update to enable and
        --no-update to disable.

     --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]
        Transform name mappings for the streaming update job.

     Worker location options.

     At most one of these can be specified:

       --worker-region=WORKER_REGION
          The region to run the workers in.

       --worker-zone=WORKER_ZONE
          The zone to run the workers in.

       --zone=ZONE
          (DEPRECATED) The zone to run the workers in.

          The --zone option is deprecated; use --worker-region or --worker-zone
          instead.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs run
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud dataflow jobs run JOB_NAME_ID \
    --gcs-location=gs://BUCKET_NAME/PATH \
    --project=PROJECT_ID
```

### gcloud dataflow jobs show

```text
NAME
    gcloud dataflow jobs show - shows a short description of the given job

SYNOPSIS
    gcloud dataflow jobs show JOB_ID [--environment] [--region=REGION_ID]
        [--steps] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Shows a short description of the given job.

POSITIONAL ARGUMENTS
     JOB_ID
        Job ID to operate on.

FLAGS
     --environment
        If present, the environment will be listed.

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

     --steps
        If present, the steps will be listed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow jobs show
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud dataflow jobs show JOB_ID \
    --project=PROJECT_ID
```

### gcloud dataflow jobs update-options

Adapted (not in the official docs): in this help text, the `update-options` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow jobs update-options - update pipeline options on-the-fly
        for running Dataflow jobs

SYNOPSIS
    gcloud dataflow jobs update-options JOB_ID
        [--autoscaling-max-num-workers=AUTOSCALING_MAX_NUM_WORKERS,
          --autoscaling-max-workers=AUTOSCALING_MAX_NUM_WORKERS]
        [--autoscaling-min-num-workers=AUTOSCALING_MIN_NUM_WORKERS,
          --autoscaling-min-workers=AUTOSCALING_MIN_NUM_WORKERS]
        [--autoscaling-schedule=AUTOSCALING_SCHEDULE]
        [--autoscaling-schedule-duration-seconds=AUTOSCALING_SCHEDULE_DURATION_SECONDS]
        [--autoscaling-schedule-priority=AUTOSCALING_SCHEDULE_PRIORITY]
        [--autoscaling-schedule-timezone=AUTOSCALING_SCHEDULE_TIMEZONE]
        [--autoscaling-worker-utilization-hint=AUTOSCALING_WORKER_UTILIZATION_HINT]
        [--max-num-workers=MAX_NUM_WORKERS] [--min-num-workers=MIN_NUM_WORKERS]
        [--region=REGION_ID]
        [--set-schedule=SET_SCHEDULE | --unset-schedule=UNSET_SCHEDULE
          | --unset-schedules]
        [--unset-worker-utilization-hint
          | --worker-utilization-hint=WORKER_UTILIZATION_HINT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can modify properties of running Dataflow jobs. Currently,
    only updating autoscaling settings for Streaming Engine jobs is supported.

    Adjust the autoscaling settings for Streaming Engine Dataflow jobs by
    providing at-least one of --min-num-workers or --max-num-workers or
    --worker-utilization-hint (or all 3), or --unset-worker-utilization-hint
    (which cannot be run at the same time as --worker-utilization-hint but
    works with the others). Allow a few minutes for the changes to take effect.

    Note that autoscaling settings can only be modified on-the-fly for
    Streaming Engine jobs. Attempts to modify batch job or Streaming Appliance
    jobs will fail.

EXAMPLES
    Modify autoscaling settings to scale between 5-10 workers:

        $ gcloud dataflow jobs update-options --min-num-workers=5 \
            --max-num-workers=10 \
            --project=PROJECT_ID

    Require a job to use at least 2 workers:

        $ gcloud dataflow jobs update-options --min-num-workers=2 \
            --project=PROJECT_ID

    Require a job to use at most 20 workers:

        $ gcloud dataflow jobs update-options --max-num-workers=20 \
            --project=PROJECT_ID

    Adjust the hint of target worker utilization to 70% for horizontal
    autoscaling:

        $ gcloud dataflow jobs update-options --worker-utilization-hint=0.7 \
            --project=PROJECT_ID

    "Unset" worker utilization hint so that horizontal scaling will rely on its
    default CPU utilization target:

        $ gcloud dataflow jobs update-options --unset-worker-utilization-hint \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_ID
        Job ID to operate on.

FLAGS
     --autoscaling-max-num-workers=AUTOSCALING_MAX_NUM_WORKERS, --autoscaling-max-workers=AUTOSCALING_MAX_NUM_WORKERS
        Maximum worker count when schedule is active.

     --autoscaling-min-num-workers=AUTOSCALING_MIN_NUM_WORKERS, --autoscaling-min-workers=AUTOSCALING_MIN_NUM_WORKERS
        Minimum worker count when schedule is active.

     --autoscaling-schedule=AUTOSCALING_SCHEDULE
        Crontab expression specifying when the schedule starts.

     --autoscaling-schedule-duration-seconds=AUTOSCALING_SCHEDULE_DURATION_SECONDS
        Duration in seconds for which the schedule will be active.

     --autoscaling-schedule-priority=AUTOSCALING_SCHEDULE_PRIORITY
        Priority of the schedule. If two schedules overlap, the one with the
        higher priority will be used.

     --autoscaling-schedule-timezone=AUTOSCALING_SCHEDULE_TIMEZONE
        Time zone for the schedule from tz database (e.g.,
        America/Los_Angeles).

     --autoscaling-worker-utilization-hint=AUTOSCALING_WORKER_UTILIZATION_HINT
        Target worker utilization hint when schedule is active.

     --max-num-workers=MAX_NUM_WORKERS
        Upper-bound for autoscaling, between 1-1000. Only supported for
        streaming-engine jobs.

     --min-num-workers=MIN_NUM_WORKERS
        Lower-bound for autoscaling, between 1-1000. Only supported for
        streaming-engine jobs.

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

     At most one of these can be specified:

       --set-schedule=SET_SCHEDULE
          Unique identifier for the autoscaling schedule to create or update.

       --unset-schedule=UNSET_SCHEDULE
          Unique identifier of the autoscaling schedule to remove.

       --unset-schedules
          Remove all autoscaling schedules from the job.

     At most one of these can be specified:

       --unset-worker-utilization-hint
          Unset --worker-utilization-hint. This causes the job autoscaling to
          fall back to internal tunings if they exist, or otherwise use the
          default hint value.

       --worker-utilization-hint=WORKER_UTILIZATION_HINT
          Target CPU utilization for autoscaling, ranging from 0.1 to 0.9. Only
          supported for streaming-engine jobs with autoscaling enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataflow jobs update-options

        $ gcloud beta dataflow jobs update-options
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud dataflow jobs update-options JOB_ID \
    --min-num-workers=5 \
    --max-num-workers=10 \
    --project=PROJECT_ID

gcloud dataflow jobs update-options JOB_ID \
    --min-num-workers=2 \
    --project=PROJECT_ID

gcloud dataflow jobs update-options JOB_ID \
    --max-num-workers=20 \
    --project=PROJECT_ID

gcloud dataflow jobs update-options JOB_ID \
    --worker-utilization-hint=0.7 \
    --project=PROJECT_ID

gcloud dataflow jobs update-options JOB_ID \
    --unset-worker-utilization-hint \
    --project=PROJECT_ID
```

### gcloud beta dataflow jobs archive

```text
NAME
    gcloud beta dataflow jobs archive - archives a job

SYNOPSIS
    gcloud beta dataflow jobs archive JOB_ID [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs cancel

```text
NAME
    gcloud beta dataflow jobs cancel - cancels all jobs that match the command
        line arguments

SYNOPSIS
    gcloud beta dataflow jobs cancel JOB_ID [JOB_ID ...] [--force]
        [--region=REGION_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs describe

```text
NAME
    gcloud beta dataflow jobs describe - outputs the Job object resulting from
        the Get API

SYNOPSIS
    gcloud beta dataflow jobs describe JOB_ID [--full] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs drain

```text
NAME
    gcloud beta dataflow jobs drain - drains all jobs that match the command
        line arguments

SYNOPSIS
    gcloud beta dataflow jobs drain JOB_ID [JOB_ID ...] [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs export-steps

```text
NAME
    gcloud beta dataflow jobs export-steps - exports information about the
        steps for the given job

SYNOPSIS
    gcloud beta dataflow jobs export-steps JOB_ID [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta dataflow jobs export-steps JOB_ID \
    --project=PROJECT_ID
```

### gcloud beta dataflow jobs list

```text
NAME
    gcloud beta dataflow jobs list - lists all jobs in a particular project,
        optionally filtered by region

SYNOPSIS
    gcloud beta dataflow jobs list [--created-after=CREATED_AFTER]
        [--created-before=CREATED_BEFORE] [--region=REGION] [--status=STATUS]
        [--filter=EXPRESSION] [--limit=LIMIT; default=100]
        [--page-size=PAGE_SIZE; default=20] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs run

```text
NAME
    gcloud beta dataflow jobs run - runs a job from the specified path

SYNOPSIS
    gcloud beta dataflow jobs run JOB_NAME --gcs-location=GCS_LOCATION
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--[no-]enable-turnkey-alerts]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE
          | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs show

```text
NAME
    gcloud beta dataflow jobs show - shows a short description of the given job

SYNOPSIS
    gcloud beta dataflow jobs show JOB_ID [--environment] [--region=REGION_ID]
        [--steps] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow jobs update-options

```text
NAME
    gcloud beta dataflow jobs update-options - update pipeline options
        on-the-fly for running Dataflow jobs

SYNOPSIS
    gcloud beta dataflow jobs update-options JOB_ID
        [--autoscaling-max-num-workers=AUTOSCALING_MAX_NUM_WORKERS,
          --autoscaling-max-workers=AUTOSCALING_MAX_NUM_WORKERS]
        [--autoscaling-min-num-workers=AUTOSCALING_MIN_NUM_WORKERS,
          --autoscaling-min-workers=AUTOSCALING_MIN_NUM_WORKERS]
        [--autoscaling-schedule=AUTOSCALING_SCHEDULE]
        [--autoscaling-schedule-duration-seconds=AUTOSCALING_SCHEDULE_DURATION_SECONDS]
        [--autoscaling-schedule-priority=AUTOSCALING_SCHEDULE_PRIORITY]
        [--autoscaling-schedule-timezone=AUTOSCALING_SCHEDULE_TIMEZONE]
        [--autoscaling-worker-utilization-hint=AUTOSCALING_WORKER_UTILIZATION_HINT]
        [--max-num-workers=MAX_NUM_WORKERS] [--min-num-workers=MIN_NUM_WORKERS]
        [--region=REGION_ID]
        [--set-schedule=SET_SCHEDULE | --unset-schedule=UNSET_SCHEDULE
          | --unset-schedules]
        [--unset-worker-utilization-hint
          | --worker-utilization-hint=WORKER_UTILIZATION_HINT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow jobs config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataflow jobs config export - export the configuration for a
        Dataflow job

SYNOPSIS
    gcloud alpha dataflow jobs config export ([JOB]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a job, run:

        $ gcloud alpha dataflow jobs config export my-job \
            --project=PROJECT_ID

    To export the configuration for a job to a file, run:

        $ gcloud alpha dataflow jobs config export my-job \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a job in Terraform HCL format, run:

        $ gcloud alpha dataflow jobs config export my-job \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all jobs within a project, run:

        $ gcloud alpha dataflow jobs config export --all \
            --project=PROJECT_ID
```

### gcloud alpha dataflow jobs export-steps

```text
NAME
    gcloud alpha dataflow jobs export-steps - exports information about the
        steps for the given job

SYNOPSIS
    gcloud alpha dataflow jobs export-steps JOB_ID [--region=REGION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow jobs resume-unsupported-sdk

```text
NAME
    gcloud alpha dataflow jobs resume-unsupported-sdk - resumes job running
        with the specified job id

SYNOPSIS
    gcloud alpha dataflow jobs resume-unsupported-sdk JOB_ID --token=TOKEN
        [--region=REGION_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow jobs update-options

```text
NAME
    gcloud alpha dataflow jobs update-options - update pipeline options
        on-the-fly for running Dataflow jobs

SYNOPSIS
    gcloud alpha dataflow jobs update-options JOB_ID
        [--autoscaling-max-num-workers=AUTOSCALING_MAX_NUM_WORKERS,
          --autoscaling-max-workers=AUTOSCALING_MAX_NUM_WORKERS]
        [--autoscaling-min-num-workers=AUTOSCALING_MIN_NUM_WORKERS,
          --autoscaling-min-workers=AUTOSCALING_MIN_NUM_WORKERS]
        [--autoscaling-schedule=AUTOSCALING_SCHEDULE]
        [--autoscaling-schedule-duration-seconds=AUTOSCALING_SCHEDULE_DURATION_SECONDS]
        [--autoscaling-schedule-priority=AUTOSCALING_SCHEDULE_PRIORITY]
        [--autoscaling-schedule-timezone=AUTOSCALING_SCHEDULE_TIMEZONE]
        [--autoscaling-worker-utilization-hint=AUTOSCALING_WORKER_UTILIZATION_HINT]
        [--max-num-workers=MAX_NUM_WORKERS] [--min-num-workers=MIN_NUM_WORKERS]
        [--region=REGION_ID]
        [--set-schedule=SET_SCHEDULE | --unset-schedule=UNSET_SCHEDULE
          | --unset-schedules]
        [--unset-worker-utilization-hint
          | --worker-utilization-hint=WORKER_UTILIZATION_HINT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataflow jobs archive` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud dataflow jobs archive` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow jobs cancel` | `JOB_ID [JOB_ID ...]` | POSITIONAL ARGUMENTS | Job IDs to operate on. |
| `gcloud dataflow jobs cancel` | `--force` | FLAGS | Forcibly cancels a Dataflow job. |
| `gcloud dataflow jobs cancel` | `--region=REGION_ID` | FLAGS | Region ID of the jobs' regional endpoint. |
| `gcloud dataflow jobs describe` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud dataflow jobs describe` | `--full` | FLAGS | Retrieve the full Job rather than the summary view |
| `gcloud dataflow jobs describe` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow jobs drain` | `JOB_ID [JOB_ID ...]` | POSITIONAL ARGUMENTS | Job IDs to operate on. |
| `gcloud dataflow jobs drain` | `--region=REGION_ID` | FLAGS | Region ID of the jobs' regional endpoint. |
| `gcloud dataflow jobs list` | `--created-after=CREATED_AFTER` | FLAGS | Filter the jobs to those created after the given time. |
| `gcloud dataflow jobs list` | `--created-before=CREATED_BEFORE` | FLAGS | Filter the jobs to those created before the given time. |
| `gcloud dataflow jobs list` | `--region=REGION` | FLAGS | Only resources from the given region are queried. |
| `gcloud dataflow jobs list` | `--status=STATUS` | FLAGS | Filter the jobs to those with the selected status. |
| `gcloud dataflow jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataflow jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 100. |
| `gcloud dataflow jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 20. |
| `gcloud dataflow jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataflow jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataflow jobs pause` | `JOB_ID [JOB_ID ...]` | POSITIONAL ARGUMENTS | Job IDs to operate on. |
| `gcloud dataflow jobs pause` | `--region=REGION_ID` | FLAGS | Region ID of the jobs' regional endpoint. |
| `gcloud dataflow jobs resume` | `JOB_ID [JOB_ID ...]` | POSITIONAL ARGUMENTS | Job IDs to operate on. |
| `gcloud dataflow jobs resume` | `--region=REGION_ID` | FLAGS | Region ID of the jobs' regional endpoint. |
| `gcloud dataflow jobs run` | `JOB_NAME` | POSITIONAL ARGUMENTS | The unique name to assign to the job. |
| `gcloud dataflow jobs run` | `--gcs-location=GCS_LOCATION` | REQUIRED FLAGS | The Google Cloud Storage location of the job template to run. |
| `gcloud dataflow jobs run` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | OPTIONAL FLAGS | Additional experiments to pass to the job. |
| `gcloud dataflow jobs run` | `--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]` | OPTIONAL FLAGS | Additional pipeline options to pass to the job for launching a Dataflow template. |
| `gcloud dataflow jobs run` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | OPTIONAL FLAGS | Additional user labels to pass to the job. |
| `gcloud dataflow jobs run` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | OPTIONAL FLAGS | The Cloud KMS key to protect the job resources. |
| `gcloud dataflow jobs run` | `--disable-public-ips` | OPTIONAL FLAGS | The Cloud Dataflow workers must not use public IP addresses. |
| `gcloud dataflow jobs run` | `--enable-streaming-engine` | OPTIONAL FLAGS | Enabling Streaming Engine for the streaming job. |
| `gcloud dataflow jobs run` | `--[no-]enable-turnkey-alerts` | OPTIONAL FLAGS | Enable Turnkey Alerts for this job. |
| `gcloud dataflow jobs run` | `--max-workers=MAX_WORKERS` | OPTIONAL FLAGS | The maximum number of workers to run. |
| `gcloud dataflow jobs run` | `--network=NETWORK` | OPTIONAL FLAGS | The Compute Engine network for launching instances to run your pipeline. |
| `gcloud dataflow jobs run` | `--num-workers=NUM_WORKERS` | OPTIONAL FLAGS | The initial number of workers to use. |
| `gcloud dataflow jobs run` | `--parameters=[PARAMETERS,...]` | OPTIONAL FLAGS | The parameters to pass to the job. |
| `gcloud dataflow jobs run` | `--region=REGION_ID` | OPTIONAL FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow jobs run` | `--service-account-email=SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | The service account to run the workers as. |
| `gcloud dataflow jobs run` | `--staging-location=STAGING_LOCATION` | OPTIONAL FLAGS | The Google Cloud Storage location to stage temporary files. |
| `gcloud dataflow jobs run` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | The Compute Engine subnetwork for launching instances to run your pipeline. |
| `gcloud dataflow jobs run` | `--worker-machine-type=WORKER_MACHINE_TYPE` | OPTIONAL FLAGS | The type of machine to use for workers. |
| `gcloud dataflow jobs run` | `--[no-]update` | OPTIONAL FLAGS | Set this to true for streaming update jobs. |
| `gcloud dataflow jobs run` | `--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]` | OPTIONAL FLAGS | Transform name mappings for the streaming update job. |
| `gcloud dataflow jobs run` | `--worker-region=WORKER_REGION` | OPTIONAL FLAGS | The region to run the workers in. |
| `gcloud dataflow jobs run` | `--worker-zone=WORKER_ZONE` | OPTIONAL FLAGS | The zone to run the workers in. |
| `gcloud dataflow jobs run` | `--zone=ZONE` | OPTIONAL FLAGS | (DEPRECATED) The zone to run the workers in. |
| `gcloud dataflow jobs show` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud dataflow jobs show` | `--environment` | FLAGS | If present, the environment will be listed. |
| `gcloud dataflow jobs show` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow jobs show` | `--steps` | FLAGS | If present, the steps will be listed. |
| `gcloud dataflow jobs update-options` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud dataflow jobs update-options` | `--autoscaling-max-num-workers=AUTOSCALING_MAX_NUM_WORKERS, --autoscaling-max-workers=AUTOSCALING_MAX_NUM_WORKERS` | FLAGS | Maximum worker count when schedule is active. |
| `gcloud dataflow jobs update-options` | `--autoscaling-min-num-workers=AUTOSCALING_MIN_NUM_WORKERS, --autoscaling-min-workers=AUTOSCALING_MIN_NUM_WORKERS` | FLAGS | Minimum worker count when schedule is active. |
| `gcloud dataflow jobs update-options` | `--autoscaling-schedule=AUTOSCALING_SCHEDULE` | FLAGS | Crontab expression specifying when the schedule starts. |
| `gcloud dataflow jobs update-options` | `--autoscaling-schedule-duration-seconds=AUTOSCALING_SCHEDULE_DURATION_SECONDS` | FLAGS | Duration in seconds for which the schedule will be active. |
| `gcloud dataflow jobs update-options` | `--autoscaling-schedule-priority=AUTOSCALING_SCHEDULE_PRIORITY` | FLAGS | Priority of the schedule. |
| `gcloud dataflow jobs update-options` | `--autoscaling-schedule-timezone=AUTOSCALING_SCHEDULE_TIMEZONE` | FLAGS | Time zone for the schedule from tz database (e.g., America/Los\_Angeles). |
| `gcloud dataflow jobs update-options` | `--autoscaling-worker-utilization-hint=AUTOSCALING_WORKER_UTILIZATION_HINT` | FLAGS | Target worker utilization hint when schedule is active. |
| `gcloud dataflow jobs update-options` | `--max-num-workers=MAX_NUM_WORKERS` | FLAGS | Upper-bound for autoscaling, between 1-1000. |
| `gcloud dataflow jobs update-options` | `--min-num-workers=MIN_NUM_WORKERS` | FLAGS | Lower-bound for autoscaling, between 1-1000. |
| `gcloud dataflow jobs update-options` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow jobs update-options` | `--set-schedule=SET_SCHEDULE` | FLAGS | Unique identifier for the autoscaling schedule to create or update. |
| `gcloud dataflow jobs update-options` | `--unset-schedule=UNSET_SCHEDULE` | FLAGS | Unique identifier of the autoscaling schedule to remove. |
| `gcloud dataflow jobs update-options` | `--unset-schedules` | FLAGS | Remove all autoscaling schedules from the job. |
| `gcloud dataflow jobs update-options` | `--unset-worker-utilization-hint` | FLAGS | Unset --worker-utilization-hint. |
| `gcloud dataflow jobs update-options` | `--worker-utilization-hint=WORKER_UTILIZATION_HINT` | FLAGS | Target CPU utilization for autoscaling, ranging from 0.1 to 0.9. |
| `gcloud beta dataflow jobs export-steps` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud beta dataflow jobs export-steps` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud alpha dataflow jobs config export` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud alpha dataflow jobs config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha dataflow jobs config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha dataflow jobs config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha dataflow jobs resume-unsupported-sdk` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud alpha dataflow jobs resume-unsupported-sdk` | `--token=TOKEN` | REQUIRED FLAGS | The resume token unique to the job. |
| `gcloud alpha dataflow jobs resume-unsupported-sdk` | `--region=REGION_ID` | OPTIONAL FLAGS | Region ID of the job's regional endpoint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta dataflow jobs export-steps` / `gcloud dataflow jobs cancel` / `gcloud dataflow jobs describe` / `gcloud dataflow jobs drain` / `gcloud dataflow jobs run` / `gcloud dataflow jobs show` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta dataflow jobs export-steps` / `gcloud dataflow jobs cancel` / `gcloud dataflow jobs drain` / `gcloud dataflow jobs run`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `archive` / `export` / `pause` / `resume` / `update-options` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud dataflow jobs run --zone`: "The --zone option is deprecated; use --worker-region or --worker-zone instead.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the `update-options` examples give no job, but the SYNOPSIS requires the `JOB_ID` positional argument (gcloud 593.0.0: "argument JOB_ID: Must be specified."); the runnable forms add `JOB_ID` (replace it with the ID of the running job; `--region` defaults to `us-central1`).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
