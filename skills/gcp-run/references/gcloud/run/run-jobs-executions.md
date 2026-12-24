---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/jobs/executions
---

# gcloud run jobs executions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run jobs executions cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run jobs executions cancel - cancel an execution

SYNOPSIS
    gcloud run jobs executions cancel EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel an execution.

EXAMPLES
    To cancel an execution:

        $ gcloud run jobs executions cancel EXECUTION_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Execution resource - Execution to cancel. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument EXECUTION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXECUTION
          ID of the Execution or fully qualified identifier for the Execution.

          To set the executions attribute:
          + provide the argument EXECUTION on the command line.

FLAGS
     --[no-]async
        Return immediately, without waiting for the operation in progress to
        complete. Defaults to --no-async. Use --async to enable and --no-async
        to disable.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions cancel

        $ gcloud beta run jobs executions cancel
```

### gcloud run jobs executions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run jobs executions delete - delete an execution

SYNOPSIS
    gcloud run jobs executions delete EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an execution.

EXAMPLES
    To delete an execution:

        $ gcloud run jobs executions delete EXECUTION_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Execution resource - Execution to delete. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument EXECUTION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXECUTION
          ID of the Execution or fully qualified identifier for the Execution.

          To set the executions attribute:
          + provide the argument EXECUTION on the command line.

FLAGS
     --[no-]async
        Return immediately, without waiting for the operation in progress to
        complete. Defaults to --no-async. Use --async to enable and --no-async
        to disable.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions delete

        $ gcloud beta run jobs executions delete
```

### gcloud run jobs executions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run jobs executions describe - obtain details about executions

SYNOPSIS
    gcloud run jobs executions describe EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Obtain details about executions.

EXAMPLES
    To describe an execution:

        $ gcloud run jobs executions describe EXECUTION_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Execution resource - Execution to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument EXECUTION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXECUTION
          ID of the Execution or fully qualified identifier for the Execution.

          To set the executions attribute:
          + provide the argument EXECUTION on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions describe

        $ gcloud beta run jobs executions describe
```

### gcloud run jobs executions describe-latest

Adapted (not in the official docs): in this help text, the `describe-latest` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run jobs executions describe-latest - obtain details about the
        latest execution of a job

SYNOPSIS
    gcloud run jobs executions describe-latest --job=JOB
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Obtain details about the latest execution of a job.

EXAMPLES
    To describe the latest execution of a job:

        $ gcloud run jobs executions describe-latest --job=JOB_ID \
            --project=PROJECT_ID

REQUIRED FLAGS
     Job resource - Job to describe the latest execution of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --job=JOB
          ID of the Job or fully qualified identifier for the Job.

          To set the jobs attribute:
          + provide the argument --job on the command line.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions describe-latest

        $ gcloud beta run jobs executions describe-latest
```

### gcloud run jobs executions list

```text
NAME
    gcloud run jobs executions list - list executions

SYNOPSIS
    gcloud run jobs executions list [--endpoint-mode=ENDPOINT_MODE] [--job=JOB]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List executions.

EXAMPLES
    To list all executions in all regions:

        $ gcloud run jobs executions list

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --job=JOB
        Limit matched resources to the given job.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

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

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions list

        $ gcloud beta run jobs executions list
```

### gcloud run jobs executions tasks describe

```text
NAME
    gcloud run jobs executions tasks describe - obtain details about tasks

SYNOPSIS
    gcloud run jobs executions tasks describe TASK
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Obtain details about tasks.

EXAMPLES
    To describe a task:

        $ gcloud run jobs executions tasks describe my-task

POSITIONAL ARGUMENTS
     Task resource - Task to describe. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument TASK on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TASK
          ID of the Task or fully qualified identifier for the Task.

          To set the tasks attribute:
          + provide the argument TASK on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions tasks describe

        $ gcloud beta run jobs executions tasks describe
```

### gcloud run jobs executions tasks list

