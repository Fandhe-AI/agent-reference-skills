---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/create
---

# gcloud bigtable instances tables create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances tables create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances tables create - create a new Cloud Bigtable table

SYNOPSIS
    gcloud bigtable instances tables create (TABLE : --instance=INSTANCE)
        --column-families=[COLUMN_FAMILIES,...]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD]
        [--deletion-protection]
        [--row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [--row-key-schema-pre-encoded-bytes] [--splits=[SPLITS,...]]
        [--timestamp-granularity=TIMESTAMP_GRANULARITY]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Cloud Bigtable table.

EXAMPLES
    To create a table my-table in instance INSTANCE_ID with a column family
    my-family, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID --column-families="my-family" \
            --project=PROJECT_ID

    To create a table that has a column family named my-instance, a garbage
    collection policy that lets data expire after 864,000 seconds, and initial
    table splits on row keys car and key, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID \
            --column-families="my-family:maxage=864000s" --splits=car,key \
            --project=PROJECT_ID

    To create a table my-table in instance INSTANCE_ID that lets data in column
    family my-family1 expire after 10 days and keeps a maximum of 5 cells per
    column in column family my-family-2 if the data is less than 5 days old,
    run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID \
            --column-families="my-family-1:maxage=10d,my-family-2:maxversions=5||maxage=5d" \
            --project=PROJECT_ID

    To create a table my-table that has one column family my-family that lets
    data expire after 10 days, and to enable a change stream for the table to
    be kept for 7 days, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID \
            --column-families="my-family:maxage=10d" \
            --change-stream-retention-period=7d \
            --project=PROJECT_ID

    To create a deletion-protected table my-table in instance INSTANCE_ID with
    a column family my-family, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID --column-families="my-family" \
            --deletion-protection \
            --project=PROJECT_ID

    To create a table my-table without deletion protection in instance
    INSTANCE_ID with a column family my-family, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID --column-families="my-family" \
            --no-deletion-protection \
            --project=PROJECT_ID

    To create a table my-table with the default automated backup policy
    (retention_period=7d, frequency=1d) enabled in instance INSTANCE_ID with a
    column family my-family, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID --column-families="my-family" \
            --enable-automated-backup \
            --project=PROJECT_ID

    To create a table my-table with a custom automated backup policy configured
    to retain backups for 30 days in instance INSTANCE_ID with a column family
    my-family, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID --column-families="my-family" \
            --automated-backup-retention_period=30d \
            --project=PROJECT_ID

    To create a table my-table with a custom automated backup policy configured
    to take backups in only us-central1-b and us-east1-c, run:

        $ gcloud bigtable instances tables create my-table \
            --instance=INSTANCE_ID \
            --automated-backup-locations=us-central1-b,us-east1-c \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Table resource - Cloud Bigtable table to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument table on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TABLE
          ID of the table or fully qualified identifier for the table.

          To set the table attribute:
          + provide the argument table on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument table on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

REQUIRED FLAGS
     --column-families=[COLUMN_FAMILIES,...]
        A double-quote (") wrapped list of family name and corresponding
        garbage collection rules concatenated by :, where the rules are
        optional. For example:
        "family_1,family_2:maxage=5d&&maxversions=2,family_3:maxage=10d||maxversions=5"

OPTIONAL FLAGS
     --change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD
        The length of time to retain change stream data for the table, in the
        range of [1 day, 7 days]. Acceptable units are days (d), hours (h),
        minutes (m), and seconds (s). Passing in a value for this option
        enables a change stream for the table. Examples: 5d or 48h.

     --deletion-protection
        Once specified, the table is deletion protected.

     --row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE
        The row key schema for the table. The schema is defined in a YAML or
        JSON file, equivalent to the StructType protobuf message.

        Example YAML:

            encoding:
              delimitedBytes:
                delimiter: '#'
            fields:
            - fieldName: field1
              type:
                bytesType:
                  encoding:
                    raw: {}
            - fieldName: field2
              type:
                bytesType:
                  encoding:
                    raw: {}

     --row-key-schema-pre-encoded-bytes
        By default, Base64 encoding is applied to all binary fields in the
        YAML/JSON file (for example, encoding.delimitedBytes.delimiter).

        Use this to indicate that all binary fields are already encoded in the
        YAML/JSON file and should not be encoded again.

     --splits=[SPLITS,...]
        Row keys where the table should initially be split. For example:
        car,key

     --timestamp-granularity=TIMESTAMP_GRANULARITY
        The granularity at which timestamps are stored in this table. The
        granularity is immutable (fixed at table creation) and defaults to
        millis. Timestamps not matching the granularity will be rejected.
        Microsecond granularity is supported only for Enterprise Plus
        instances. TIMESTAMP_GRANULARITY must be one of:

         micros
            The table keeps data versioned at a granularity of 1 microsecond.

         millis
            The table keeps data versioned at a granularity of 1 millisecond.

     At most one of these can be specified:

       --enable-automated-backup
          Enables the default automated backup policy (retention_period=7d,
          frequency=1d) for the table. If omitted, the table has no automated
          backup policy.

       Or at least one of these can be specified:

         Group for automated backup policy parameters.

         --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION
            The amount of time that automated backups remain hot, in the format
            of 24h for 24 hours. If specified, the backups created by this
            policy are HOT backups. If not specified, the backups are STANDARD
            backups. The value must be at least 24h and at most 10d, and can't
            exceed the policy's retention period. Only SSD instances support
            HOT automated backups. Setting this flag enables automated backup
            for the table.

         --automated-backup-locations=[LOCATION,...]
            A list of Cloud Bigtable zones where you can create automated
            backups. If empty, automated backups are created in all zones of
            the instance. Locations are in the format
            projects/{project}/locations/{zone}. Setting this flag enables
            automated backup for the table. If the automated backup retention
            period is not specified, it defaults to 7 days.

         --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD
            The retention period for the automated backup (for example, 30d for
            30 days). The minimum retention period is 3d and the maximum is
            90d. Setting this flag enables automated backup for the table. If
            you don't specify this flag, the retention period defaults to 7
            days.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances tables create

        $ gcloud beta bigtable instances tables create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud bigtable instances tables create my-table \
    --instance=INSTANCE_ID \
    --column-families="my-family-1:maxage=10d,my-family-2:maxversions=5||maxage=5d" \
    --project=PROJECT_ID

gcloud bigtable instances tables create my-table \
    --instance=INSTANCE_ID \
    --column-families="my-family" \
    --automated-backup-retention-period=30d \
    --project=PROJECT_ID

gcloud bigtable instances tables create my-table \
    --instance=INSTANCE_ID \
    --column-families="my-family" \
    --automated-backup-locations=projects/PROJECT_ID/locations/us-central1-b,projects/PROJECT_ID/locations/us-east1-c \
    --project=PROJECT_ID
```

### gcloud beta bigtable instances tables create

```text
NAME
    gcloud beta bigtable instances tables create - create a new Cloud Bigtable
        table

SYNOPSIS
    gcloud beta bigtable instances tables create (TABLE : --instance=INSTANCE)
        --column-families=[COLUMN_FAMILIES,...]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD]
        [--deletion-protection]
        [--row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [--row-key-schema-pre-encoded-bytes] [--splits=[SPLITS,...]]
        [--tiered-storage-infrequent-access-older-than=TIERED_STORAGE_INFREQUENT_ACCESS_OLDER_THAN]
        [--timestamp-granularity=TIMESTAMP_GRANULARITY]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances tables create

```text
NAME
    gcloud alpha bigtable instances tables create - create a new Cloud Bigtable
        table

SYNOPSIS
    gcloud alpha bigtable instances tables create (TABLE : --instance=INSTANCE)
        --column-families=[COLUMN_FAMILIES,...]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD]
        [--deletion-protection]
        [--row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [--row-key-schema-pre-encoded-bytes] [--splits=[SPLITS,...]]
        [--tiered-storage-infrequent-access-older-than=TIERED_STORAGE_INFREQUENT_ACCESS_OLDER_THAN]
        [--timestamp-granularity=TIMESTAMP_GRANULARITY]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances tables create` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud bigtable instances tables create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable instances tables create` | `--column-families=[COLUMN_FAMILIES,...]` | REQUIRED FLAGS | A double-quote (") wrapped list of family name and corresponding garbage collection rules concatenated by :, where the rules are optional. |
| `gcloud bigtable instances tables create` | `--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD` | OPTIONAL FLAGS | The length of time to retain change stream data for the table, in the range of \[1 day, 7 days\]. |
| `gcloud bigtable instances tables create` | `--deletion-protection` | OPTIONAL FLAGS | Once specified, the table is deletion protected. |
| `gcloud bigtable instances tables create` | `--row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE` | OPTIONAL FLAGS | The row key schema for the table. |
| `gcloud bigtable instances tables create` | `--row-key-schema-pre-encoded-bytes` | OPTIONAL FLAGS | By default, Base64 encoding is applied to all binary fields in the YAML/JSON file (for example, encoding.delimitedBytes.delimiter). |
| `gcloud bigtable instances tables create` | `--splits=[SPLITS,...]` | OPTIONAL FLAGS | Row keys where the table should initially be split. |
| `gcloud bigtable instances tables create` | `--timestamp-granularity=TIMESTAMP_GRANULARITY` | OPTIONAL FLAGS | The granularity at which timestamps are stored in this table. |
| `gcloud bigtable instances tables create` | `--enable-automated-backup` | OPTIONAL FLAGS | Enables the default automated backup policy (retention\_period=7d, frequency=1d) for the table. |
| `gcloud bigtable instances tables create` | `--automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION` | OPTIONAL FLAGS | The amount of time that automated backups remain hot, in the format of 24h for 24 hours. |
| `gcloud bigtable instances tables create` | `--automated-backup-locations=[LOCATION,...]` | OPTIONAL FLAGS | A list of Cloud Bigtable zones where you can create automated backups. |
| `gcloud bigtable instances tables create` | `--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD` | OPTIONAL FLAGS | The retention period for the automated backup (for example, 30d for 30 days). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): `--automated-backup-retention_period` in the example is corrected to `--automated-backup-retention-period`, the flag defined in the SYNOPSIS (gcloud 593.0.0 rejects the underscore spelling as an unrecognized argument).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--automated-backup-locations` example has no `--column-families`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --column-families: Must be specified"); the runnable form adds `--column-families="my-family"`, as in the retention-period example before it. Also, the flag description says "Locations are in the format projects/{project}/locations/{zone}" and gcloud 593.0.0 passes the values to the API unchanged (`api_lib/bigtable/tables.py`), but the example passes bare zone IDs (`us-central1-b,us-east1-c`); the runnable form uses full location names with the placeholder project `PROJECT_ID`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
