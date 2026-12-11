---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/changes
---

# gcloud dns record-sets changes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns record-sets changes describe

```text
NAME
    gcloud dns record-sets changes describe - view the details of a change

SYNOPSIS
    gcloud dns record-sets changes describe CHANGE_ID --zone=ZONE, -z ZONE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the details of the specified change.

EXAMPLES
    To display the details of a change, run:

        $ gcloud dns record-sets changes describe change_id

POSITIONAL ARGUMENTS
     CHANGE_ID
        The ID of the change you want details for.

REQUIRED FLAGS
     --zone=ZONE, -z ZONE
        Name of the managed zone whose record sets you want to manage.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns record-sets changes describe

        $ gcloud beta dns record-sets changes describe
```

### gcloud dns record-sets changes list

Adapted (not in the official docs): in this help text, the `gcloud dns record-sets changes list` example adds the arguments that the SYNOPSIS requires (`--zone=ZONE, -z ZONE`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns record-sets changes list - view the list of changes that have
        been made to your record-sets

SYNOPSIS
    gcloud dns record-sets changes list --zone=ZONE, -z ZONE
        [--sort-order=SORT_ORDER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the list of changes that have been made to your
    record-sets.

EXAMPLES
    To see the list of changes, run:

        $ gcloud dns record-sets changes list --zone=ZONE, -z ZONE --project=PROJECT_ID

    To see the list of first 10 changes, run:

        $ gcloud dns record-sets changes list --limit=10

REQUIRED FLAGS
     --zone=ZONE, -z ZONE
        Name of the managed zone whose record sets you want to manage.

FLAGS
     --sort-order=SORT_ORDER
        Sort order for listing. SORT_ORDER must be one of: ascending,
        descending.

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

        $ gcloud alpha dns record-sets changes list

        $ gcloud beta dns record-sets changes list
```

### gcloud beta dns record-sets changes describe

```text
NAME
    gcloud beta dns record-sets changes describe - view the details of a change

SYNOPSIS
    gcloud beta dns record-sets changes describe CHANGE_ID --zone=ZONE, -z ZONE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns record-sets changes list

```text
NAME
    gcloud beta dns record-sets changes list - view the list of changes that
        have been made to your record-sets

SYNOPSIS
    gcloud beta dns record-sets changes list --zone=ZONE, -z ZONE
        [--sort-order=SORT_ORDER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns record-sets changes describe

```text
NAME
    gcloud alpha dns record-sets changes describe - view the details of a
        change

SYNOPSIS
    gcloud alpha dns record-sets changes describe CHANGE_ID --zone=ZONE, -z
        ZONE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns record-sets changes list

```text
NAME
    gcloud alpha dns record-sets changes list - view the list of changes that
        have been made to your record-sets

SYNOPSIS
    gcloud alpha dns record-sets changes list --zone=ZONE, -z ZONE
        [--sort-order=SORT_ORDER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns record-sets changes describe` | `CHANGE_ID` | POSITIONAL ARGUMENTS | The ID of the change you want details for. |
| `gcloud dns record-sets changes describe` | `--zone=ZONE, -z ZONE` | REQUIRED FLAGS | Name of the managed zone whose record sets you want to manage. |
| `gcloud dns record-sets changes list` | `--zone=ZONE, -z ZONE` | REQUIRED FLAGS | Name of the managed zone whose record sets you want to manage. |
| `gcloud dns record-sets changes list` | `--sort-order=SORT_ORDER` | FLAGS | Sort order for listing. |
| `gcloud dns record-sets changes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dns record-sets changes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dns record-sets changes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dns record-sets changes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dns record-sets changes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud dns record-sets changes list` (added: `--zone=ZONE, -z ZONE`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Incomplete example: the `gcloud dns record-sets changes describe` and `gcloud dns record-sets changes list` examples omit `--zone`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --zone: Must be specified."). Add the required flag (see FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/changes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
