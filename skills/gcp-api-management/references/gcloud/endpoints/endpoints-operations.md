---
source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/operations
---

# gcloud endpoints operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud endpoints operations describe

```text
NAME
    gcloud endpoints operations describe - describes an operation resource for
        a given operation name

SYNOPSIS
    gcloud endpoints operations describe OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will return information about an operation given the name of
    that operation.

    Note that the operations/ prefix of the operation name is optional and may
    be omitted.

EXAMPLES
    To describe an operation resource named
    operations/serviceConfigs.my-service.1, run:

        $ gcloud endpoints operations describe serviceConfigs.my-service.1

POSITIONAL ARGUMENTS
     OPERATION
        The name of the operation to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints operations describe

        $ gcloud beta endpoints operations describe
```

### gcloud endpoints operations list

```text
NAME
    gcloud endpoints operations list - list operations for a project

SYNOPSIS
    gcloud endpoints operations list [--filter=EXPRESSION] [--service=SERVICE]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will list operations for a service, optionally matching a
    particular filter.

EXAMPLES
    To list all operations for a service named api.endpoints.proj.cloud.goog,
    run:

        $ gcloud endpoints operations list \
            --service=api.endpoints.proj.cloud.goog

    To list only operations which are complete, add the --filter argument with
    a status filter:

        $ gcloud endpoints operations list \
            --service=api.endpoints.proj.cloud.goog --filter='done = true'

    To list only operations begun after a certain point in time, add the
    --filter argument with an ISO 8601 datetime startTime filter:

        $ gcloud endpoints operations list \
            --service=api.endpoints.proj.cloud.goog \
            --filter='startTime >= "2017-02-01"'

FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates as True then that item is listed.

        The available filter fields are startTime and done. Unrecognized fields
        will cause an error.

        startTime is an ISO 8601 datetime and supports >=, >, <=, and <
        operators. The datetime value must be wrapped in quotation marks. For
        example:

            --filter='startTime < "2017-03-20T16:02:32"'

        done is a boolean value and supports = and != operators.

     --service=SERVICE
        The name of the service for which to list operations.

LIST COMMAND FLAGS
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
    These variants are also available:

        $ gcloud alpha endpoints operations list

        $ gcloud beta endpoints operations list
```

### gcloud endpoints operations wait

```text
NAME
    gcloud endpoints operations wait - waits for an operation to complete

SYNOPSIS
    gcloud endpoints operations wait OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will block until an operation has been marked as complete.

    Note that the operations/ prefix of the operation name is optional and may
    be omitted.

EXAMPLES
    To wait on an operation named operations/serviceConfigs.my-service.1 to
    complete, run:

        $ gcloud endpoints operations wait serviceConfigs.my-service.1

POSITIONAL ARGUMENTS
     OPERATION
        The name of the operation on which to wait.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints operations wait

        $ gcloud beta endpoints operations wait
```

### gcloud beta endpoints operations describe

```text
NAME
    gcloud beta endpoints operations describe - describes an operation resource
        for a given operation name

SYNOPSIS
    gcloud beta endpoints operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints operations list

```text
NAME
    gcloud beta endpoints operations list - list operations for a project

SYNOPSIS
    gcloud beta endpoints operations list [--filter=EXPRESSION]
        [--service=SERVICE] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints operations wait

```text
NAME
    gcloud beta endpoints operations wait - waits for an operation to complete

SYNOPSIS
    gcloud beta endpoints operations wait OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints operations describe

```text
NAME
    gcloud alpha endpoints operations describe - describes an operation
        resource for a given operation name

SYNOPSIS
    gcloud alpha endpoints operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints operations list

```text
NAME
    gcloud alpha endpoints operations list - list operations for a project

SYNOPSIS
    gcloud alpha endpoints operations list [--filter=EXPRESSION]
        [--service=SERVICE] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints operations wait

```text
NAME
    gcloud alpha endpoints operations wait - waits for an operation to complete

SYNOPSIS
    gcloud alpha endpoints operations wait OPERATION [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud endpoints operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | The name of the operation to describe. |
| `gcloud endpoints operations list` | `--filter=EXPRESSION` | FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud endpoints operations list` | `--service=SERVICE` | FLAGS | The name of the service for which to list operations. |
| `gcloud endpoints operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud endpoints operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud endpoints operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud endpoints operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud endpoints operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | The name of the operation on which to wait. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