```text
NAME
    gcloud run jobs executions tasks list - list tasks

SYNOPSIS
    gcloud run jobs executions tasks list --execution=EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION] [--succeeded]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List tasks.

EXAMPLES
    To list all tasks for an execution:

        $ gcloud run jobs executions tasks list --execution=my-execution

REQUIRED FLAGS
     Execution resource - Execution for which to list tasks. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --execution on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --execution=EXECUTION
          ID of the Execution or fully qualified identifier for the Execution.

          To set the executions attribute:
          + provide the argument --execution on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

     --succeeded
        Include succeeded tasks.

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

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run jobs executions tasks list

        $ gcloud beta run jobs executions tasks list
```

### gcloud beta run jobs executions cancel

```text
NAME
    gcloud beta run jobs executions cancel - cancel an execution

SYNOPSIS
    gcloud beta run jobs executions cancel EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions delete

```text
NAME
    gcloud beta run jobs executions delete - delete an execution

SYNOPSIS
    gcloud beta run jobs executions delete EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions describe

```text
NAME
    gcloud beta run jobs executions describe - obtain details about executions

SYNOPSIS
    gcloud beta run jobs executions describe EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions describe-latest

```text
NAME
    gcloud beta run jobs executions describe-latest - obtain details about the
        latest execution of a job

SYNOPSIS
    gcloud beta run jobs executions describe-latest --job=JOB
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions list

```text
NAME
    gcloud beta run jobs executions list - list executions

SYNOPSIS
    gcloud beta run jobs executions list [--endpoint-mode=ENDPOINT_MODE]
        [--job=JOB] [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions logs read

```text
NAME
    gcloud beta run jobs executions logs read - read logs for Cloud Run job
        executions

SYNOPSIS
    gcloud beta run jobs executions logs read EXECUTION
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To read log entries from for a Cloud Run job execution, run:

        $ gcloud beta run jobs executions logs read my-job-execution

    To read log entries with severity ERROR or higher, run:

        $ gcloud beta run jobs executions logs read my-job-execution \
            --log-filter="severity>=ERROR"

    To read log entries written in a specific time window, run:

        $ gcloud beta run jobs executions logs read my-job-execution \
            --log-filter='timestamp<="2015-05-31T23:59:59Z" AND
         timestamp>="2015-05-31T00:00:00Z"'

    To read up to 10 log entries in your job payloads that include the word
    SearchText and format the output in JSON format, run:

        $ gcloud beta run jobs executions logs read my-job-execution \
            --log-filter="textPayload:SearchText" --limit=10 --format=json

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

### gcloud beta run jobs executions logs tail

```text
NAME
    gcloud beta run jobs executions logs tail - tail logs for Cloud Run job
        executions

SYNOPSIS
    gcloud beta run jobs executions logs tail EXECUTION
        [--log-filter=LOG_FILTER] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To tail log entries for a Cloud Run job exeuction, run:

        $ gcloud beta run jobs executions logs tail my-job-execution

    To tail log entries with severity ERROR or higher, run:

        $ gcloud beta run jobs executions logs tail my-job-execution \
            --log-filter="severity>=ERROR"

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

### gcloud beta run jobs executions tasks describe

```text
NAME
    gcloud beta run jobs executions tasks describe - obtain details about tasks

SYNOPSIS
    gcloud beta run jobs executions tasks describe TASK
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run jobs executions tasks list

```text
NAME
    gcloud beta run jobs executions tasks list - list tasks

SYNOPSIS
    gcloud beta run jobs executions tasks list --execution=EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION] [--succeeded]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions cancel

```text
NAME
    gcloud alpha run jobs executions cancel - cancel an execution

SYNOPSIS
    gcloud alpha run jobs executions cancel EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions delete

```text
NAME
    gcloud alpha run jobs executions delete - delete an execution

SYNOPSIS
    gcloud alpha run jobs executions delete EXECUTION [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions describe

```text
NAME
    gcloud alpha run jobs executions describe - obtain details about executions

