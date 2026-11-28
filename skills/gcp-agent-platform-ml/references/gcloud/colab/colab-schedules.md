---
source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/schedules
---

# gcloud colab schedules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud colab schedules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NOTEBOOK_RUNTIME_TEMPLATE_ID`); the example starts on its own line instead of after "command:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the cron expressions in the `--cron-schedule` description have five fields (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules create - create a schedule

SYNOPSIS
    gcloud colab schedules create
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          (--execution-display-name=EXECUTION_DISPLAY_NAME
          --gcs-output-uri=GCS_OUTPUT_URI
          --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
          ([--dataform-repository-name=DATAFORM_REPOSITORY_NAME
          : --commit-sha=COMMIT_SHA] | [--gcs-notebook-uri=GCS_NOTEBOOK_URI
          : --generation=GENERATION]) (--service-account=SERVICE_ACCOUNT
          | --user-email=USER_EMAIL)
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h")
          : --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS;
          default=1 --max-runs=MAX_RUNS --start-time=START_TIME)
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a schedule to run a Colab Enterprise notebook execution job.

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
      o compute configured from runtime template my-runtime-template-id,
      o running with service account
        my-service-account@my-project.iam.gserviceaccount.com,
      o with results uploaded to Cloud Storage bucket gs://my-bucket/results

    Run the following command:

        $ gcloud colab schedules create --region=us-central1 \
            --display-name=my-schedule \
            --cron-schedule='TZ=America/Los_Angeles * * * * *' \
            --max-concurrent-runs=1 --start-time=2025-01-01T00:00:00-06:00 \
            --execution-display-name=my-execution \
            --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE_ID \
            --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb \
            --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results \
            --project=PROJECT_ID

REQUIRED FLAGS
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

         Notebook runtime template resource - The runtime template specifying
         the compute configuration for the notebook execution. The runtime
         template should be in the same region as the execution. This
         represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --notebook-runtime-template on the command
            line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the region attribute:
          - provide the argument --notebook-runtime-template on the command
            line with a fully specified name;
          - provide the argument --region on the command line;
          - set the property colab/region.

         This must be specified.

           --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
              ID of the notebook runtime template or fully qualified identifier
              for the notebook runtime template.

              To set the name attribute:
              o provide the argument --notebook-runtime-template on the
                command line.

         --execution-timeout=EXECUTION_TIMEOUT; default="24h"
            The max running time of the execution job, as a duration. See '$
            gcloud topic datetimes' for details on formatting the input
            duration.

         Source of the notebook to execute.

         Exactly one of these must be specified:

           The Dataform repository containing the notebook. Any notebook
           created from the Colab UI is automatically stored in a Dataform
           repository. The repository name can be found via the Dataform API by
           listing repositories in the same project and region as the notebook.

           Dataform repository resource - Unique name of the Dataform
           repository to source input notebook from. This represents a Cloud
           resource. (NOTE) Some attributes are not given arguments in this
           group but can be set in other ways.

           To set the project attribute:
            o provide the argument --dataform-repository-name on the command
              line with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           To set the region attribute:
            o provide the argument --dataform-repository-name on the command
              line with a fully specified name;
            o provide the argument --region on the command line;
            o set the property colab/region.

           This must be specified.

             --dataform-repository-name=DATAFORM_REPOSITORY_NAME
                ID of the dataform repository or fully qualified identifier for
                the dataform repository.

                To set the name attribute:
                * provide the argument --dataform-repository-name on the
                  command line.

           --commit-sha=COMMIT_SHA
              The commit SHA to read from the Dataform repository. If unset,
              the file will be read from HEAD.

           The Cloud Storage notebook source.

           --gcs-notebook-uri=GCS_NOTEBOOK_URI
              The Cloud Storage uri pointing to the notebook. Format:
              gs://bucket/notebook_file.ipynb

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --generation=GENERATION
              The version of the Cloud Storage object to read. If unset, the
              current version of the object will be used.

         Identity to run the execution as.

         Exactly one of these must be specified:

           --service-account=SERVICE_ACCOUNT
              The service account to run the execution as.

           --user-email=USER_EMAIL
              The user email to run the execution as. This requires the
              provided runtime template to have end user credentials enabled.

OPTIONAL FLAGS
     Region resource - Cloud region to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab schedules create
```

### gcloud colab schedules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules delete - delete a schedule

SYNOPSIS
    gcloud colab schedules delete (SCHEDULE : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Colab Enterprise notebook execution schedule.

EXAMPLES
    To delete a schedule with id SCHEDULE_ID, in region us-central1, run:

        $ gcloud colab schedules delete SCHEDULE_ID --region=us-central1 \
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

        $ gcloud beta colab schedules delete
```

### gcloud colab schedules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules describe - describe a schedule

