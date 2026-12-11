---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/operations
---

# gcloud sql operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql operations cancel - cancels a Cloud SQL instance operation

SYNOPSIS
    gcloud sql operations cancel OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancels a Cloud SQL instance operation.

EXAMPLES
    To cancel an operation with the id "prod-operation-id", like
    "acb40108-a483-4a8b-8a5c-e27100000032", run:

        $ gcloud sql operations cancel prod-operation-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION
        Name that uniquely identifies the operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql operations cancel

        $ gcloud beta sql operations cancel
```

### gcloud sql operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql operations describe - retrieves information about a Cloud SQL
        instance operation

SYNOPSIS
    gcloud sql operations describe OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves information about a Cloud SQL instance operation.

EXAMPLES
    To describe an operation with the name "prod-operation-id", run:

        $ gcloud sql operations describe prod-operation-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION
        Name that uniquely identifies the operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql operations describe

        $ gcloud beta sql operations describe
```

### gcloud sql operations list

```text
NAME
    gcloud sql operations list - lists all instance operations for the given
        Cloud SQL instance

SYNOPSIS
    gcloud sql operations list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all instance operations for the given Cloud SQL instance.

EXAMPLES
    To list operations for instances with ID "prod-instance" , run:

        $ gcloud sql operations list --instance=prod-instance

    To list operations for instances with ID "prod-instance" that have 10
    results, run:

        $ gcloud sql operations list --instance=prod-instance --limit=10

    To list operations for instances with ID "prod-instance" that have 10
    results in a page, run:

        $ gcloud sql operations list --instance=prod-instance --page-size=10

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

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
    These variants are also available:

        $ gcloud alpha sql operations list

        $ gcloud beta sql operations list
```

### gcloud sql operations wait

```text
NAME
    gcloud sql operations wait - waits for one or more operations to complete

SYNOPSIS
    gcloud sql operations wait OPERATION [OPERATION ...]
        [--timeout=TIMEOUT; default=300] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Waits for one or more operations to complete.

POSITIONAL ARGUMENTS
     OPERATION [OPERATION ...]
        An identifier that uniquely identifies the operation.

FLAGS
     --timeout=TIMEOUT; default=300
        Maximum number of seconds to wait for an operation to complete. By
        default, wait for 300s. Set to unlimited to wait indefinitely.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql operations wait

        $ gcloud beta sql operations wait
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud sql operations wait OPERATION_ID \
    --project=PROJECT_ID
```

### gcloud beta sql operations cancel

```text
NAME
    gcloud beta sql operations cancel - cancels a Cloud SQL instance operation

SYNOPSIS
    gcloud beta sql operations cancel OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql operations describe

```text
NAME
    gcloud beta sql operations describe - retrieves information about a Cloud
        SQL instance operation

SYNOPSIS
    gcloud beta sql operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql operations list

```text
NAME
    gcloud beta sql operations list - lists all instance operations for the
        given Cloud SQL instance

SYNOPSIS
    gcloud beta sql operations list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql operations wait

```text
NAME
    gcloud beta sql operations wait - waits for one or more operations to
        complete

SYNOPSIS
    gcloud beta sql operations wait OPERATION [OPERATION ...]
        [--timeout=TIMEOUT; default=300] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql operations cancel

```text
NAME
    gcloud alpha sql operations cancel - cancels a Cloud SQL instance operation

SYNOPSIS
    gcloud alpha sql operations cancel OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql operations describe

```text
NAME
    gcloud alpha sql operations describe - retrieves information about a Cloud
        SQL instance operation

SYNOPSIS
    gcloud alpha sql operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql operations list

```text
NAME
    gcloud alpha sql operations list - lists all instance operations for the
        given Cloud SQL instance

SYNOPSIS
    gcloud alpha sql operations list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql operations wait

```text
NAME
    gcloud alpha sql operations wait - waits for one or more operations to
        complete

SYNOPSIS
    gcloud alpha sql operations wait OPERATION [OPERATION ...]
        [--timeout=TIMEOUT; default=300] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | Name that uniquely identifies the operation. |
| `gcloud sql operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | Name that uniquely identifies the operation. |
| `gcloud sql operations list` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud sql operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud sql operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud sql operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud sql operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud sql operations wait` | `OPERATION [OPERATION ...]` | POSITIONAL ARGUMENTS | An identifier that uniquely identifies the operation. |
| `gcloud sql operations wait` | `--timeout=TIMEOUT` | FLAGS | Maximum number of seconds to wait for an operation to complete. Default: 300. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud sql operations wait` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
