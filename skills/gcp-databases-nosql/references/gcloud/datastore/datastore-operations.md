---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastore/operations
---

# gcloud datastore operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastore operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastore operations cancel - cancel a currently-running Cloud
        Datastore admin operation

SYNOPSIS
    gcloud datastore operations cancel NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a currently-running Cloud Datastore admin operation.

EXAMPLES
    To cancel the currently-running operation with id exampleId, run:

        $ gcloud datastore operations cancel exampleId \
            --project=PROJECT_ID

    or

        $ gcloud datastore operations cancel \
            projects/PROJECT_ID/operations/exampleId

POSITIONAL ARGUMENTS
     NAME
        The unique name of the Operation to cancel, formatted as either the
        full or relative resource path:

            projects/my-app-id/operations/foo

        or:

            foo

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datastore operations cancel

        $ gcloud beta datastore operations cancel
```

### gcloud datastore operations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastore operations delete - delete a completed Cloud Datastore
        admin operation

SYNOPSIS
    gcloud datastore operations delete NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a completed Cloud Datastore admin operation.

EXAMPLES
    To delete the completed operation with id exampleId, run:

        $ gcloud datastore operations delete exampleId \
            --project=PROJECT_ID

    or

        $ gcloud datastore operations delete \
            projects/PROJECT_ID/operations/exampleId

POSITIONAL ARGUMENTS
     NAME
        The unique name of the Operation to delete, formatted as either the
        full or relative resource path:

            projects/my-app-id/operations/foo

        or:

            foo

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datastore operations delete

        $ gcloud beta datastore operations delete
```

### gcloud datastore operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastore operations describe - retrieves information about a Cloud
        Datastore admin operation

SYNOPSIS
    gcloud datastore operations describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves information about a Cloud Datastore admin operation.

EXAMPLES
    To see information on the operation with id exampleId, run:

        $ gcloud datastore operations describe exampleId \
            --project=PROJECT_ID

    or

        $ gcloud datastore operations describe \
            projects/PROJECT_ID/operations/exampleId

POSITIONAL ARGUMENTS
     NAME
        The unique name of the Operation to retrieve, formatted as either the
        full or relative resource path:

            projects/my-app-id/operations/foo

        or:

            foo

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datastore operations describe

        $ gcloud beta datastore operations describe
```

### gcloud datastore operations list

```text
NAME
    gcloud datastore operations list - list pending Cloud Datastore admin
        operations and their status

SYNOPSIS
    gcloud datastore operations list [--filter=EXPRESSION]
        [--limit=LIMIT; default=100] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Filters are case-sensitive and have the following syntax:

        field = value [AND [field = value]] ...

    where field is one of kind, namespace, type, or labels.[KEY], and [KEY] is
    a label key. kind and namespace may be * to query for operations on all
    kinds and/or all namespaces. type may be one of export_entities or
    import_entities.

    Only the logical AND operator is supported; space-separated items are
    treated as having an implicit AND operator.

EXAMPLES
    To see the list of all operations, run:

        $ gcloud datastore operations list

    To see the list of all export operations, run:

        $ gcloud datastore operations list --filter='type:export_entities'

    To see the list of all export operations for kind 'MyKind', run:

        $ gcloud datastore operations list \
            --filter='type:export_entities AND kind:MyKind'

    To see the list of all operations with particular labels, run:

        $ gcloud datastore operations list --filter='labels.run = daily'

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

        $ gcloud alpha datastore operations list

        $ gcloud beta datastore operations list
```

### gcloud beta datastore operations cancel

```text
NAME
    gcloud beta datastore operations cancel - cancel a currently-running Cloud
        Datastore admin operation

SYNOPSIS
    gcloud beta datastore operations cancel NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastore operations delete

```text
NAME
    gcloud beta datastore operations delete - delete a completed Cloud
        Datastore admin operation

SYNOPSIS
    gcloud beta datastore operations delete NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastore operations describe

```text
NAME
    gcloud beta datastore operations describe - retrieves information about a
        Cloud Datastore admin operation

SYNOPSIS
    gcloud beta datastore operations describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastore operations list

```text
NAME
    gcloud beta datastore operations list - list pending Cloud Datastore admin
        operations and their status

SYNOPSIS
    gcloud beta datastore operations list [--filter=EXPRESSION]
        [--limit=LIMIT; default=100] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datastore operations cancel

```text
NAME
    gcloud alpha datastore operations cancel - cancel a currently-running Cloud
        Datastore admin operation

SYNOPSIS
    gcloud alpha datastore operations cancel NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datastore operations delete

```text
NAME
    gcloud alpha datastore operations delete - delete a completed Cloud
        Datastore admin operation

SYNOPSIS
    gcloud alpha datastore operations delete NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datastore operations describe

```text
NAME
    gcloud alpha datastore operations describe - retrieves information about a
        Cloud Datastore admin operation

SYNOPSIS
    gcloud alpha datastore operations describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datastore operations list

```text
NAME
    gcloud alpha datastore operations list - list pending Cloud Datastore admin
        operations and their status

SYNOPSIS
    gcloud alpha datastore operations list [--filter=EXPRESSION]
        [--limit=LIMIT; default=100] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastore operations cancel` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to cancel, formatted as either the full or relative resource path. |
| `gcloud datastore operations delete` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to delete, formatted as either the full or relative resource path. |
| `gcloud datastore operations describe` | `NAME` | POSITIONAL ARGUMENTS | The unique name of the Operation to retrieve, formatted as either the full or relative resource path. |
| `gcloud datastore operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastore operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 100. |
| `gcloud datastore operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud datastore operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastore operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastore/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
