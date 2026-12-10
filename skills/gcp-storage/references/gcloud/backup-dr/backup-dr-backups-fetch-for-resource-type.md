---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backups/fetch-for-resource-type
---

# gcloud backup-dr backups fetch-for-resource-type

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr backups fetch-for-resource-type

```text
NAME
    gcloud backup-dr backups fetch-for-resource-type - fetch Backups for a
        given resource type and location

SYNOPSIS
    gcloud backup-dr backups fetch-for-resource-type RESOURCE_TYPE
        (--data-source=DATA_SOURCE
          : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Fetch Backups for a given resource type and location. List backups for the
    specified resource type for a data source.

EXAMPLES
    To list backups for Cloud SQL instance resources for data source
    my-data-source with location us-central1 under backup vault, my-vault.

        $ gcloud backup-dr backups fetch-for-resource-type \
            sqladmin.googleapis.com/Instance --data-source=my-data-source \
            --backup-vault=my-vault --location=us-central1

POSITIONAL ARGUMENTS
     RESOURCE_TYPE
        Resource type for which backup plan associations should be fetched.

REQUIRED FLAGS
     Data Source resource - Data source for which backups should be fetched.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --data-source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --data-source=DATA_SOURCE
          ID of the Data Source or fully qualified identifier for the Data
          Source.

          To set the data-source attribute:
          + provide the argument --data-source on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --backup-vault=BACKUP_VAULT
          The ID of the Backup Vault.

          To set the backup-vault attribute:
          + provide the argument --data-source on the command line with a
            fully specified name;
          + provide the argument --backup-vault on the command line.

       --location=LOCATION
          The location of the Data Source.

          To set the location attribute:
          + provide the argument --data-source on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    List backups in a specified location and resource type in a project.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backups fetch-for-resource-type

        $ gcloud beta backup-dr backups fetch-for-resource-type
```

### gcloud beta backup-dr backups fetch-for-resource-type

```text
NAME
    gcloud beta backup-dr backups fetch-for-resource-type - fetch Backups for a
        given resource type and location

SYNOPSIS
    gcloud beta backup-dr backups fetch-for-resource-type RESOURCE_TYPE
        (--data-source=DATA_SOURCE
          : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backups fetch-for-resource-type

```text
NAME
    gcloud alpha backup-dr backups fetch-for-resource-type - fetch Backups for
        a given resource type and location

SYNOPSIS
    gcloud alpha backup-dr backups fetch-for-resource-type RESOURCE_TYPE
        (--data-source=DATA_SOURCE
          : --backup-vault=BACKUP_VAULT --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr backups fetch-for-resource-type` | `RESOURCE_TYPE` | POSITIONAL ARGUMENTS | Resource type for which backup plan associations should be fetched. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--data-source=DATA_SOURCE` | REQUIRED FLAGS | ID of the Data Source or fully qualified identifier for the Data Source. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--backup-vault=BACKUP_VAULT` | REQUIRED FLAGS | The ID of the Backup Vault. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Data Source. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr backups fetch-for-resource-type` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backups/fetch-for-resource-type (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
