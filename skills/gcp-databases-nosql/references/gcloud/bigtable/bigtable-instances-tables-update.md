---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/update
---

# gcloud bigtable instances tables update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances tables update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `TABLE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances tables update - update an existing Cloud Bigtable
        table

SYNOPSIS
    gcloud bigtable instances tables update (TABLE : --instance=INSTANCE)
        [--async] [--deletion-protection] [--ignore-warnings]
        [--row-key-schema-pre-encoded-bytes]
        [--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD
          --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION | --clear-automated-backup-keep-hot-duration --automated-backup-locations=[LOCATION,
          ...] | --clear-automated-backup-locations
          | --disable-automated-backup | --enable-automated-backup]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD
          | --clear-change-stream-retention-period]
        [--clear-row-key-schema
          | --row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing new Cloud Bigtable table with the specified
    configuration.

EXAMPLES
    To enable deletion protection, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --deletion-protection \
            --project=PROJECT_ID

    To disable deletion protection, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --no-deletion-protection \
            --project=PROJECT_ID

    To enable a change stream with a retention period of 1 day, or to update
    your table's change stream retention period to 1 day, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --change-stream-retention-period=1d \
            --project=PROJECT_ID

    To disable a change stream, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --clear-change-stream-retention-period \
            --project=PROJECT_ID

    To enable the default automated backup policy on a table, or update a table
    to use the default policy (retention_period=7d, frequency=1d), run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --enable-automated-backup \
            --project=PROJECT_ID

    To disable automated backup: run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --disable-automated-backup \
            --project=PROJECT_ID

    To enable or update a custom automated backup policy and configure it to
    retain backups for 30 days, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --automated-backup-retention-period=30d \
            --project=PROJECT_ID

    To enable or update a custom automated backup policy and configure it to
    take backups in only us-central1-b and us-east1-c, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID \
            --automated-backup-locations=us-central1-b,us-east1-c \
            --project=PROJECT_ID

    To empty the automated backup locations list, run:

        $ gcloud bigtable instances tables update TABLE_ID \
            --instance=INSTANCE_ID --clear-automated-backup-locations \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Table resource - Cloud Bigtable table to update. The arguments in this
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

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --deletion-protection
        Once specified, the table is deletion protected.

     --ignore-warnings
        If true, warnings about potentially risky changes (such as enabling
        tiered storage or clearing row key schemas) will be ignored and the
        update will proceed.

     --row-key-schema-pre-encoded-bytes
        By default, Base64 encoding is applied to all binary fields in the
        YAML/JSON file (for example, encoding.delimitedBytes.delimiter).

        Use this to indicate that all binary fields are already encoded in the
        YAML/JSON file and should not be encoded again.

        This field is only used when row-key-schema-definition-file is set. It
        is ignored if clear-row-key-schema is set.

     At most one of these can be specified:

       Group for automated backup policy parameters.

       --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD
          The retention period for the automated backup (for example, 30d for
          30 days). The minimum retention period is 3d and the maximum is 90d.
          Setting this flag enables automated backup for the table. If you
          don't specify this flag, the retention period defaults to 7 days.

       At most one of these can be specified:

         --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION
            The amount of time that automated backups remain hot, in the format
            of 24h for 24 hours. If specified, the backups created by this
            policy are HOT backups. If not specified, the backups are STANDARD
            backups. The value must be at least 24h and at most 10d, and can't
            exceed the policy's retention period. Only SSD instances support
            HOT automated backups. Setting this flag enables automated backup
            for the table.

         --clear-automated-backup-keep-hot-duration
            Stops keeping automated backups hot. Subsequent backups created by
            the policy are STANDARD backups.

       At most one of these can be specified:

         --automated-backup-locations=[LOCATION,...]
            A list of Cloud Bigtable zones where automated backups are allowed
            to be created. If empty, automated backups are created in all zones
            of the instance. Locations are in the format
            projects/{project}/locations/{zone}. Setting this flag enables
            automated backup for the table.

         --clear-automated-backup-locations
            Empty the automated backup locations list if populated.

       At most one of these can be specified:

         --disable-automated-backup
            Once set, disables automated backup policy for the table.

         --enable-automated-backup
            Enables the default automated backup policy (retention_period=7d,
            frequency=1d) for the table. Note: If a table has automated backup
            enabled, this flag resets it to the default policy.

     At most one of these can be specified:

       --change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD
          The length of time to retain change stream data for the table, in the
          range of [1 day, 7 days]. Acceptable units are days (d), hours (h),
          minutes (m), and seconds (s). If not already specified, enables a
          change stream for the table. Examples: 5d or 48h.

       --clear-change-stream-retention-period
          This disables the change stream and eventually removes the change
          stream data.

     Whether to update or clear the row key schema in the updated table. Only
     one of these flags can be set.

     At most one of these can be specified:

       --clear-row-key-schema
          Whether to clear the row key schema in the updated table.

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

        $ gcloud alpha bigtable instances tables update

        $ gcloud beta bigtable instances tables update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud bigtable instances tables update TABLE_ID \
    --instance=INSTANCE_ID \
    --automated-backup-locations=projects/PROJECT_ID/locations/us-central1-b,projects/PROJECT_ID/locations/us-east1-c \
    --project=PROJECT_ID
```

### gcloud beta bigtable instances tables update

```text
NAME
    gcloud beta bigtable instances tables update - update an existing Cloud
        Bigtable table

SYNOPSIS
    gcloud beta bigtable instances tables update (TABLE : --instance=INSTANCE)
        [--async] [--deletion-protection] [--ignore-warnings]
        [--row-key-schema-pre-encoded-bytes]
        [--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD
          --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION | --clear-automated-backup-keep-hot-duration --automated-backup-locations=[LOCATION,
          ...] | --clear-automated-backup-locations
          | --disable-automated-backup | --enable-automated-backup]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD
          | --clear-change-stream-retention-period]
        [--clear-row-key-schema
          | --row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [--clear-tiered-storage-config
          | --tiered-storage-infrequent-access-older-than=TIERED_STORAGE_INFREQUENT_ACCESS_OLDER_THAN]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances tables update

```text
NAME
    gcloud alpha bigtable instances tables update - update an existing Cloud
        Bigtable table

SYNOPSIS
    gcloud alpha bigtable instances tables update (TABLE : --instance=INSTANCE)
        [--async] [--deletion-protection] [--ignore-warnings]
        [--row-key-schema-pre-encoded-bytes]
        [--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD
          --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION | --clear-automated-backup-keep-hot-duration --automated-backup-locations=[LOCATION,
          ...] | --clear-automated-backup-locations
          | --disable-automated-backup | --enable-automated-backup]
        [--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD
          | --clear-change-stream-retention-period]
        [--clear-row-key-schema
          | --row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE]
        [--clear-tiered-storage-config
          | --tiered-storage-infrequent-access-older-than=TIERED_STORAGE_INFREQUENT_ACCESS_OLDER_THAN]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances tables update` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud bigtable instances tables update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable instances tables update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable instances tables update` | `--deletion-protection` | FLAGS | Once specified, the table is deletion protected. |
| `gcloud bigtable instances tables update` | `--ignore-warnings` | FLAGS | If true, warnings about potentially risky changes (such as enabling tiered storage or clearing row key schemas) will be ignored and the update will proceed. |
| `gcloud bigtable instances tables update` | `--row-key-schema-pre-encoded-bytes` | FLAGS | By default, Base64 encoding is applied to all binary fields in the YAML/JSON file (for example, encoding.delimitedBytes.delimiter). |
| `gcloud bigtable instances tables update` | `--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD` | FLAGS | The retention period for the automated backup (for example, 30d for 30 days). |
| `gcloud bigtable instances tables update` | `--automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION` | FLAGS | The amount of time that automated backups remain hot, in the format of 24h for 24 hours. |
| `gcloud bigtable instances tables update` | `--clear-automated-backup-keep-hot-duration` | FLAGS | Stops keeping automated backups hot. |
| `gcloud bigtable instances tables update` | `--automated-backup-locations=[LOCATION,...]` | FLAGS | A list of Cloud Bigtable zones where automated backups are allowed to be created. |
| `gcloud bigtable instances tables update` | `--clear-automated-backup-locations` | FLAGS | Empty the automated backup locations list if populated. |
| `gcloud bigtable instances tables update` | `--disable-automated-backup` | FLAGS | Once set, disables automated backup policy for the table. |
| `gcloud bigtable instances tables update` | `--enable-automated-backup` | FLAGS | Enables the default automated backup policy (retention\_period=7d, frequency=1d) for the table. |
| `gcloud bigtable instances tables update` | `--change-stream-retention-period=CHANGE_STREAM_RETENTION_PERIOD` | FLAGS | The length of time to retain change stream data for the table, in the range of \[1 day, 7 days\]. |
| `gcloud bigtable instances tables update` | `--clear-change-stream-retention-period` | FLAGS | This disables the change stream and eventually removes the change stream data. |
| `gcloud bigtable instances tables update` | `--clear-row-key-schema` | FLAGS | Whether to clear the row key schema in the updated table. |
| `gcloud bigtable instances tables update` | `--row-key-schema-definition-file=ROW_KEY_SCHEMA_DEFINITION_FILE` | FLAGS | The row key schema for the table. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `TABLE_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the flag description says "Locations are in the format projects/{project}/locations/{zone}" and gcloud 593.0.0 passes the values to the API unchanged (`api_lib/bigtable/tables.py`), but the example passes bare zone IDs (`us-central1-b,us-east1-c`); the runnable form uses full location names with the placeholder project `PROJECT_ID`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