SYNOPSIS
    gcloud alpha run jobs executions describe EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions describe-latest

```text
NAME
    gcloud alpha run jobs executions describe-latest - obtain details about the
        latest execution of a job

SYNOPSIS
    gcloud alpha run jobs executions describe-latest --job=JOB
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions list

```text
NAME
    gcloud alpha run jobs executions list - list executions

SYNOPSIS
    gcloud alpha run jobs executions list [--endpoint-mode=ENDPOINT_MODE]
        [--job=JOB] [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions logs read

```text
NAME
    gcloud alpha run jobs executions logs read - read logs for Cloud Run job
        executions

SYNOPSIS
    gcloud alpha run jobs executions logs read EXECUTION
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions logs tail

```text
NAME
    gcloud alpha run jobs executions logs tail - tail logs for Cloud Run job
        executions

SYNOPSIS
    gcloud alpha run jobs executions logs tail EXECUTION
        [--log-filter=LOG_FILTER] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions tasks describe

```text
NAME
    gcloud alpha run jobs executions tasks describe - obtain details about
        tasks

SYNOPSIS
    gcloud alpha run jobs executions tasks describe TASK
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs executions tasks list

```text
NAME
    gcloud alpha run jobs executions tasks list - list tasks

SYNOPSIS
    gcloud alpha run jobs executions tasks list --execution=EXECUTION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION] [--succeeded]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run jobs executions cancel` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the Execution or fully qualified identifier for the Execution. |
| `gcloud run jobs executions cancel` | `--[no-]async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run jobs executions cancel` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions cancel` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions delete` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the Execution or fully qualified identifier for the Execution. |
| `gcloud run jobs executions delete` | `--[no-]async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run jobs executions delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions delete` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions describe` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the Execution or fully qualified identifier for the Execution. |
| `gcloud run jobs executions describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions describe` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions describe-latest` | `--job=JOB` | REQUIRED FLAGS | ID of the Job or fully qualified identifier for the Job. |
| `gcloud run jobs executions describe-latest` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions describe-latest` | `--region=REGION` | OPTIONAL FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions list` | `--job=JOB` | FLAGS | Limit matched resources to the given job. |
| `gcloud run jobs executions list` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud run jobs executions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud run jobs executions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud run jobs executions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud run jobs executions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud run jobs executions tasks describe` | `TASK` | POSITIONAL ARGUMENTS | ID of the Task or fully qualified identifier for the Task. |
| `gcloud run jobs executions tasks describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions tasks describe` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions tasks list` | `--execution=EXECUTION` | REQUIRED FLAGS | ID of the Execution or fully qualified identifier for the Execution. |
| `gcloud run jobs executions tasks list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs executions tasks list` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs executions tasks list` | `--succeeded` | FLAGS | Include succeeded tasks. |
| `gcloud run jobs executions tasks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud run jobs executions tasks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud run jobs executions tasks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud run jobs executions tasks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud run jobs executions tasks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta run jobs executions logs read` | `EXECUTION` | POSITIONAL ARGUMENTS | Name for a Cloud Run job execution. |
| `gcloud beta run jobs executions logs read` | `--freshness=FRESHNESS` | FLAGS | Return entries that are not older than this value. Default: "1d". |
| `gcloud beta run jobs executions logs read` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud beta run jobs executions logs read` | `--order=ORDER` | FLAGS | Ordering of returned log entries based on timestamp field. Default: "desc". |
| `gcloud beta run jobs executions logs read` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud beta run jobs executions logs read` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta run jobs executions logs tail` | `EXECUTION` | POSITIONAL ARGUMENTS | Name for a Cloud Run job. |
| `gcloud beta run jobs executions logs tail` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud beta run jobs executions logs tail` | `--region=REGION` | FLAGS | Region in which the resource can be found. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EXECUTION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `describe-latest` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/jobs/executions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
