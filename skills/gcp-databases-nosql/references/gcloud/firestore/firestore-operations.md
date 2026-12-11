---
source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/operations
---

# gcloud firestore operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud firestore operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore operations cancel - cancel a currently-running Cloud
        Firestore admin operation

SYNOPSIS
    gcloud firestore operations cancel NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a currently-running Cloud Firestore admin operation.

EXAMPLES
    To cancel the currently-running exampleOperationId operation, run:

        $ gcloud firestore operations cancel exampleOperationId \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The unique name of the Operation to cancel, formatted as either the
        full or relative resource path:

            projects/my-app-id/databases/(default)/operations/foo

        or:

            foo

FLAGS
     --database=DATABASE; default="(default)"
        The database to operate on. The default value is (default).

        For example, to operate on database foo:

            $ gcloud firestore operations cancel --database='foo'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore operations cancel

        $ gcloud beta firestore operations cancel
```

### gcloud firestore operations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore operations delete - delete a completed Cloud Firestore
        admin operation

SYNOPSIS
    gcloud firestore operations delete NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a completed Cloud Firestore admin operation.

EXAMPLES
    To delete the completed exampleOperationId operation, run:

        $ gcloud firestore operations delete exampleOperationId \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The unique name of the operation to delete, formatted as either the
        full or relative resource path:

            projects/my-app-id/databases/(default)/operations/foo

        or:

            foo

FLAGS
     --database=DATABASE; default="(default)"
        The database to operate on. The default value is (default).

        For example, to operate on database foo:

            $ gcloud firestore operations delete --database='foo'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore operations delete

        $ gcloud beta firestore operations delete
```

### gcloud firestore operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore operations describe - retrieves information about a Cloud
        Firestore admin operation

SYNOPSIS
    gcloud firestore operations describe NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves information about a Cloud Firestore admin operation.

EXAMPLES
    To retrieve information about the exampleOperationId operation, run:

        $ gcloud firestore operations describe exampleOperationId \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The unique name of the Operation to retrieve, formatted as either the
        full or relative resource path:

            projects/my-app-id/databases/(default)/operations/foo

        or:

            foo

FLAGS
     --database=DATABASE; default="(default)"
        The database to operate on. The default value is (default).

        For example, to operate on database foo:

            $ gcloud firestore operations describe --database='foo'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore operations describe

        $ gcloud beta firestore operations describe
```

### gcloud firestore operations list

```text
NAME
    gcloud firestore operations list - list pending Cloud Firestore admin
        operations and their status

SYNOPSIS
    gcloud firestore operations list [--database=DATABASE; default="(default)"]
        [--filter=EXPRESSION] [--limit=LIMIT; default=100]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Filters are case-sensitive and have the following syntax:

        field = value [AND [field = value]] ...

    Only the logical AND operator is supported; space-separated items are
    treated as having an implicit AND operator.

EXAMPLES
    To retrieve information about recent operations, run:

        $ gcloud firestore operations list

    To only list operations that are done, run:

        $ gcloud firestore operations list --filter="done:true"

FLAGS
     --database=DATABASE; default="(default)"
        The database to operate on. The default value is (default).

        For example, to operate on database foo:

            $ gcloud firestore operations list --database='foo'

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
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
    These variants are also available:

        $ gcloud alpha firestore operations list

        $ gcloud beta firestore operations list
```

### gcloud beta firestore operations cancel

```text
NAME
    gcloud beta firestore operations cancel - cancel a currently-running Cloud
        Firestore admin operation

SYNOPSIS
    gcloud beta firestore operations cancel NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore operations delete

```text
NAME
    gcloud beta firestore operations delete - delete a completed Cloud
        Firestore admin operation

SYNOPSIS
    gcloud beta firestore operations delete NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore operations describe

```text
NAME
    gcloud beta firestore operations describe - retrieves information about a
        Cloud Firestore admin operation

SYNOPSIS
    gcloud beta firestore operations describe NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore operations list

```text
NAME
    gcloud beta firestore operations list - list pending Cloud Firestore admin
        operations and their status

SYNOPSIS
    gcloud beta firestore operations list
        [--database=DATABASE; default="(default)"] [--filter=EXPRESSION]
        [--limit=LIMIT; default=100] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore operations cancel

```text
NAME
    gcloud alpha firestore operations cancel - cancel a currently-running Cloud
        Firestore admin operation

SYNOPSIS
    gcloud alpha firestore operations cancel NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore operations delete

```text
NAME
    gcloud alpha firestore operations delete - delete a completed Cloud
        Firestore admin operation

SYNOPSIS
    gcloud alpha firestore operations delete NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore operations describe

```text
NAME
    gcloud alpha firestore operations describe - retrieves information about a
        Cloud Firestore admin operation

SYNOPSIS
    gcloud alpha firestore operations describe NAME
        [--database=DATABASE; default="(default)"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore operations list

```text
NAME
    gcloud alpha firestore operations list - list pending Cloud Firestore admin
        operations and their status

SYNOPSIS
    gcloud alpha firestore operations list
        [--database=DATABASE; default="(default)"] [--filter=EXPRESSION]
        [--limit=LIMIT; default=100] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore operations wait

```text
NAME
    gcloud alpha firestore operations wait - waits a Cloud Firestore admin
        operation to complete

SYNOPSIS
    gcloud alpha firestore operations wait NAME [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait a Cloud Firestore admin operation exampleOperationId to complete,
    run:

        $ gcloud alpha firestore operations wait exampleOperationId
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud firestore operations cancel` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to cancel, formatted as either the full or relative resource path: |
| `gcloud firestore operations cancel` | `--database=DATABASE` | FLAGS | The database to operate on. Default: "(default)". |
| `gcloud firestore operations delete` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the operation to delete, formatted as either the full or relative resource path: |
| `gcloud firestore operations delete` | `--database=DATABASE` | FLAGS | The database to operate on. Default: "(default)". |
| `gcloud firestore operations describe` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to retrieve, formatted as either the full or relative resource path: |
| `gcloud firestore operations describe` | `--database=DATABASE` | FLAGS | The database to operate on. Default: "(default)". |
| `gcloud firestore operations list` | `--database=DATABASE` | FLAGS | The database to operate on. Default: "(default)". |
| `gcloud firestore operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud firestore operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 100. |
| `gcloud firestore operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud firestore operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud firestore operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha firestore operations wait` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to retrieve, formatted as full resource path: |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
