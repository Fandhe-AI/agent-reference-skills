---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/worker-pools/revisions
---

# gcloud run worker-pools revisions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run worker-pools revisions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run worker-pools revisions delete - delete a worker pool revision

SYNOPSIS
    gcloud run worker-pools revisions delete
        (WORKER_POOL_REVISION : --region=REGION --worker-pool=WORKER_POOL)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a worker pool revision.

EXAMPLES
    To delete a revision rev1 of a worker pool worker1 in us-central1:

        $ gcloud run worker-pools revisions delete rev1 \
          --region=us-central1 --worker-pool=worker1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WorkerPoolRevision resource - Worker pool revision to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument WORKER_POOL_REVISION on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKER_POOL_REVISION
          ID of the WorkerPoolRevision or fully qualified identifier for the
          WorkerPoolRevision.

          To set the revision attribute:
          + provide the argument WORKER_POOL_REVISION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud region for the WorkerPoolRevision. Overrides the default
          run/region property value for this command invocation.

          To set the region attribute:
          + provide the argument WORKER_POOL_REVISION on the command line
            with a fully specified name;
          + provide the argument --region on the command line;
          + set the property run/region;
          + specify the region from an interactive prompt.

       --worker-pool=WORKER_POOL
          WorkerPool for the WorkerPoolRevision.

          To set the worker-pool attribute:
          + provide the argument WORKER_POOL_REVISION on the command line
            with a fully specified name;
          + provide the argument --worker-pool on the command line;
          + specify the workerpool name from an interactive prompt.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

        $ gcloud alpha run worker-pools revisions delete

        $ gcloud beta run worker-pools revisions delete
```

### gcloud run worker-pools revisions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run worker-pools revisions describe - obtain details about a given
        worker pool revision

SYNOPSIS
    gcloud run worker-pools revisions describe WORKER_POOL_REVISION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Obtain details about a given worker pool revision.

EXAMPLES
    To describe a revision rev.1 in us-central1:

        $ gcloud run worker-pools revisions describe rev.1 \
          --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - Worker pool revision to describe. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument WORKER_POOL_REVISION on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKER_POOL_REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument WORKER_POOL_REVISION on the command line.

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

        $ gcloud alpha run worker-pools revisions describe

        $ gcloud beta run worker-pools revisions describe
```

### gcloud run worker-pools revisions list

```text
NAME
    gcloud run worker-pools revisions list - list available worker pool
        revisions

SYNOPSIS
    gcloud run worker-pools revisions list [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--worker-pool=WORKER_POOL] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List available worker pool revisions.

EXAMPLES
    To list all revisions in a worker pool foo:

        $ gcloud run worker-pools revisions list --worker-pool=foo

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

     --worker-pool=WORKER_POOL
        Limit matched revisions to the given worker.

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

        $ gcloud alpha run worker-pools revisions list

        $ gcloud beta run worker-pools revisions list
```

### gcloud beta run worker-pools revisions delete

```text
NAME
    gcloud beta run worker-pools revisions delete - delete a worker pool
        revision

SYNOPSIS
    gcloud beta run worker-pools revisions delete
        (WORKER_POOL_REVISION : --region=REGION --worker-pool=WORKER_POOL)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run worker-pools revisions describe

```text
NAME
    gcloud beta run worker-pools revisions describe - obtain details about a
        given worker pool revision

SYNOPSIS
    gcloud beta run worker-pools revisions describe WORKER_POOL_REVISION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run worker-pools revisions list

```text
NAME
    gcloud beta run worker-pools revisions list - list available worker pool
        revisions

SYNOPSIS
    gcloud beta run worker-pools revisions list [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--worker-pool=WORKER_POOL] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run worker-pools revisions delete

```text
NAME
    gcloud alpha run worker-pools revisions delete - delete a worker pool
        revision

SYNOPSIS
    gcloud alpha run worker-pools revisions delete
        (WORKER_POOL_REVISION : --region=REGION --worker-pool=WORKER_POOL)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run worker-pools revisions describe

