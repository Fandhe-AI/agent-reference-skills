---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/export
---

# gcloud sql export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql export bak

Adapted (not in the official docs): in this help text, the `bak` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql export bak - export data from a Cloud SQL instance to a BAK file

SYNOPSIS
    gcloud sql export bak INSTANCE URI --database=DATABASE,[DATABASE,...], -d
        DATABASE,[DATABASE,...] [--async] [--bak-type=BAK_TYPE; default="FULL"]
        [--differential-base] [--export-log-end-time=EXPORT_LOG_END_TIME]
        [--export-log-start-time=EXPORT_LOG_START_TIME]
        [--stripe_count=STRIPE_COUNT] [--[no-]striped] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export data from a Cloud SQL instance to a Google Cloud Storage bucket as a
    BAK backup file. This is only supported for SQL Server.

EXAMPLES
    To export data from the database my-database in the Cloud SQL instance
    INSTANCE_ID to a BAK file my-bucket/my-export.bak, run:

        $ gcloud sql export bak INSTANCE_ID gs://my-bucket/my-export.bak \
            --database=my-database \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

     URI
        The path to the file in Google Cloud Storage where the export will be
        stored. The URI is in the form gs://bucketName/fileName. If the file
        already exists, the operation fails.

REQUIRED FLAGS
     --database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]
        Database from which the export is made. Information on requirements can
        be found here:
        https://cloud.google.com/sql/docs/sqlserver/admin-api/v1beta4/instances/export#exportContext.databases

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bak-type=BAK_TYPE; default="FULL"
        Type of bak file that will be exported, FULL or DIFF. SQL Server only.
        BAK_TYPE must be one of: FULL, DIFF, TLOG.

     --differential-base
        Whether the bak file export can be used as differential base for future
        differential backup. SQL Server only

     --export-log-end-time=EXPORT_LOG_END_TIME
        Optional flag. The end time of the transaction log files that are
        included in the export file. Use this flag to export transaction logs
        for Cloud SQL for SQL Server only. Format: YYYY-MM-DDTHH:MM:SSZ, UTC
        timezone only.

     --export-log-start-time=EXPORT_LOG_START_TIME
        Optional flag. The start time of the transaction log files that are
        included in the export file. Use this flag to export transaction logs
        for Cloud SQL for SQL Server only. Format: YYYY-MM-DDTHH:MM:SSZ, UTC
        timezone only.

     --stripe_count=STRIPE_COUNT
        Specifies the number of stripes to use for SQL Server exports.

     --[no-]striped
        Whether SQL Server export should be striped. Use --striped to enable
        and --no-striped to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql export bak

        $ gcloud beta sql export bak
```

### gcloud sql export csv

```text
NAME
    gcloud sql export csv - exports data from a Cloud SQL instance to a CSV
        file

SYNOPSIS
    gcloud sql export csv INSTANCE URI --query=QUERY [--async]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--escape=ESCAPE] [--fields-terminated-by=FIELDS_TERMINATED_BY]
        [--lines-terminated-by=LINES_TERMINATED_BY] [--offload] [--quote=QUOTE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports data from a Cloud SQL instance to a Google Cloud Storage bucket as
    a plain text file with one line per row and comma-separated fields.

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

     URI
        The path to the file in Google Cloud Storage where the export will be
        stored. The URI is in the form gs://bucketName/fileName. If the file
        already exists, the operation fails. If the filename ends with .gz, the
        contents are compressed.

REQUIRED FLAGS
     --query=QUERY
        A SQL SELECT query (e.g., SELECT * FROM table) that specifies the data
        to export. WARNING: While in-transit, the query might be processed in
        intermediate locations other than the location of the target instance.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]
        Database(s) from which the export is made. Information on requirements
        can be found here:
        https://cloud.google.com/sql/docs/mysql/admin-api/v1beta4/instances/export#exportContext.databases

     --escape=ESCAPE
        Specifies the character that should appear before a data character that
        needs to be escaped. The value of this argument has to be a character
        in Hex ASCII Code. For example, "22" represents double quotes. This
        flag is only available for MySQL and Postgres. If this flag is not
        provided, double quotes character will be used as the default value.

     --fields-terminated-by=FIELDS_TERMINATED_BY
        Specifies the character that splits column values. The value of this
        argument has to be a character in Hex ASCII Code. For example, "2C"
        represents a comma. This flag is only available for MySQL and Postgres.
        If this flag is not provided, a comma character will be used as the
        default value.

     --lines-terminated-by=LINES_TERMINATED_BY
        Specifies the character that split line records. The value of this
        argument has to be a character in Hex ASCII Code. For example, "0A"
        represents a new line. This flag is only available for MySQL. If this
        flag is not provided, a new line character will be used as the default
        value.

     --offload
        Offload an export to a temporary instance. Doing so reduces strain on
        source instances and allows other operations to be performed while the
        export is in progress.

     --quote=QUOTE
        Specifies the character that encloses values from columns that have
        string data type. The value of this argument has to be a character in
        Hex ASCII Code. For example, "22" represents double quotes. This flag
        is only available for MySQL and Postgres. If this flag is not provided,
        double quotes character will be used as the default value.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql export csv

        $ gcloud beta sql export csv
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud sql export csv INSTANCE_ID URI \
    --query=QUERY \
    --project=PROJECT_ID
