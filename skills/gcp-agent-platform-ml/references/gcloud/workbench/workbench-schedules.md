---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/schedules
---

# gcloud workbench schedules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workbench schedules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "command:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the cron expressions in the `--cron-schedule` description have five fields (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules create - create a schedule

SYNOPSIS
    gcloud workbench schedules create --region=REGION
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          (--execution-display-name=EXECUTION_DISPLAY_NAME
          --gcs-output-uri=GCS_OUTPUT_URI --service-account=SERVICE_ACCOUNT
          ([--gcs-notebook-uri=GCS_NOTEBOOK_URI : --generation=GENERATION])
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          --kernel-name=KERNEL_NAME; default="python3"
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB; default=100
          --disk-type=DISK_TYPE --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION] [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT])
          : --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS;
          default=1 --max-runs=MAX_RUNS --start-time=START_TIME)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a schedule to run a Workbench notebook execution job.

EXAMPLES
    To create a schedule in region us-central1 with the following schedule
    properties:
      o display name: my-schedule,
      o cron schedule: TZ=America/Los_Angeles * * * * *,
      o maximum concurrent runs allowed: 1,
      o start time: 2025-01-01T00:00:00-06:00,

    for a notebook execution job:
      o with display name my-execution,
      o running notebook file from Cloud Storage URI
        gs://my-bucket/my-notebook.ipynb,
      o running with service account
        my-service-account@my-project.iam.gserviceaccount.com,
      o with results uploaded to Cloud Storage bucket gs://my-bucket/results
      o with machine type n1-standard-4,

    Run the following command:

        $ gcloud workbench schedules create --region=us-central1 \
            --display-name=my-schedule \
            --cron-schedule='TZ=America/Los_Angeles * * * * *' \
            --max-concurrent-runs=1 --start-time=2025-01-01T00:00:00-06:00 \
            --execution-display-name=my-execution \
            --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb \
            --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results \
            --machine-type=n1-standard-4 \
            --project=PROJECT_ID