```text
NAME
    gcloud alpha run worker-pools revisions describe - obtain details about a
        given worker pool revision

SYNOPSIS
    gcloud alpha run worker-pools revisions describe WORKER_POOL_REVISION
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run worker-pools revisions list

```text
NAME
    gcloud alpha run worker-pools revisions list - list available worker pool
        revisions

SYNOPSIS
    gcloud alpha run worker-pools revisions list
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [--worker-pool=WORKER_POOL] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run worker-pools revisions logs read

```text
NAME
    gcloud alpha run worker-pools revisions logs read - read logs for a Cloud
        Run worker pool revision

SYNOPSIS
    gcloud alpha run worker-pools revisions logs read REVISION
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To read log entries from for a Cloud Run worker pool revision, run:

        $ gcloud alpha run worker-pools revisions logs read my-revision

    To read log entries with severity ERROR or higher, run:

        $ gcloud alpha run worker-pools revisions logs read my-revision \
            --log-filter="severity>=ERROR"

    To read log entries written in a specific time window, run:

        $ gcloud alpha run worker-pools revisions logs read my-revision \
            --log-filter='timestamp<="2015-05-31T23:59:59Z" AND
         timestamp>="2015-05-31T00:00:00Z"'

    To read up to 10 log entries in your revision payloads that include the
    word SearchText and format the output in JSON format, run:

        $ gcloud alpha run worker-pools revisions logs read my-revision \
            --log-filter="textPayload:SearchText" --limit=10 --format=json

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud alpha run worker-pools revisions logs read my-revision \
    --log-filter='timestamp<="2015-05-31T23:59:59Z" AND timestamp>="2015-05-31T00:00:00Z"'
```

### gcloud alpha run worker-pools revisions logs tail

```text
NAME
    gcloud alpha run worker-pools revisions logs tail - tail logs for a Cloud
        Run worker pool revision

SYNOPSIS
    gcloud alpha run worker-pools revisions logs tail REVISION
        [--log-filter=LOG_FILTER] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To tail log entries for a Cloud Run worker pool revision, run:

        $ gcloud alpha run worker-pools revisions logs tail my-revision

    To tail log entries with severity ERROR or higher, run:

        $ gcloud alpha run worker-pools revisions logs tail my-revision \
            --log-filter="severity>=ERROR"

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run worker-pools revisions delete` | `WORKER_POOL_REVISION` | POSITIONAL ARGUMENTS | ID of the WorkerPoolRevision or fully qualified identifier for the WorkerPoolRevision. |
| `gcloud run worker-pools revisions delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the WorkerPoolRevision. |
| `gcloud run worker-pools revisions delete` | `--worker-pool=WORKER_POOL` | POSITIONAL ARGUMENTS | WorkerPool for the WorkerPoolRevision. |
| `gcloud run worker-pools revisions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run worker-pools revisions delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run worker-pools revisions describe` | `WORKER_POOL_REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud run worker-pools revisions describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run worker-pools revisions describe` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run worker-pools revisions list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run worker-pools revisions list` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run worker-pools revisions list` | `--worker-pool=WORKER_POOL` | FLAGS | Limit matched revisions to the given worker. |
| `gcloud run worker-pools revisions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud run worker-pools revisions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud run worker-pools revisions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud run worker-pools revisions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud run worker-pools revisions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha run worker-pools revisions logs read` | `REVISION` | POSITIONAL ARGUMENTS | Name for a Cloud Run worker pool revision. |
| `gcloud alpha run worker-pools revisions logs read` | `--freshness=FRESHNESS` | FLAGS | Return entries that are not older than this value. Default: "1d". |
| `gcloud alpha run worker-pools revisions logs read` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud alpha run worker-pools revisions logs read` | `--order=ORDER` | FLAGS | Ordering of returned log entries based on timestamp field. Default: "desc". |
| `gcloud alpha run worker-pools revisions logs read` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha run worker-pools revisions logs tail` | `REVISION` | POSITIONAL ARGUMENTS | Name for a Cloud Run worker pool revision. |
| `gcloud alpha run worker-pools revisions logs tail` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/worker-pools/revisions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
