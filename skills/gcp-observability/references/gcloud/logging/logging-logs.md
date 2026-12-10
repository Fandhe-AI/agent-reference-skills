---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/logs
---

# gcloud logging logs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging logs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LOG_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging logs delete - delete all entries from a log in the global
        _Default log bucket

SYNOPSIS
    gcloud logging logs delete LOG_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete all entries from a log in the global _Default log bucket. With no
    entries, the log will not appear in the list of your project's logs.
    However, you can write new entries to the log.

EXAMPLES
    To delete all entries from log 'LOG_NAME_ID' in the global _Default log bucket:

        $ gcloud logging logs delete LOG_NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_NAME
        Log name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging logs delete

        $ gcloud beta logging logs delete
```

### gcloud logging logs list

```text
NAME
    gcloud logging logs list - list your project's logs

SYNOPSIS
    gcloud logging logs list [--bucket=BUCKET --location=LOCATION --view=VIEW]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Only logs that contain log entries are listed.

EXAMPLES
    To list all logs in current project:

        $ gcloud logging logs list

    To list all logs for a view:

        $ gcloud logging logs list --bucket=[BUCKET_ID] \
            --location=[LOCATION] --view=[VIEW_ID]

FLAGS
     These arguments are used in conjunction with the parent to construct a
     view resource.

     --bucket=BUCKET
        Id of the log bucket.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --location=LOCATION
        Location of the log bucket.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --view=VIEW
        Id of the view.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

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
    These variants are also available:

        $ gcloud alpha logging logs list

        $ gcloud beta logging logs list
```

### gcloud beta logging logs delete

```text
NAME
    gcloud beta logging logs delete - delete all entries from a log in the
        global _Default log bucket

SYNOPSIS
    gcloud beta logging logs delete LOG_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging logs list

```text
NAME
    gcloud beta logging logs list - list your project's logs

SYNOPSIS
    gcloud beta logging logs list
        [--bucket=BUCKET --location=LOCATION --view=VIEW] [--filter=EXPRESSION]
        [--limit=LIMIT] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging logs delete

```text
NAME
    gcloud alpha logging logs delete - delete all entries from a log in the
        global _Default log bucket

SYNOPSIS
    gcloud alpha logging logs delete LOG_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging logs list

```text
NAME
    gcloud alpha logging logs list - list your project's logs

SYNOPSIS
    gcloud alpha logging logs list
        [--bucket=BUCKET --location=LOCATION --view=VIEW] [--filter=EXPRESSION]
        [--limit=LIMIT] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging logs delete` | `LOG_NAME` | POSITIONAL ARGUMENTS | Log name. |
| `gcloud logging logs list` | `--bucket=BUCKET` | FLAGS | Id of the log bucket. |
| `gcloud logging logs list` | `--location=LOCATION` | FLAGS | Location of the log bucket. |
| `gcloud logging logs list` | `--view=VIEW` | FLAGS | Id of the view. |
| `gcloud logging logs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging logs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging logs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`LOG_NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/logs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