REQUIRED FLAGS
     Region resource - Cloud region to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the region or fully qualified identifier for the region.

          To set the region attribute:
          + provide the argument --region on the command line.

     Configuration of the schedule.

     This must be specified.

       --cron-schedule=CRON_SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch
          scheduled runs. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          "CRON_TZ=America/New_York 1 * * * *", or "TZ=America/New_York 1 * * *
          *".

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --display-name=DISPLAY_NAME
          The display name of the schedule.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --enable-queueing
          Enables new scheduled runs to be queued when max_concurrent_runs
          limit is reached. If set to true, new runs will be queued instead of
          skipped.

       --end-time=END_TIME
          Timestamp after which no new runs can be scheduled. If specified, the
          schedule will be completed when either end_time is reached or when
          scheduled_run_count >= max_run_count. If neither end time nor
          max_run_count is specified, new runs will keep getting scheduled
          until this Schedule is paused or deleted. Must be in the RFC 3339
          (https://www.rfc-editor.org/rfc/rfc3339.txt) format. E.g.
          "2026-01-01T00:00:00Z" or "2026-01-01T00:00:00-05:00"

       --max-concurrent-runs=MAX_CONCURRENT_RUNS; default=1
          Maximum number of runs that can be started concurrently for this
          Schedule. This is the limit for starting the scheduled requests and
          not the execution of the notebook execution jobs created by the
          requests.

       --max-runs=MAX_RUNS
          The max runs for the schedule.

       --start-time=START_TIME
          The timestamp after which the first run can be scheduled. Defaults to
          the schedule creation time. Must be in the RFC 3339
          (https://www.rfc-editor.org/rfc/rfc3339.txt) format. E.g.
          "2026-01-01T00:00:00Z" or "2026-01-01T00:00:00-05:00"

       Configuration of the execution job.

       This must be specified.

         --execution-display-name=EXECUTION_DISPLAY_NAME
            The display name of the execution.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --gcs-output-uri=GCS_OUTPUT_URI
            The Cloud Storage location to upload notebook execution results to.
            Format: gs://bucket-name.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --service-account=SERVICE_ACCOUNT
            The service account to run the execution as

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --execution-timeout=EXECUTION_TIMEOUT; default="24h"
            The max running time of the execution job, as a duration. See '$
            gcloud topic datetimes' for details on formatting the input
            duration.

         --kernel-name=KERNEL_NAME; default="python3"
            The kernel name to use for the execution.

         Source of the notebook to execute.

         This must be specified.

           The Cloud Storage notebook source.

           --gcs-notebook-uri=GCS_NOTEBOOK_URI
              The Cloud Storage uri pointing to the notebook. Format:
              gs://bucket/notebook_file.ipynb

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --generation=GENERATION
              The version of the Cloud Storage object to read. If unset, the
              current version of the object will be used.

         Compute configuration of the execution job.

         The machine configuration of the runtime.

         --accelerator-count=ACCELERATOR_COUNT
            The number of accelerators used by the runtime.

         --accelerator-type=ACCELERATOR_TYPE
            The type of hardware accelerator used by the runtime. If specified,
            --accelerator-count must also be specified. ACCELERATOR_TYPE must
            be one of: NVIDIA_TESLA_V100, NVIDIA_TESLA_T4, NVIDIA_TESLA_A100,
            NVIDIA_A100_80GB, NVIDIA_L4.

         --machine-type=MACHINE_TYPE; default="e2-standard-4"
            The Compute Engine machine type selected for the runtime.

         The configuration for the data disk of the runtime.

         --disk-size-gb=DISK_SIZE_GB; default=100
            The disk size of the runtime in GB. If specified, the --disk-type
            must also be specified. The minimum size is 10GB and the maximum is
            65536GB.

         --disk-type=DISK_TYPE
            The type of the disk. DISK_TYPE must be one of: PD_STANDARD,
            PD_SSD, PD_BALANCED, PD_EXTREME, HYPERDISK_BALANCED.

         The network configuration for the runtime.

         --enable-internet-access
            Enable public internet access for the runtime. Enabled by default,
            use --no-enable-internet-access to disable.

         Network resource - The name of the VPC that this runtime is in. This
         represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --network on the command line with a fully
            specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         --network=NETWORK
            ID of the network or fully qualified identifier for the network.

            To set the network attribute:
            - provide the argument --network on the command line.

         Subnetwork resource - The name of the subnetwork that this runtime is
         in. The arguments in this group can be used to specify the attributes
         of this resource. (NOTE) Some attributes are not given arguments in
         this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --subnetwork on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         --subnetwork=SUBNETWORK
            ID of the subnetwork or fully qualified identifier for the
            subnetwork.

            To set the subnetwork attribute:
            - provide the argument --subnetwork on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --subnetwork-region=SUBNETWORK_REGION
            Google Cloud region of this subnetwork
            https://cloud.google.com/compute/docs/regions-zones/#locations.

            To set the subnetwork-region attribute:
            - provide the argument --subnetwork on the command line with a
              fully specified name;
            - provide the argument --subnetwork-region on the command line.

         Key resource - The Cloud KMS encryption key (customer-managed
         encryption key) used to protect the execution. The key must be in the
         same region as the execution. If not specified, Google-managed
         encryption will be used. The arguments in this group can be used to
         specify the attributes of this resource.

         --kms-key=KMS_KEY
            ID of the key or fully qualified identifier for the key.

            To set the kms-key attribute:
            - provide the argument --kms-key on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --kms-keyring=KMS_KEYRING
            KMS keyring id of the key.

            To set the kms-keyring attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-keyring on the command line.

         --kms-location=KMS_LOCATION
            Cloud location for the key.

            To set the kms-location attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-location on the command line.

         --kms-project=KMS_PROJECT
            Cloud project id for the key.

            To set the kms-project attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-project on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules create
```

### gcloud workbench schedules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules delete - delete a schedule

SYNOPSIS
    gcloud workbench schedules delete (SCHEDULE : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Workbench notebook execution schedule.

EXAMPLES
    To delete a schedule with id SCHEDULE_ID, in region us-central1, run:

        $ gcloud workbench schedules delete SCHEDULE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schedule resource - Unique, system-generated resource name of the schedule
     to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEDULE
          ID of the schedule or fully qualified identifier for the schedule.

          To set the name attribute:
          + provide the argument schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the schedule.

          To set the region attribute:
          + provide the argument schedule on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules delete
```

### gcloud workbench schedules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules describe - describe a schedule

SYNOPSIS
    gcloud workbench schedules describe (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Workbench notebook execution schedule.

EXAMPLES
    To describe a schedule with id SCHEDULE_ID in region us-central1, run:

        $ gcloud workbench schedules describe SCHEDULE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schedule resource - Unique, system-generated resource name of the schedule
     to describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEDULE
          ID of the schedule or fully qualified identifier for the schedule.

          To set the name attribute:
          + provide the argument schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the schedule.

          To set the region attribute:
          + provide the argument schedule on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules describe
```

### gcloud workbench schedules list

```text
NAME
    gcloud workbench schedules list - list your Workbench notebook execution
        schedules

SYNOPSIS
    gcloud workbench schedules list --region=REGION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Workbench notebook execution schedules in a given
    region.

EXAMPLES
    To list your schedules in region us-central1, run:

        $ gcloud workbench schedules list --region=us-central1

REQUIRED FLAGS
     Region resource - Cloud region for which to list all schedules. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the region or fully qualified identifier for the region.

          To set the region attribute:
          + provide the argument --region on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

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

        $ gcloud beta workbench schedules list
```

### gcloud workbench schedules pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules pause - pause a schedule

SYNOPSIS
    gcloud workbench schedules pause (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Pause a Workbench notebook execution schedule.

EXAMPLES
    To pause a schedule with id SCHEDULE_ID, in region us-central1, run:

        $ gcloud workbench schedules pause SCHEDULE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schedule resource - Unique, system-generated resource name of the schedule
     to pause. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEDULE
          ID of the schedule or fully qualified identifier for the schedule.

          To set the name attribute:
          + provide the argument schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the schedule.

          To set the region attribute:
          + provide the argument schedule on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules pause
```

### gcloud workbench schedules resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules resume - resume a schedule

SYNOPSIS
    gcloud workbench schedules resume (SCHEDULE : --region=REGION)
        [--enable-catch-up] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume a Workbench notebook execution schedule.

EXAMPLES
    To resume a paused schedule with id SCHEDULE_ID, in region us-central1,
    run:

        $ gcloud workbench schedules resume SCHEDULE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schedule resource - Unique, system-generated resource name of the schedule
     to resume. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEDULE
          ID of the schedule or fully qualified identifier for the schedule.

          To set the name attribute:
          + provide the argument schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the schedule.

          To set the region attribute:
          + provide the argument schedule on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

FLAGS
     --enable-catch-up
        Enables backfilling missed runs when the schedule is resumed from
        PAUSED state. If enabled, all missed runs will be scheduled and new
        runs will be scheduled after the backfill is complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules resume
```

### gcloud workbench schedules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the cron expressions in the `--cron-schedule` description have five fields (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench schedules update - update a schedule

SYNOPSIS
    gcloud workbench schedules update (SCHEDULE : --region=REGION)
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS
          --max-runs=MAX_RUNS --start-time=START_TIME) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Workbench notebook execution schedule.

EXAMPLES
    To update the cron schedule and max runs of a schedule with id SCHEDULE_ID,
    in region us-central1, run:

        $ gcloud workbench schedules update SCHEDULE_ID \
            --region=us-central1 \
            --cron-schedule='TZ=America/Los_Angeles 0 0 * * 0' --max-runs=2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schedule resource - Unique, system-generated resource name of the schedule
     to update. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEDULE
          ID of the schedule or fully qualified identifier for the schedule.

          To set the name attribute:
          + provide the argument schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the schedule.

          To set the region attribute:
          + provide the argument schedule on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

REQUIRED FLAGS
     Configuration of the schedule.

     At least one of these must be specified:

       --cron-schedule=CRON_SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch
          scheduled runs. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          "CRON_TZ=America/New_York 1 * * * *", or "TZ=America/New_York 1 * * *
          *".

       --display-name=DISPLAY_NAME
          The display name of the schedule.

       --enable-queueing
          Enables new scheduled runs to be queued when max_concurrent_runs
          limit is reached. If set to true, new runs will be queued instead of
          skipped.

       --end-time=END_TIME
          Timestamp after which no new runs can be scheduled. If specified, the
          schedule will be completed when either end_time is reached or when
          scheduled_run_count >= max_run_count. If neither end time nor
          max_run_count is specified, new runs will keep getting scheduled
          until this Schedule is paused or deleted. Must be in the RFC 3339
          (https://www.rfc-editor.org/rfc/rfc3339.txt) format. E.g.
          "2026-01-01T00:00:00Z" or "2026-01-01T00:00:00-05:00"

       --max-concurrent-runs=MAX_CONCURRENT_RUNS
          Maximum number of runs that can be started concurrently for this
          Schedule. This is the limit for starting the scheduled requests and
          not the execution of the notebook execution jobs created by the
          requests.

       --max-runs=MAX_RUNS
          The max runs for the schedule.

       --start-time=START_TIME
          The timestamp after which the first run can be scheduled. Defaults to
          the schedule creation time. Must be in the RFC 3339
          (https://www.rfc-editor.org/rfc/rfc3339.txt) format. E.g.
          "2026-01-01T00:00:00Z" or "2026-01-01T00:00:00-05:00"

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench schedules update
```

### gcloud beta workbench schedules create

```text
NAME
    gcloud beta workbench schedules create - create a schedule

SYNOPSIS
    gcloud beta workbench schedules create --region=REGION
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          (--execution-display-name=EXECUTION_DISPLAY_NAME
          --gcs-output-uri=GCS_OUTPUT_URI --service-account=SERVICE_ACCOUNT
          ([--gcs-notebook-uri=GCS_NOTEBOOK_URI : --generation=GENERATION])
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          --kernel-name=KERNEL_NAME; default="python3"
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB; default=100
          --disk-type=DISK_TYPE --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION] [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT])
          : --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS;
          default=1 --max-runs=MAX_RUNS --start-time=START_TIME)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules delete

```text
NAME
    gcloud beta workbench schedules delete - delete a schedule

SYNOPSIS
    gcloud beta workbench schedules delete (SCHEDULE : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules describe

```text
NAME
    gcloud beta workbench schedules describe - describe a schedule

SYNOPSIS
    gcloud beta workbench schedules describe (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules list

```text
NAME
    gcloud beta workbench schedules list - list your Workbench notebook
        execution schedules

SYNOPSIS
    gcloud beta workbench schedules list --region=REGION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules pause

```text
NAME
    gcloud beta workbench schedules pause - pause a schedule

SYNOPSIS
    gcloud beta workbench schedules pause (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules resume

```text
NAME
    gcloud beta workbench schedules resume - resume a schedule

SYNOPSIS
    gcloud beta workbench schedules resume (SCHEDULE : --region=REGION)
        [--enable-catch-up] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench schedules update

```text
NAME
    gcloud beta workbench schedules update - update a schedule

SYNOPSIS
    gcloud beta workbench schedules update (SCHEDULE : --region=REGION)
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS
          --max-runs=MAX_RUNS --start-time=START_TIME) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workbench schedules create` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud workbench schedules create` | `--cron-schedule=CRON_SCHEDULE` | REQUIRED FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. |
| `gcloud workbench schedules create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the schedule. |
| `gcloud workbench schedules create` | `--enable-queueing` | REQUIRED FLAGS | Enables new scheduled runs to be queued when max\_concurrent\_runs limit is reached. |
| `gcloud workbench schedules create` | `--end-time=END_TIME` | REQUIRED FLAGS | Timestamp after which no new runs can be scheduled. |
| `gcloud workbench schedules create` | `--max-concurrent-runs=MAX_CONCURRENT_RUNS` | REQUIRED FLAGS | Maximum number of runs that can be started concurrently for this Schedule. Default: 1. |
| `gcloud workbench schedules create` | `--max-runs=MAX_RUNS` | REQUIRED FLAGS | The max runs for the schedule. |
| `gcloud workbench schedules create` | `--start-time=START_TIME` | REQUIRED FLAGS | The timestamp after which the first run can be scheduled. |
| `gcloud workbench schedules create` | `--execution-display-name=EXECUTION_DISPLAY_NAME` | REQUIRED FLAGS | The display name of the execution. |
| `gcloud workbench schedules create` | `--gcs-output-uri=GCS_OUTPUT_URI` | REQUIRED FLAGS | The Cloud Storage location to upload notebook execution results to. |
| `gcloud workbench schedules create` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account to run the execution as |
| `gcloud workbench schedules create` | `--execution-timeout=EXECUTION_TIMEOUT` | REQUIRED FLAGS | The max running time of the execution job, as a duration. Default: "24h". |
| `gcloud workbench schedules create` | `--kernel-name=KERNEL_NAME` | REQUIRED FLAGS | The kernel name to use for the execution. Default: "python3". |
| `gcloud workbench schedules create` | `--gcs-notebook-uri=GCS_NOTEBOOK_URI` | REQUIRED FLAGS | The Cloud Storage uri pointing to the notebook. |
| `gcloud workbench schedules create` | `--generation=GENERATION` | REQUIRED FLAGS | The version of the Cloud Storage object to read. |
| `gcloud workbench schedules create` | `--accelerator-count=ACCELERATOR_COUNT` | REQUIRED FLAGS | The number of accelerators used by the runtime. |
| `gcloud workbench schedules create` | `--accelerator-type=ACCELERATOR_TYPE` | REQUIRED FLAGS | The type of hardware accelerator used by the runtime. |
| `gcloud workbench schedules create` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | The Compute Engine machine type selected for the runtime. Default: "e2-standard-4". |
| `gcloud workbench schedules create` | `--disk-size-gb=DISK_SIZE_GB` | REQUIRED FLAGS | The disk size of the runtime in GB. Default: 100. |
| `gcloud workbench schedules create` | `--disk-type=DISK_TYPE` | REQUIRED FLAGS | The type of the disk. |
| `gcloud workbench schedules create` | `--enable-internet-access` | REQUIRED FLAGS | Enable public internet access for the runtime. |
| `gcloud workbench schedules create` | `--network=NETWORK` | REQUIRED FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud workbench schedules create` | `--subnetwork=SUBNETWORK` | REQUIRED FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud workbench schedules create` | `--subnetwork-region=SUBNETWORK_REGION` | REQUIRED FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench schedules create` | `--kms-key=KMS_KEY` | REQUIRED FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud workbench schedules create` | `--kms-keyring=KMS_KEYRING` | REQUIRED FLAGS | KMS keyring id of the key. |
| `gcloud workbench schedules create` | `--kms-location=KMS_LOCATION` | REQUIRED FLAGS | Cloud location for the key. |
| `gcloud workbench schedules create` | `--kms-project=KMS_PROJECT` | REQUIRED FLAGS | Cloud project id for the key. |
| `gcloud workbench schedules delete` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud workbench schedules delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud workbench schedules delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench schedules describe` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud workbench schedules describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud workbench schedules list` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud workbench schedules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workbench schedules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workbench schedules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workbench schedules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workbench schedules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud workbench schedules pause` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud workbench schedules pause` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud workbench schedules resume` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud workbench schedules resume` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud workbench schedules resume` | `--enable-catch-up` | FLAGS | Enables backfilling missed runs when the schedule is resumed from PAUSED state. |
| `gcloud workbench schedules update` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud workbench schedules update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud workbench schedules update` | `--cron-schedule=CRON_SCHEDULE` | REQUIRED FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. |
| `gcloud workbench schedules update` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the schedule. |
| `gcloud workbench schedules update` | `--enable-queueing` | REQUIRED FLAGS | Enables new scheduled runs to be queued when max\_concurrent\_runs limit is reached. |
| `gcloud workbench schedules update` | `--end-time=END_TIME` | REQUIRED FLAGS | Timestamp after which no new runs can be scheduled. |
| `gcloud workbench schedules update` | `--max-concurrent-runs=MAX_CONCURRENT_RUNS` | REQUIRED FLAGS | Maximum number of runs that can be started concurrently for this Schedule. |
| `gcloud workbench schedules update` | `--max-runs=MAX_RUNS` | REQUIRED FLAGS | The max runs for the schedule. |
| `gcloud workbench schedules update` | `--start-time=START_TIME` | REQUIRED FLAGS | The timestamp after which the first run can be scheduled. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `pause` / `resume` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SCHEDULE_ID`), also in their descriptions.
- Corrected from the official docs: the `--cron-schedule` description of `gcloud workbench schedules create` / `update` in `gcloud help` gives the examples as "CRON_TZ=America/New_York 1 * * * " and "TZ=America/New_York 1 * * * " with four fields; the help text in the Google Cloud CLI 593.0.0 source (`googlecloudsdk/command_lib/notebook_executor/flags.py`) writes both as "1 * * * *" with five fields, and one `*` is lost when the help is rendered. A four-field expression is not a valid cron schedule, so this page writes the five-field form of the source (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud workbench schedules create` example on the same line as the sentence before it ("... command:        $ gcloud workbench schedules create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/schedules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
