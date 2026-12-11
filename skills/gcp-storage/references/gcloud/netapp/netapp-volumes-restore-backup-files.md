---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/restore-backup-files
---

# gcloud netapp volumes restore-backup-files

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes restore-backup-files

Adapted (not in the official docs): in this help text, the `restore-backup-files` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes restore-backup-files - restore specific files from a
        backup to a Volume

SYNOPSIS
    gcloud netapp volumes restore-backup-files (VOLUME : --location=LOCATION)
        --file-list=FILE_LIST,[FILE_LIST,...]
        (--backup=BACKUP : --backup_vault=BACKUP_VAULT) [--async]
        [--restore-destination-path=RESTORE_DESTINATION_PATH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restore specific files from a backup to a Volume

EXAMPLES
    The following command restores file1.txt and file2.txt from the given
    backup to a Volume named NAME to the directory
    /path/to/destination/directory.

        $ gcloud netapp volumes restore-backup-files NAME \
          --location=us-central1 --backup=backup-1 \
          --file-list=file1.txt,file2.txt \
          --restore-destination-path=/path/to/destination/directory \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Volume resource - The Volume to restore into. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VOLUME
          ID of the volume or fully qualified identifier for the volume.

          To set the volume attribute:
          + provide the argument volume on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the volume.

          To set the location attribute:
          + provide the argument volume on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

REQUIRED FLAGS
     --file-list=FILE_LIST,[FILE_LIST,...]
        List of files to be restored in the form of their absolute path as in
        source volume.

     Backup resource - The Backup from which files are restored back to the
     Volume. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --backup on the command line with a fully
        specified name;
      * set the property netapp/location.

     This must be specified.

       --backup=BACKUP
          ID of the backup or fully qualified identifier for the backup.

          To set the backup attribute:
          + provide the argument --backup on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --backup_vault=BACKUP_VAULT
          The Backup Vault of the backup.

          To set the backup_vault attribute:
          + provide the argument --backup on the command line with a fully
            specified name;
          + provide the argument --backup_vault on the command line;
          + provide the argument --backup-vault on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --restore-destination-path=RESTORE_DESTINATION_PATH
        Name of the absolute directory path in the destination volume..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes restore-backup-files

        $ gcloud beta netapp volumes restore-backup-files
```

### gcloud beta netapp volumes restore-backup-files

```text
NAME
    gcloud beta netapp volumes restore-backup-files - restore specific files
        from a backup to a Volume

SYNOPSIS
    gcloud beta netapp volumes restore-backup-files
        (VOLUME : --location=LOCATION) --file-list=FILE_LIST,[FILE_LIST,...]
        (--backup=BACKUP : --backup_vault=BACKUP_VAULT) [--async]
        [--restore-destination-path=RESTORE_DESTINATION_PATH]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes restore-backup-files

```text
NAME
    gcloud alpha netapp volumes restore-backup-files - restore specific files
        from a backup to a Volume

SYNOPSIS
    gcloud alpha netapp volumes restore-backup-files
        (VOLUME : --location=LOCATION) --file-list=FILE_LIST,[FILE_LIST,...]
        (--backup=BACKUP : --backup_vault=BACKUP_VAULT) [--async]
        [--restore-destination-path=RESTORE_DESTINATION_PATH]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes restore-backup-files` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes restore-backup-files` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the volume. |
| `gcloud netapp volumes restore-backup-files` | `--file-list=FILE_LIST,[FILE_LIST,...]` | REQUIRED FLAGS | List of files to be restored in the form of their absolute path as in source volume. |
| `gcloud netapp volumes restore-backup-files` | `--backup=BACKUP` | REQUIRED FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud netapp volumes restore-backup-files` | `--backup_vault=BACKUP_VAULT` | REQUIRED FLAGS | The Backup Vault of the backup. |
| `gcloud netapp volumes restore-backup-files` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes restore-backup-files` | `--restore-destination-path=RESTORE_DESTINATION_PATH` | OPTIONAL FLAGS | Name of the absolute directory path in the destination volume.. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `restore-backup-files` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/restore-backup-files (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
