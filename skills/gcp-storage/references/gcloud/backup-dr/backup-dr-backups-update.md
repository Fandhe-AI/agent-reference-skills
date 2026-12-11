---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backups/update
---

# gcloud backup-dr backups update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr backups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`), and adds `--data-source=DATA_SOURCE`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backups update - update the specified Backup

SYNOPSIS
    gcloud backup-dr backups update
        (BACKUP : --backup-vault=BACKUP_VAULT
          --data-source=DATA_SOURCE --location=LOCATION) [--async]
        [--clear-labels | --remove-labels=KEY,[KEY,...]
          | --update-labels=[KEY=VALUE,...]]
        [--enforced-retention-end-time=ENFORCED_RETENTION_END_TIME
          --expire-time=EXPIRE_TIME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the specified Backup.

EXAMPLES
    To update the enforced retention of a backup sample-backup in backup vault
    sample-vault, data source sample-ds, project PROJECT_ID and location
    us-central1, run:

        $ gcloud backup-dr backups update sample-backup \
            --backup-vault=sample-vault --data-source=sample-ds \
            --project=PROJECT_ID --location=us-central1 \
            --enforced-retention-end-time="2025-02-14T01:10:20Z"

    To update the labels on a backup named BACKUP_ID in the test-bv vault and
    us-central1 location, run:

        $ gcloud backup-dr backups update BACKUP_ID --backup-vault=test-bv \
          --location=us-central1 --update-labels=env=prod,team=storage \
          --project=PROJECT_ID \
          --data-source=DATA_SOURCE

    To remove the env label from the same backup, run:

        $ gcloud backup-dr backups update BACKUP_ID --backup-vault=test-bv \
          --location=us-central1 --remove-labels=env \
          --project=PROJECT_ID \
          --data-source=DATA_SOURCE

    To clear all labels from the backup, run:

        $ gcloud backup-dr backups update BACKUP_ID --backup-vault=test-bv \
          --location=us-central1 --clear-labels \
          --project=PROJECT_ID \
          --data-source=DATA_SOURCE

POSITIONAL ARGUMENTS
     Backup resource - Name of the backup to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP
          ID of the Backup or fully qualified identifier for the Backup.

          To set the name attribute:
          + provide the argument backup on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --backup-vault=BACKUP_VAULT
          The ID of the Backup Vault.

          To set the backup-vault attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-vault on the command line.

       --data-source=DATA_SOURCE
          The ID of the Data Source.

          To set the data-source attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --data-source on the command line.

       --location=LOCATION
          The location of the Backup.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     At most one of these can be specified:

       --clear-labels
          Remove all labels from the backup.

          If the backup has no labels, this operation is a no-op.

       --remove-labels=KEY,[KEY,...]
          A list of label keys to remove from the backup.

          If a label does not exist, it is silently ignored.

       --update-labels=[KEY=VALUE,...]
          A list of labels to apply to the backup.

          Keys must start with a lowercase letter and contain only lowercase
          letters, numbers, and hyphens, and must be between 1 and 63
          characters long. Values must contain only lowercase letters, numbers,
          and hyphens, and must be between 0 and 63 characters long.

          For example: --update-labels=env=prod,team=storage

     Update Backup Flags

     --enforced-retention-end-time=ENFORCED_RETENTION_END_TIME
        Backups cannot be deleted until this time or later. This period can be
        extended, but not shortened. It should be specified in the format of
        "YYYY-MM-DD".

        * For backup configured with a backup appliance, there are additional
          restrictions: 1. Enforced retention cannot be extended past the
          expiry time. 2. Enforced retention can only be updated for finalized
          backups.

     --expire-time=EXPIRE_TIME
        The date when this backup is automatically expired. This date can be
        extended, but not shortened. It should be specified in the format of
        "YYYY-MM-DD".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Updates a specific backup

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backups update

        $ gcloud beta backup-dr backups update
```

### gcloud beta backup-dr backups update

```text
NAME
    gcloud beta backup-dr backups update - update the specified Backup

SYNOPSIS
    gcloud beta backup-dr backups update
        (BACKUP : --backup-vault=BACKUP_VAULT
          --data-source=DATA_SOURCE --location=LOCATION) [--async]
        [--clear-labels | --remove-labels=KEY,[KEY,...]
          | --update-labels=[KEY=VALUE,...]]
        [--enforced-retention-end-time=ENFORCED_RETENTION_END_TIME
          --expire-time=EXPIRE_TIME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backups update

```text
NAME
    gcloud alpha backup-dr backups update - update the specified Backup

SYNOPSIS
    gcloud alpha backup-dr backups update
        (BACKUP : --backup-vault=BACKUP_VAULT
          --data-source=DATA_SOURCE --location=LOCATION) [--async]
        [--clear-labels | --remove-labels=KEY,[KEY,...]
          | --update-labels=[KEY=VALUE,...]]
        [--enforced-retention-end-time=ENFORCED_RETENTION_END_TIME
          --expire-time=EXPIRE_TIME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr backups update` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the Backup or fully qualified identifier for the Backup. |
| `gcloud backup-dr backups update` | `--backup-vault=BACKUP_VAULT` | POSITIONAL ARGUMENTS | The ID of the Backup Vault. |
| `gcloud backup-dr backups update` | `--data-source=DATA_SOURCE` | POSITIONAL ARGUMENTS | The ID of the Data Source. |
| `gcloud backup-dr backups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Backup. |
| `gcloud backup-dr backups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr backups update` | `--clear-labels` | FLAGS | Remove all labels from the backup. |
| `gcloud backup-dr backups update` | `--remove-labels=KEY,[KEY,...]` | FLAGS | A list of label keys to remove from the backup. |
| `gcloud backup-dr backups update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | A list of labels to apply to the backup. |
| `gcloud backup-dr backups update` | `--enforced-retention-end-time=ENFORCED_RETENTION_END_TIME` | FLAGS | Backups cannot be deleted until this time or later. |
| `gcloud backup-dr backups update` | `--expire-time=EXPIRE_TIME` | FLAGS | The date when this backup is automatically expired. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_ID`), also in their descriptions. Examples that omit the `--data-source` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--data-source=DATA_SOURCE`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backups/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
