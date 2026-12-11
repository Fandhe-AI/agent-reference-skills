---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/clone
---

# gcloud sql instances clone

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances clone

Adapted (not in the official docs): in this help text, the `clone` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SOURCE_ID`), and adds `--restore-database-name=RESTORE_DATABASE_NAME`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances clone - clones a Cloud SQL instance

SYNOPSIS
    gcloud sql instances clone SOURCE DESTINATION [--async]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE]
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [--bin-log-file-name=BIN_LOG_FILE_NAME
          --bin-log-position=BIN_LOG_POSITION | [--point-in-time=POINT_IN_TIME
          : --restore-database-name=RESTORE_DATABASE_NAME]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud sql instances clone creates a clone of a Cloud SQL instance. The
    clone is an independent copy of the source instance with the same data and
    settings. Source and destination instances must be in the same project. An
    instance can be cloned from its current state, or from an earlier point in
    time.

    For MySQL: The binary log coordinates or timestamp (point in time), if
    specified, act as the point in time the source instance is cloned from. If
    not specified, the current state of the instance is cloned.

    For PostgreSQL: The point in time, if specified, defines a past state of
    the instance to clone. If not specified, the current state of the instance
    is cloned.

    For SQL Server: The point in time, if specified, defines a past state of
    the instance to clone. If not specified, the current state of the instance
    is cloned.

EXAMPLES
    To clone an instance from its current state (most recent binary log
    coordinates):

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --project=PROJECT_ID

    To clone a MySQL instance from an earlier point in time (past binary log
    coordinates):

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --bin-log-file-name mysql-bin.000020 --bin-log-position 170 \
            --project=PROJECT_ID

    To clone a MySQL source instance at a specific point in time:

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --point-in-time '2012-11-15T16:19:00.094Z' \
            --project=PROJECT_ID \
            --restore-database-name=RESTORE_DATABASE_NAME

    To clone a PostgreSQL source instance at a specific point in time:

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --point-in-time '2012-11-15T16:19:00.094Z' \
            --project=PROJECT_ID \
            --restore-database-name=RESTORE_DATABASE_NAME

    To clone a SQL Server source instance at a specific point in time:

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --point-in-time '2012-11-15T16:19:00.094Z' \
            --project=PROJECT_ID \
            --restore-database-name=RESTORE_DATABASE_NAME

    To clone a deleted instance, include the name and deletion time of the
    source instance:

        $ gcloud sql instances clone SOURCE_ID my-cloned-instance \
            --source-instance-deletion-time '2012-11-15T16:19:00.094Z' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SOURCE
        Cloud SQL instance ID of the source.

     DESTINATION
        Cloud SQL instance ID of the clone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --preferred-secondary-zone=PREFERRED_SECONDARY_ZONE
        The preferred secondary zone for the cloned regional instance. If you
        specify a value for this flag, then the destination instance uses the
        value as the secondary zone. The secondary zone can't be the same as
        the primary zone.

     --preferred-zone=PREFERRED_ZONE
        The preferred zone for the cloned instance. If you specify a value for
        this flag, then the destination instance uses the value as the primary
        zone.

     --source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME
        The time the source instance was deleted. This is required if cloning
        from a deleted instance.

     At most one of these can be specified:

       Binary log coordinates for point-in-time recovery.

       --bin-log-file-name=BIN_LOG_FILE_NAME
          The name of the binary log file. Enable point-in-time recovery on the
          source instance to create a binary log file. If specified with
          <--bin-log-position> to form a valid binary log coordinate, it
          defines an earlier point in time to clone a source instance from. For
          example, mysql-bin.000001.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --bin-log-position=BIN_LOG_POSITION
          Represents the state of an instance at any given point in time inside
          a binary log file. If specified along with <--bin-log-file-name> to
          form a valid binary log coordinate, it defines an earlier point in
          time to clone a source instance from. For example, 123 (a numeric
          value).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --point-in-time=POINT_IN_TIME
          Represents the state of an instance at any given point in time inside
          a transaction log file. For MySQL, the binary log file is used for
          transaction logs. For PostgreSQL, the write-ahead log file is used
          for transaction logs. For SQL Server, the log backup file is used for
          such purpose. To create a transaction log, enable point-in-time
          recovery on the source instance. Instance should have transaction
          logs accumulated up to the point in time they want to restore up to.
          Uses RFC 3339 format in UTC timezone. If specified, defines a past
          state of the instance to clone. For example,
          '2012-11-15T16:19:00.094Z'.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --restore-database-name=RESTORE_DATABASE_NAME
          The name of the database to be restored for a point-in-time restore.
          If set, the destination instance will only restore the specified
          database.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances clone

        $ gcloud beta sql instances clone
```

### gcloud beta sql instances clone

```text
NAME
    gcloud beta sql instances clone - clones a Cloud SQL instance

SYNOPSIS
    gcloud beta sql instances clone SOURCE DESTINATION [--async]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE]
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [--bin-log-file-name=BIN_LOG_FILE_NAME
          --bin-log-position=BIN_LOG_POSITION | [--point-in-time=POINT_IN_TIME
          : --restore-database-name=RESTORE_DATABASE_NAME]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances clone

```text
NAME
    gcloud alpha sql instances clone - clones a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql instances clone SOURCE DESTINATION
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE]
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [--bin-log-file-name=BIN_LOG_FILE_NAME
          --bin-log-position=BIN_LOG_POSITION | [--point-in-time=POINT_IN_TIME
          : --restore-database-name=RESTORE_DATABASE_NAME]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances clone` | `SOURCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID of the source. |
| `gcloud sql instances clone` | `DESTINATION` | POSITIONAL ARGUMENTS | Cloud SQL instance ID of the clone. |
| `gcloud sql instances clone` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances clone` | `--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE` | FLAGS | The preferred secondary zone for the cloned regional instance. |
| `gcloud sql instances clone` | `--preferred-zone=PREFERRED_ZONE` | FLAGS | The preferred zone for the cloned instance. |
| `gcloud sql instances clone` | `--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME` | FLAGS | The time the source instance was deleted. |
| `gcloud sql instances clone` | `--bin-log-file-name=BIN_LOG_FILE_NAME` | FLAGS | The name of the binary log file. |
| `gcloud sql instances clone` | `--bin-log-position=BIN_LOG_POSITION` | FLAGS | Represents the state of an instance at any given point in time inside a binary log file. |
| `gcloud sql instances clone` | `--point-in-time=POINT_IN_TIME` | FLAGS | Represents the state of an instance at any given point in time inside a transaction log file. |
| `gcloud sql instances clone` | `--restore-database-name=RESTORE_DATABASE_NAME` | FLAGS | The name of the database to be restored for a point-in-time restore. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `clone` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SOURCE_ID`), also in their descriptions. Examples that omit the `--restore-database-name` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--restore-database-name=RESTORE_DATABASE_NAME`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/clone (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
