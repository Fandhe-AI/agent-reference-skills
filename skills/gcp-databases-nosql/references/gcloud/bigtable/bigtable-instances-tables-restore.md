---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/restore
---

# gcloud bigtable instances tables restore

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances tables restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder (`SOURCE_PROJECT_ID` and `DESTINATION_PROJECT_ID` in the cross-project example); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances tables restore - restore a Cloud Bigtable backup
        to a new table

SYNOPSIS
    gcloud bigtable instances tables restore
        (--destination=DESTINATION
          : --destination-instance=DESTINATION_INSTANCE)
        (--source=SOURCE
          : --source-cluster=SOURCE_CLUSTER --source-instance=SOURCE_INSTANCE)
        [--async] [--[no-]deletion-protection]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command restores a Cloud Bigtable backup to a new table.

EXAMPLES
    To restore table 'table2' from backup 'backup1', run:

        $ gcloud bigtable instances tables restore \
            --source-instance=instance1 --source-cluster=cluster1 \
            --source=backup1 --destination-instance=instance1 \
            --destination=table2 \
            --project=PROJECT_ID

    To restore table 'table2' from backup 'backup1' in a different project,
    run:

        $ gcloud bigtable instances tables restore \
            --source=projects/SOURCE_PROJECT_ID/instances/instance1/clusters/cluster1/backups/backup1 \
            --destination=projects/DESTINATION_PROJECT_ID/instances/instance2/tables/table2 \
            --project=DESTINATION_PROJECT_ID

REQUIRED FLAGS
     Table resource - The destination to restore to. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --destination on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --destination=DESTINATION
          ID of the table or fully qualified identifier for the table.

          To set the destination attribute:
          + provide the argument --destination on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-instance=DESTINATION_INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument --destination on the command line with a
            fully specified name;
          + provide the argument --destination-instance on the command line;
          + provide the argument --source-instance on the command line.

     Backup resource - The source to restore from. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --source=SOURCE
          ID of the backup or fully qualified identifier for the backup.

          To set the source attribute:
          + provide the argument --source on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --source-cluster=SOURCE_CLUSTER
          Name of the Bigtable cluster.

          To set the cluster attribute:
          + provide the argument --source on the command line with a fully
            specified name;
          + provide the argument --source-cluster on the command line.

       --source-instance=SOURCE_INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument --source on the command line with a fully
            specified name;
          + provide the argument --source-instance on the command line;
          + provide the argument --destination-instance on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --[no-]deletion-protection
        Indicates whether the restored table is protected against deletion.
        Disabled by default. Use --deletion-protection to enable and
        --no-deletion-protection to disable.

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

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances tables restore

        $ gcloud beta bigtable instances tables restore
```

### gcloud beta bigtable instances tables restore

```text
NAME
    gcloud beta bigtable instances tables restore - restore a Cloud Bigtable
        backup to a new table

SYNOPSIS
    gcloud beta bigtable instances tables restore
        (--destination=DESTINATION
          : --destination-instance=DESTINATION_INSTANCE)
        (--source=SOURCE
          : --source-cluster=SOURCE_CLUSTER --source-instance=SOURCE_INSTANCE)
        [--async] [--[no-]deletion-protection]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances tables restore

```text
NAME
    gcloud alpha bigtable instances tables restore - restore a Cloud Bigtable
        backup to a new table

SYNOPSIS
    gcloud alpha bigtable instances tables restore
        (--destination=DESTINATION
          : --destination-instance=DESTINATION_INSTANCE)
        (--source=SOURCE
          : --source-cluster=SOURCE_CLUSTER --source-instance=SOURCE_INSTANCE)
        [--async] [--[no-]deletion-protection]
        [--enable-automated-backup
          | --automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION --automated-backup-locations=[LOCATION,
          ...]
          --automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances tables restore` | `--destination=DESTINATION` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud bigtable instances tables restore` | `--destination-instance=DESTINATION_INSTANCE` | REQUIRED FLAGS | Name of the Bigtable instance. |
| `gcloud bigtable instances tables restore` | `--source=SOURCE` | REQUIRED FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud bigtable instances tables restore` | `--source-cluster=SOURCE_CLUSTER` | REQUIRED FLAGS | Name of the Bigtable cluster. |
| `gcloud bigtable instances tables restore` | `--source-instance=SOURCE_INSTANCE` | REQUIRED FLAGS | Name of the Bigtable instance. |
| `gcloud bigtable instances tables restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable instances tables restore` | `--[no-]deletion-protection` | OPTIONAL FLAGS | Indicates whether the restored table is protected against deletion. |
| `gcloud bigtable instances tables restore` | `--enable-automated-backup` | OPTIONAL FLAGS | Enables the default automated backup policy (retention\_period=7d, frequency=1d) for the table. |
| `gcloud bigtable instances tables restore` | `--automated-backup-keep-hot-duration=AUTOMATED_BACKUP_KEEP_HOT_DURATION` | OPTIONAL FLAGS | The amount of time that automated backups remain hot, in the format of 24h for 24 hours. |
| `gcloud bigtable instances tables restore` | `--automated-backup-locations=[LOCATION,...]` | OPTIONAL FLAGS | A list of Cloud Bigtable zones where you can create automated backups. |
| `gcloud bigtable instances tables restore` | `--automated-backup-retention-period=AUTOMATED_BACKUP_RETENTION_PERIOD` | OPTIONAL FLAGS | The retention period for the automated backup (for example, 30d for 30 days). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `restore` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/restore (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
