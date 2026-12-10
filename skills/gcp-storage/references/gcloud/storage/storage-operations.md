---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/operations
---

# gcloud storage operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the existing resources with placeholders (`BUCKET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage operations cancel - cancel a storage operation

SYNOPSIS
    gcloud storage operations cancel OPERATION_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a storage operation. Since operations are asynchronous, this request
    is best effort and may fail in cases such as when the operation is already
    complete.

EXAMPLES
    To cancel the operation "C894F35J" on bucket "my-bucket", run:

        $ gcloud storage operations cancel \
            projects/_/buckets/BUCKET_ID/operations/C894F35J

POSITIONAL ARGUMENTS
     OPERATION_NAME
        The operation name including the Cloud Storage bucket and operation ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage operations cancel
```

### gcloud storage operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage operations describe - get configuration and latest storage
        operation details

SYNOPSIS
    gcloud storage operations describe OPERATION_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details about a specific storage operation.

EXAMPLES
    To describe an operation "C894F35J" on bucket "my-bucket", run:

        $ gcloud storage operations describe \
            projects/_/buckets/BUCKET_ID/operations/C894F35J

POSITIONAL ARGUMENTS
     OPERATION_NAME
        The operation name including the Cloud Storage bucket and operation ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage operations describe
```

### gcloud storage operations list

```text
NAME
    gcloud storage operations list - list storage operations

SYNOPSIS
    gcloud storage operations list PARENT_RESOURCE_NAME
        [--server-filter=SERVER_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List storage operations.

EXAMPLES
    To list all storage operations that belong to the bucket "my-bucket", run:

        $ gcloud storage operations list projects/_/buckets/my-bucket

    To list operations in JSON format, run:

        $ gcloud storage operations list projects/_/buckets/my-bucket \
            --format=json

    An alternative bucket format is available:

        $ gcloud storage operations list gs://my-bucket

POSITIONAL ARGUMENTS
     PARENT_RESOURCE_NAME
        The operation parent resource in the format
        "projects/_/buckets/BUCKET".

FLAGS
     --server-filter=SERVER_FILTER
        Server-side filter string used to determine what operations to return.
        Example: '(done = true AND complete_time >= "2023-01-01T00:00:00Z") OR
        requested_cancellation = true' Note that the entire filter string must
        be in quotes and date strings within the filter must be in embedded
        quotes.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage operations list
```

### gcloud alpha storage operations cancel

```text
NAME
    gcloud alpha storage operations cancel - cancel a storage operation

SYNOPSIS
    gcloud alpha storage operations cancel OPERATION_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage operations describe

```text
NAME
    gcloud alpha storage operations describe - get configuration and latest
        storage operation details

SYNOPSIS
    gcloud alpha storage operations describe OPERATION_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage operations list

```text
NAME
    gcloud alpha storage operations list - list storage operations

SYNOPSIS
    gcloud alpha storage operations list PARENT_RESOURCE_NAME
        [--server-filter=SERVER_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage operations cancel` | `OPERATION_NAME` | POSITIONAL ARGUMENTS | The operation name including the Cloud Storage bucket and operation ID. |
| `gcloud storage operations describe` | `OPERATION_NAME` | POSITIONAL ARGUMENTS | The operation name including the Cloud Storage bucket and operation ID. |
| `gcloud storage operations list` | `PARENT_RESOURCE_NAME` | POSITIONAL ARGUMENTS | The operation parent resource in the format "projects/\_/buckets/BUCKET". |
| `gcloud storage operations list` | `--server-filter=SERVER_FILTER` | FLAGS | Server-side filter string used to determine what operations to return. |
| `gcloud storage operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud storage operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud storage operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud storage operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