```

### gcloud sql export sql

```text
NAME
    gcloud sql export sql - exports data from a Cloud SQL instance to a SQL
        file

SYNOPSIS
    gcloud sql export sql INSTANCE URI [--async] [--clean]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--if-exists] [--offload] [--parallel]
        [--table=TABLE,[TABLE,...], -t TABLE,[TABLE,...]] [--threads=THREADS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports data from a Cloud SQL instance to a Google Cloud Storage bucket as
    a SQL dump file.

    NOTE: Certain roles and permissions are required to export data to Google
    Cloud Storage. For more information on exporting data from Google Cloud SQL
    see Export from Cloud SQL to a SQL dump file
    (https://cloud.google.com/sql/docs/mysql/import-export/import-export-sql#gcloud).

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

     URI
        The path to the file in Google Cloud Storage where the export will be
        stored. The URI is in the form gs://bucketName/fileName. If the file
        already exists, the operation fails. If the filename ends with .gz, the
        contents are compressed.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --clean
        Include SQL statements (DROP <object>) required to drop database
        objects prior to import; corresponds to the clean flag for pg_dump.
        Only applies to PostgreSQL non-parallel exports.

     --database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]
        Database(s) from which the export is made. Information on requirements
        can be found here:
        https://cloud.google.com/sql/docs/mysql/admin-api/v1beta4/instances/export#exportContext.databases

     --if-exists
        Include an SQL statement (IF EXISTS) with each drop statement produced
        by the clean flag; corresponds to the if-exists flag for pg_dump. Only
        applies to PostgreSQL non-parallel exports.

     --offload
        Offload an export to a temporary instance. Doing so reduces strain on
        source instances and allows other operations to be performed while the
        export is in progress.

     --parallel
        Perform a parallel export. This flag is only applicable to MySQL and
        Postgres. When this flag is used, the URI specifies a folder in the
        Cloud Storage bucket. After the parallel export completes, you will
        have multiple files in that folder.

     --table=TABLE,[TABLE,...], -t TABLE,[TABLE,...]
        Tables to export from the specified database. If you specify tables,
        specify one and only one database. For PostgreSQL instances, only one
        table can be exported at a time.

     --threads=THREADS
        Specifies the number of threads to use for the parallel export. If
        --parallel is specified and this flag is not provided, Cloud SQL uses a
        default thread count to optimize performance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql export sql

        $ gcloud beta sql export sql
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud sql export sql INSTANCE_ID URI \
    --project=PROJECT_ID
```

### gcloud sql export tde

Adapted (not in the official docs): in this help text, the `tde` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql export tde - export a TDE certificate from a Cloud SQL for SQL
        Server instance

SYNOPSIS
    gcloud sql export tde INSTANCE
        (--cert-path=CERT_PATH --certificate=CERTIFICATE
          --pvk-path=PVK_PATH (--prompt-for-pvk-password
          | --pvk-password=PVK_PASSWORD)) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports a TDE certificate from a Cloud SQL instance to a Google Cloud
    Storage bucket. This is only supported for SQL Server.

EXAMPLES
    To export a TDE certificate with the name foo and private key password
    my-pvk-password in the Cloud SQL instance INSTANCE_ID to certificate path
    my-bucket/my-cert.cert and private key path my-bucket/my-key.pvk, run:

        $ gcloud sql export tde INSTANCE_ID --certificate=foo \
            --cert-path=gs://my-bucket/my-cert.cert \
            --pvk-path=gs://my-bucket/my-key.pvk \
            --pvk-password=my-pvk-password \
            --project=PROJECT_ID

    To export a TDE certificate with the name foo and private key password
    my-pvk-password in the Cloud SQL instance INSTANCE_ID and prompting for the
    private key password, run:

        $ gcloud sql export tde INSTANCE_ID --certificate=foo \
            --cert-path=gs://my-bucket/my-cert.cert \
            --pvk-path=gs://my-bucket/my-key.pvk --prompt-for-pvk-password \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

REQUIRED FLAGS
     Encryption info to support importing a TDE certificate file

     This must be specified.

       --cert-path=CERT_PATH
          Path to the encryption certificate file in Google Cloud Storage. The
          URI is in the form gs://bucketName/fileName.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --certificate=CERTIFICATE
          Name of the encryption certificate.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --pvk-path=PVK_PATH
          Path to the encryption private key file in Google Cloud Storage. The
          URI is in the form gs://bucketName/fileName.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --prompt-for-pvk-password
            Prompt for the private key password associated with the certificate
            file with character echo disabled. The password is all typed
            characters up to but not including the RETURN or ENTER key.

         --pvk-password=PVK_PASSWORD
            The private key password associated with the certificate file.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql export tde

        $ gcloud beta sql export tde
```

### gcloud beta sql export bak

```text
NAME
    gcloud beta sql export bak - export data from a Cloud SQL instance to a BAK
        file

SYNOPSIS
    gcloud beta sql export bak INSTANCE URI --database=DATABASE,[DATABASE,...],
        -d DATABASE,[DATABASE,...] [--async]
        [--bak-type=BAK_TYPE; default="FULL"] [--differential-base]
        [--export-log-end-time=EXPORT_LOG_END_TIME]
        [--export-log-start-time=EXPORT_LOG_START_TIME]
        [--stripe_count=STRIPE_COUNT] [--[no-]striped] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql export csv

```text
NAME
    gcloud beta sql export csv - exports data from a Cloud SQL instance to a
        CSV file

SYNOPSIS
    gcloud beta sql export csv INSTANCE URI --query=QUERY [--async]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--escape=ESCAPE] [--fields-terminated-by=FIELDS_TERMINATED_BY]
        [--lines-terminated-by=LINES_TERMINATED_BY] [--offload] [--quote=QUOTE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql export sql

```text
NAME
    gcloud beta sql export sql - exports data from a Cloud SQL instance to a
        SQL file

SYNOPSIS
    gcloud beta sql export sql INSTANCE URI [--async] [--clean]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--if-exists] [--offload] [--parallel]
        [--table=TABLE,[TABLE,...], -t TABLE,[TABLE,...]] [--threads=THREADS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql export tde

```text
NAME
    gcloud beta sql export tde - export a TDE certificate from a Cloud SQL for
        SQL Server instance

SYNOPSIS
    gcloud beta sql export tde INSTANCE
        (--cert-path=CERT_PATH --certificate=CERTIFICATE
          --pvk-path=PVK_PATH (--prompt-for-pvk-password
          | --pvk-password=PVK_PASSWORD)) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql export bak

```text
NAME
    gcloud alpha sql export bak - export data from a Cloud SQL instance to a
        BAK file

SYNOPSIS
    gcloud alpha sql export bak INSTANCE URI
        --database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]
        [--async] [--bak-type=BAK_TYPE; default="FULL"] [--differential-base]
        [--export-log-end-time=EXPORT_LOG_END_TIME]
        [--export-log-start-time=EXPORT_LOG_START_TIME]
        [--stripe_count=STRIPE_COUNT] [--[no-]striped] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql export csv

```text
NAME
    gcloud alpha sql export csv - exports data from a Cloud SQL instance to a
        CSV file

SYNOPSIS
    gcloud alpha sql export csv INSTANCE URI --query=QUERY [--async]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--escape=ESCAPE] [--fields-terminated-by=FIELDS_TERMINATED_BY]
        [--lines-terminated-by=LINES_TERMINATED_BY] [--offload] [--quote=QUOTE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql export sql

```text
NAME
    gcloud alpha sql export sql - exports data from a Cloud SQL instance to a
        SQL file

SYNOPSIS
    gcloud alpha sql export sql INSTANCE URI [--async] [--clean]
        [--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]]
        [--if-exists] [--offload] [--parallel]
        [--table=TABLE,[TABLE,...], -t TABLE,[TABLE,...]] [--threads=THREADS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql export tde

```text
NAME
    gcloud alpha sql export tde - export a TDE certificate from a Cloud SQL for
        SQL Server instance

SYNOPSIS
    gcloud alpha sql export tde INSTANCE
        (--cert-path=CERT_PATH --certificate=CERTIFICATE
          --pvk-path=PVK_PATH (--prompt-for-pvk-password
          | --pvk-password=PVK_PASSWORD)) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql export bak` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql export bak` | `URI` | POSITIONAL ARGUMENTS | The path to the file in Google Cloud Storage where the export will be stored. |
| `gcloud sql export bak` | `--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]` | REQUIRED FLAGS | Database from which the export is made. |
| `gcloud sql export bak` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql export bak` | `--bak-type=BAK_TYPE` | OPTIONAL FLAGS | Type of bak file that will be exported, FULL or DIFF. Default: "FULL". |
| `gcloud sql export bak` | `--differential-base` | OPTIONAL FLAGS | Whether the bak file export can be used as differential base for future differential backup. |
| `gcloud sql export bak` | `--export-log-end-time=EXPORT_LOG_END_TIME` | OPTIONAL FLAGS | Optional flag. |
| `gcloud sql export bak` | `--export-log-start-time=EXPORT_LOG_START_TIME` | OPTIONAL FLAGS | Optional flag. |
| `gcloud sql export bak` | `--stripe_count=STRIPE_COUNT` | OPTIONAL FLAGS | Specifies the number of stripes to use for SQL Server exports. |
| `gcloud sql export bak` | `--[no-]striped` | OPTIONAL FLAGS | Whether SQL Server export should be striped. |
| `gcloud sql export csv` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql export csv` | `URI` | POSITIONAL ARGUMENTS | The path to the file in Google Cloud Storage where the export will be stored. |
| `gcloud sql export csv` | `--query=QUERY` | REQUIRED FLAGS | A SQL SELECT query (e.g., SELECT \* FROM table) that specifies the data to export. |
| `gcloud sql export csv` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql export csv` | `--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]` | OPTIONAL FLAGS | Database(s) from which the export is made. |
| `gcloud sql export csv` | `--escape=ESCAPE` | OPTIONAL FLAGS | Specifies the character that should appear before a data character that needs to be escaped. |
| `gcloud sql export csv` | `--fields-terminated-by=FIELDS_TERMINATED_BY` | OPTIONAL FLAGS | Specifies the character that splits column values. |
| `gcloud sql export csv` | `--lines-terminated-by=LINES_TERMINATED_BY` | OPTIONAL FLAGS | Specifies the character that split line records. |
| `gcloud sql export csv` | `--offload` | OPTIONAL FLAGS | Offload an export to a temporary instance. |
| `gcloud sql export csv` | `--quote=QUOTE` | OPTIONAL FLAGS | Specifies the character that encloses values from columns that have string data type. |
| `gcloud sql export sql` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql export sql` | `URI` | POSITIONAL ARGUMENTS | The path to the file in Google Cloud Storage where the export will be stored. |
| `gcloud sql export sql` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql export sql` | `--clean` | FLAGS | Include SQL statements (DROP \<object\>) required to drop database objects prior to import; corresponds to the clean flag for pg\_dump. |
| `gcloud sql export sql` | `--database=DATABASE,[DATABASE,...], -d DATABASE,[DATABASE,...]` | FLAGS | Database(s) from which the export is made. |
| `gcloud sql export sql` | `--if-exists` | FLAGS | Include an SQL statement (IF EXISTS) with each drop statement produced by the clean flag; corresponds to the if-exists flag for pg\_dump. |
| `gcloud sql export sql` | `--offload` | FLAGS | Offload an export to a temporary instance. |
| `gcloud sql export sql` | `--parallel` | FLAGS | Perform a parallel export. |
| `gcloud sql export sql` | `--table=TABLE,[TABLE,...], -t TABLE,[TABLE,...]` | FLAGS | Tables to export from the specified database. |
| `gcloud sql export sql` | `--threads=THREADS` | FLAGS | Specifies the number of threads to use for the parallel export. |
| `gcloud sql export tde` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql export tde` | `--cert-path=CERT_PATH` | REQUIRED FLAGS | Path to the encryption certificate file in Google Cloud Storage. |
| `gcloud sql export tde` | `--certificate=CERTIFICATE` | REQUIRED FLAGS | Name of the encryption certificate. |
| `gcloud sql export tde` | `--pvk-path=PVK_PATH` | REQUIRED FLAGS | Path to the encryption private key file in Google Cloud Storage. |
| `gcloud sql export tde` | `--prompt-for-pvk-password` | REQUIRED FLAGS | Prompt for the private key password associated with the certificate file with character echo disabled. |
| `gcloud sql export tde` | `--pvk-password=PVK_PASSWORD` | REQUIRED FLAGS | The private key password associated with the certificate file. |
| `gcloud sql export tde` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud sql export csv` / `gcloud sql export sql` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud sql export csv` / `gcloud sql export sql`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `bak` / `tde` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