SYNOPSIS
    gcloud colab schedules describe (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Colab Enterprise notebook execution schedule.

EXAMPLES
    To describe a schedule with id SCHEDULE_ID in region us-central1, run:

        $ gcloud colab schedules describe SCHEDULE_ID --region=us-central1 \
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

        $ gcloud beta colab schedules describe
```

### gcloud colab schedules list

```text
NAME
    gcloud colab schedules list - list your Colab Enterprise notebook execution
        schedules

SYNOPSIS
    gcloud colab schedules list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Colab Enterprise notebook execution schedules in a
    given region.

EXAMPLES
    To list your schedules in region us-central1, run:

        $ gcloud colab schedules list --region=us-central1

FLAGS
     Region resource - Cloud region for which to list all schedules. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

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

        $ gcloud beta colab schedules list
```

### gcloud colab schedules pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules pause - pause a schedule

SYNOPSIS
    gcloud colab schedules pause (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Pause a Colab Enterprise notebook execution schedule.

EXAMPLES
    To pause a schedule with id SCHEDULE_ID, in region us-central1, run:

        $ gcloud colab schedules pause SCHEDULE_ID --region=us-central1 \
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

        $ gcloud beta colab schedules pause
```

### gcloud colab schedules resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules resume - resume a schedule

SYNOPSIS
    gcloud colab schedules resume (SCHEDULE : --region=REGION)
        [--enable-catch-up] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume a Colab Enterprise notebook execution schedule.

EXAMPLES
    To resume a paused schedule with id SCHEDULE_ID, in region us-central1,
    run:

        $ gcloud colab schedules resume SCHEDULE_ID --region=us-central1 \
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

        $ gcloud beta colab schedules resume
```

### gcloud colab schedules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEDULE_ID`), also in its description; the cron expressions in the `--cron-schedule` description have five fields (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab schedules update - update a schedule

SYNOPSIS
    gcloud colab schedules update (SCHEDULE : --region=REGION)
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS
          --max-runs=MAX_RUNS --start-time=START_TIME) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Colab Enterprise notebook execution schedule.

EXAMPLES
    To update the cron schedule and max runs of a schedule with id SCHEDULE_ID,
    in region us-central1, run:

        $ gcloud colab schedules update SCHEDULE_ID --region=us-central1 \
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

        $ gcloud beta colab schedules update
```

### gcloud beta colab schedules create

```text
NAME
    gcloud beta colab schedules create - create a schedule

SYNOPSIS
    gcloud beta colab schedules create
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          (--execution-display-name=EXECUTION_DISPLAY_NAME
          --gcs-output-uri=GCS_OUTPUT_URI
          --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
          ([--dataform-repository-name=DATAFORM_REPOSITORY_NAME
          : --commit-sha=COMMIT_SHA] | [--gcs-notebook-uri=GCS_NOTEBOOK_URI
          : --generation=GENERATION]) (--service-account=SERVICE_ACCOUNT
          | --user-email=USER_EMAIL)
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h")
          : --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS;
          default=1 --max-runs=MAX_RUNS --start-time=START_TIME)
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules delete

```text
NAME
    gcloud beta colab schedules delete - delete a schedule

SYNOPSIS
    gcloud beta colab schedules delete (SCHEDULE : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules describe

```text
NAME
    gcloud beta colab schedules describe - describe a schedule

