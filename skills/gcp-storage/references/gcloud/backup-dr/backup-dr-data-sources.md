---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/data-sources
---

# gcloud backup-dr data-sources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr data-sources describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--backup-vault=BACKUP_VAULT`, `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr data-sources describe - show details of the data source

SYNOPSIS
    gcloud backup-dr data-sources describe
        (DATA_SOURCE : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data associated with the specified data source.

EXAMPLES
    To view details for data source 'DATA_SOURCE', run:

        $ gcloud backup-dr data-sources describe DATA_SOURCE \
            --backup-vault=BACKUP_VAULT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Data source resource - Name of the data source to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument data_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_SOURCE
          ID of the data_source or fully qualified identifier for the
          data_source.

          To set the data_source attribute:
          + provide the argument data_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --backup-vault=BACKUP_VAULT
          The ID of the Backup Vault.

          To set the backup-vault attribute:
          + provide the argument data_source on the command line with a fully
            specified name;
          + provide the argument --backup-vault on the command line.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument data_source on the command line with a fully
            specified name;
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

        $ gcloud alpha backup-dr data-sources describe

        $ gcloud beta backup-dr data-sources describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud backup-dr data-sources describe DATA_SOURCE \
    --backup-vault=my-vault \
    --location=us-central1
```

### gcloud backup-dr data-sources list

```text
NAME
    gcloud backup-dr data-sources list - list Data Sources

SYNOPSIS
    gcloud backup-dr data-sources list
        [--backup-vault=BACKUP_VAULT --location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all data sources in a project.

EXAMPLES
    To list data sources for all backup vaults and locations, run:

        $ gcloud backup-dr data-sources list

    To list all data sources for a backup vault my-vault in a location
    my-location, run:

        $ gcloud backup-dr data-sources list --backup-vault=my-vault \
            --location=my-location

FLAGS
     Backup vault resource - Backup vault to list data sources from. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --backup-vault on the command line with a fully
        specified name;
      * default is all backup vaults with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --backup-vault=BACKUP_VAULT
        ID of the backup_vault or fully qualified identifier for the
        backup_vault.

        To set the backup-vault attribute:
        * provide the argument --backup-vault on the command line;
        * default is all backup vaults .

     --location=LOCATION
        Location ID of the resource.

        To set the location attribute:
        * provide the argument --backup-vault on the command line with a
          fully specified name;
        * default is all backup vaults with a fully specified name;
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

        $ gcloud alpha backup-dr data-sources list

        $ gcloud beta backup-dr data-sources list
```

### gcloud beta backup-dr data-sources describe

```text
NAME
    gcloud beta backup-dr data-sources describe - show details of the data
        source

SYNOPSIS
    gcloud beta backup-dr data-sources describe
        (DATA_SOURCE : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr data-sources list

```text
NAME
    gcloud beta backup-dr data-sources list - list Data Sources

SYNOPSIS
    gcloud beta backup-dr data-sources list
        [--backup-vault=BACKUP_VAULT --location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr data-sources describe

```text
NAME
    gcloud alpha backup-dr data-sources describe - show details of the data
        source

SYNOPSIS
    gcloud alpha backup-dr data-sources describe
        (DATA_SOURCE : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr data-sources list

```text
NAME
    gcloud alpha backup-dr data-sources list - list Data Sources

SYNOPSIS
    gcloud alpha backup-dr data-sources list
        [--backup-vault=BACKUP_VAULT --location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr data-sources describe` | `DATA_SOURCE` | POSITIONAL ARGUMENTS | ID of the data\_source or fully qualified identifier for the data\_source. |
| `gcloud backup-dr data-sources describe` | `--backup-vault=BACKUP_VAULT` | POSITIONAL ARGUMENTS | The ID of the Backup Vault. |
| `gcloud backup-dr data-sources describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr data-sources list` | `--backup-vault=BACKUP_VAULT` | FLAGS | ID of the backup\_vault or fully qualified identifier for the backup\_vault. |
| `gcloud backup-dr data-sources list` | `--location=LOCATION` | FLAGS | Location ID of the resource. |
| `gcloud backup-dr data-sources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr data-sources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr data-sources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr data-sources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr data-sources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--backup-vault` / `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--backup-vault=BACKUP_VAULT`, `--location=LOCATION` and leave the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example passes only `DATA_SOURCE`; the SYNOPSIS also requires `--backup-vault` and `--location` for the resource (no property sets them), and gcloud 593.0.0 fails with "Error parsing [data_source]" without them, so the runnable form adds `--backup-vault=my-vault --location=us-central1`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/data-sources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
