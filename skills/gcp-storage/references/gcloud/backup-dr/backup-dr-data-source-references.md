---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/data-source-references
---

# gcloud backup-dr data-source-references

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr data-source-references describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr data-source-references describe - show details of the data
        source reference

SYNOPSIS
    gcloud backup-dr data-source-references describe
        (DATA_SOURCE_REFERENCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data source associated with the specified data
    source reference.

EXAMPLES
    To view details for data source 'DATA_SOURCE_REFERENCE', run:

        $ gcloud backup-dr data-source-references describe \
            DATA_SOURCE_REFERENCE \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Data source reference resource - Name of the data source reference to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_source_reference on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_SOURCE_REFERENCE
          ID of the data_source_reference or fully qualified identifier for the
          data_source_reference.

          To set the data_source_reference attribute:
          + provide the argument data_source_reference on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument data_source_reference on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr data-source-references describe

        $ gcloud beta backup-dr data-source-references describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud backup-dr data-source-references describe DATA_SOURCE_REFERENCE \
    --location=us-central1
```

### gcloud backup-dr data-source-references fetch-for-resource-type

```text
NAME
    gcloud backup-dr data-source-references fetch-for-resource-type - fetch
        Data Source References for a given resource type and location

SYNOPSIS
    gcloud backup-dr data-source-references fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Fetch Data Source References for a given resource type and location. Show
    all configuration data associated with the specified data source reference.

EXAMPLES
    To list data source references for Cloud SQL with location us-central1 in
    project test-project, run:

        $ gcloud backup-dr data-source-references fetch-for-resource-type \
            sqladmin.googleapis.com/Instance --location="us-central1" \
            --project="test-project"

POSITIONAL ARGUMENTS
     RESOURCE_TYPE
        Resource type for which data source references should be fetched.

REQUIRED FLAGS
     --location=LOCATION
        Location for which data source references should be fetched.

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

BRIEF
    List data source references in a specified location and resource type in a
    project.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr data-source-references \
            fetch-for-resource-type

        $ gcloud beta backup-dr data-source-references \
            fetch-for-resource-type
```

### gcloud backup-dr data-source-references list

```text
NAME
    gcloud backup-dr data-source-references list - list Backup and DR data
        source references

SYNOPSIS
    gcloud backup-dr data-source-references list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Backup and DR data source references.

EXAMPLES
    To list data source references in all locations, run:

        $ gcloud backup-dr data-source-references list

    To list data source references in a location 'my-location', run:

        $ gcloud backup-dr data-source-references list --location=my-location

FLAGS
     Location resource - Location for which data source references should be
     listed. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * default is all locations with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * default is all locations .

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

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr data-source-references list

        $ gcloud beta backup-dr data-source-references list
```

### gcloud beta backup-dr data-source-references describe

```text
NAME
    gcloud beta backup-dr data-source-references describe - show details of the
        data source reference

SYNOPSIS
    gcloud beta backup-dr data-source-references describe
        (DATA_SOURCE_REFERENCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr data-source-references fetch-for-resource-type

```text
NAME
    gcloud beta backup-dr data-source-references fetch-for-resource-type -
        fetch Data Source References for a given resource type and location

SYNOPSIS
    gcloud beta backup-dr data-source-references fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr data-source-references list

```text
NAME
    gcloud beta backup-dr data-source-references list - list Backup and DR data
        source references

SYNOPSIS
    gcloud beta backup-dr data-source-references list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr data-source-references describe

```text
NAME
    gcloud alpha backup-dr data-source-references describe - show details of
        the data source reference

SYNOPSIS
    gcloud alpha backup-dr data-source-references describe
        (DATA_SOURCE_REFERENCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr data-source-references fetch-for-resource-type

```text
NAME
    gcloud alpha backup-dr data-source-references fetch-for-resource-type -
        fetch Data Source References for a given resource type and location

SYNOPSIS
    gcloud alpha backup-dr data-source-references fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr data-source-references list

```text
NAME
    gcloud alpha backup-dr data-source-references list - list Backup and DR
        data source references

SYNOPSIS
    gcloud alpha backup-dr data-source-references list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr data-source-references describe` | `DATA_SOURCE_REFERENCE` | POSITIONAL ARGUMENTS | ID of the data\_source\_reference or fully qualified identifier for the data\_source\_reference. |
| `gcloud backup-dr data-source-references describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `RESOURCE_TYPE` | POSITIONAL ARGUMENTS | Resource type for which data source references should be fetched. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--location=LOCATION` | REQUIRED FLAGS | Location for which data source references should be fetched. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr data-source-references fetch-for-resource-type` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr data-source-references list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud backup-dr data-source-references list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr data-source-references list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr data-source-references list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr data-source-references list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr data-source-references list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example passes only `DATA_SOURCE_REFERENCE`; the SYNOPSIS also requires `--location` for the resource (no property sets it), and gcloud 593.0.0 fails with "Error parsing [data_source_reference]" without it, so the runnable form adds `--location=us-central1`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/data-source-references (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