SYNOPSIS
    gcloud beta colab schedules describe (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules list

```text
NAME
    gcloud beta colab schedules list - list your Colab Enterprise notebook
        execution schedules

SYNOPSIS
    gcloud beta colab schedules list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules pause

```text
NAME
    gcloud beta colab schedules pause - pause a schedule

SYNOPSIS
    gcloud beta colab schedules pause (SCHEDULE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules resume

```text
NAME
    gcloud beta colab schedules resume - resume a schedule

SYNOPSIS
    gcloud beta colab schedules resume (SCHEDULE : --region=REGION)
        [--enable-catch-up] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab schedules update

```text
NAME
    gcloud beta colab schedules update - update a schedule

SYNOPSIS
    gcloud beta colab schedules update (SCHEDULE : --region=REGION)
        (--cron-schedule=CRON_SCHEDULE --display-name=DISPLAY_NAME
          --enable-queueing --end-time=END_TIME
          --max-concurrent-runs=MAX_CONCURRENT_RUNS
          --max-runs=MAX_RUNS --start-time=START_TIME) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud colab schedules create` | `--cron-schedule=CRON_SCHEDULE` | REQUIRED FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. |
| `gcloud colab schedules create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the schedule. |
| `gcloud colab schedules create` | `--enable-queueing` | REQUIRED FLAGS | Enables new scheduled runs to be queued when max\_concurrent\_runs limit is reached. |
| `gcloud colab schedules create` | `--end-time=END_TIME` | REQUIRED FLAGS | Timestamp after which no new runs can be scheduled. |
| `gcloud colab schedules create` | `--max-concurrent-runs=MAX_CONCURRENT_RUNS` | REQUIRED FLAGS | Maximum number of runs that can be started concurrently for this Schedule. Default: 1. |
| `gcloud colab schedules create` | `--max-runs=MAX_RUNS` | REQUIRED FLAGS | The max runs for the schedule. |
| `gcloud colab schedules create` | `--start-time=START_TIME` | REQUIRED FLAGS | The timestamp after which the first run can be scheduled. |
| `gcloud colab schedules create` | `--execution-display-name=EXECUTION_DISPLAY_NAME` | REQUIRED FLAGS | The display name of the execution. |
| `gcloud colab schedules create` | `--gcs-output-uri=GCS_OUTPUT_URI` | REQUIRED FLAGS | The Cloud Storage location to upload notebook execution results to. |
| `gcloud colab schedules create` | `--notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE` | REQUIRED FLAGS | ID of the notebook runtime template or fully qualified identifier for the notebook runtime template. |
| `gcloud colab schedules create` | `--execution-timeout=EXECUTION_TIMEOUT` | REQUIRED FLAGS | The max running time of the execution job, as a duration. Default: "24h". |
| `gcloud colab schedules create` | `--dataform-repository-name=DATAFORM_REPOSITORY_NAME` | REQUIRED FLAGS | ID of the dataform repository or fully qualified identifier for the dataform repository. |
| `gcloud colab schedules create` | `--commit-sha=COMMIT_SHA` | REQUIRED FLAGS | The commit SHA to read from the Dataform repository. |
| `gcloud colab schedules create` | `--gcs-notebook-uri=GCS_NOTEBOOK_URI` | REQUIRED FLAGS | The Cloud Storage uri pointing to the notebook. |
| `gcloud colab schedules create` | `--generation=GENERATION` | REQUIRED FLAGS | The version of the Cloud Storage object to read. |
| `gcloud colab schedules create` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account to run the execution as. |
| `gcloud colab schedules create` | `--user-email=USER_EMAIL` | REQUIRED FLAGS | The user email to run the execution as. |
| `gcloud colab schedules create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab schedules delete` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud colab schedules delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud colab schedules delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab schedules describe` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud colab schedules describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud colab schedules list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab schedules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud colab schedules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud colab schedules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud colab schedules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud colab schedules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud colab schedules pause` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud colab schedules pause` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud colab schedules resume` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud colab schedules resume` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud colab schedules resume` | `--enable-catch-up` | FLAGS | Enables backfilling missed runs when the schedule is resumed from PAUSED state. |
| `gcloud colab schedules update` | `SCHEDULE` | POSITIONAL ARGUMENTS | ID of the schedule or fully qualified identifier for the schedule. |
| `gcloud colab schedules update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the schedule. |
| `gcloud colab schedules update` | `--cron-schedule=CRON_SCHEDULE` | REQUIRED FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. |
| `gcloud colab schedules update` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the schedule. |
| `gcloud colab schedules update` | `--enable-queueing` | REQUIRED FLAGS | Enables new scheduled runs to be queued when max\_concurrent\_runs limit is reached. |
| `gcloud colab schedules update` | `--end-time=END_TIME` | REQUIRED FLAGS | Timestamp after which no new runs can be scheduled. |
| `gcloud colab schedules update` | `--max-concurrent-runs=MAX_CONCURRENT_RUNS` | REQUIRED FLAGS | Maximum number of runs that can be started concurrently for this Schedule. |
| `gcloud colab schedules update` | `--max-runs=MAX_RUNS` | REQUIRED FLAGS | The max runs for the schedule. |
| `gcloud colab schedules update` | `--start-time=START_TIME` | REQUIRED FLAGS | The timestamp after which the first run can be scheduled. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `pause` / `resume` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NOTEBOOK_RUNTIME_TEMPLATE_ID`, `SCHEDULE_ID`), also in their descriptions.
- Corrected from the official docs: the `--cron-schedule` description of `gcloud colab schedules create` / `update` in `gcloud help` gives the examples as `CRON_TZ=America/New_York 1 * * *` and `TZ=America/New_York 1 * * *` with four fields; the help text in the Google Cloud CLI 593.0.0 source (`googlecloudsdk/command_lib/notebook_executor/flags.py`) writes both as `1 * * * *` with five fields, and one `*` is lost when the help is rendered. A four-field expression is not a valid cron schedule, so this page writes the five-field form of the source (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud colab schedules create` example on the same line as the sentence before it ("... command:        $ gcloud colab schedules create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/schedules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
