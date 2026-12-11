---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/import
---

# gcloud sql instances import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances import

```text
NAME
    gcloud sql instances import - imports data into a Cloud SQL instance from
        Google Cloud Storage

SYNOPSIS
    gcloud sql instances import INSTANCE URI [--async]
        [--database=DATABASE, -d DATABASE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Imports data into a Cloud SQL instance from Google Cloud
    Storage.

    This command is deprecated and will be removed in version 205.0.0. Use
    gcloud sql import sql instead.

    Note: authorization is required. For more information on importing data
    into Google Cloud SQL see
    https://cloud.google.com/sql/docs/import-export/importing.

    Cloud SQL supports importing CSV files and SQL dump files from both MySQL
    and PostgreSQL. For more information on how to create these export formats,
    see
    https://cloud.google.com/sql/docs/mysql/import-export/creating-sqldump-csv

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

     URI
        Path to the MySQL dump file in Google Cloud Storage from which the
        import is made. The URI is in the form gs://bucketName/fileName.
        Compressed gzip files (.gz) are also supported.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --database=DATABASE, -d DATABASE
        Database to which the import is made. The database needs to be created
        before importing. If not set, it is assumed that the database is
        specified in the file to be imported. If your SQL dump file includes a
        database statement, it will override the database set in this flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances import

        $ gcloud beta sql instances import
```

### gcloud beta sql instances import

```text
NAME
    gcloud beta sql instances import - imports data into a Cloud SQL instance
        from Google Cloud Storage

SYNOPSIS
    gcloud beta sql instances import INSTANCE URI [--async]
        [--database=DATABASE, -d DATABASE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances import

```text
NAME
    gcloud alpha sql instances import - imports data into a Cloud SQL instance
        from Google Cloud Storage

SYNOPSIS
    gcloud alpha sql instances import INSTANCE URI [--async]
        [--database=DATABASE, -d DATABASE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances import` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances import` | `URI` | POSITIONAL ARGUMENTS | Path to the MySQL dump file in Google Cloud Storage from which the import is made. |
| `gcloud sql instances import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances import` | `--database=DATABASE, -d DATABASE` | FLAGS | Database to which the import is made. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud sql instances import`: "Imports data into a Cloud SQL instance from Google Cloud Storage. This command is deprecated and will be removed in version 205.0.0. Use gcloud sql import sql instead."; the removal release named in the help is older than 593.0.0, but it is still in the 593.0.0 help.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta sql instances import`: "Imports data into a Cloud SQL instance from Google Cloud Storage. This command is deprecated and will be removed in version 205.0.0. Use gcloud sql import sql instead."; `gcloud alpha sql instances import`: "Imports data into a Cloud SQL instance from Google Cloud Storage. This command is deprecated and will be removed in version 205.0.0. Use gcloud sql import sql instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
