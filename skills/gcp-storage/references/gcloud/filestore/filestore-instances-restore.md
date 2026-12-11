---
source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/restore
---

# gcloud filestore instances restore

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud filestore instances restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore instances restore - restore a Filestore instance from a
        backup

SYNOPSIS
    gcloud filestore instances restore (INSTANCE : --zone=ZONE)
        --file-share=FILE_SHARE --source-backup=SOURCE_BACKUP
        --source-backup-region=SOURCE_BACKUP_REGION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restore an existing Filestore instance from an existing backup.

EXAMPLES
    The following command restores an instance named 'INSTANCE_ID' with a
    fileshare named 'vol1' in the zone europe-west3-a from a backup named
    'my-backup' in the region europe-west3.

        $ gcloud filestore instances restore INSTANCE_ID \
            --zone=europe-west3-a --file-share=vol1 \
            --source-backup=my-backup --source-backup-region=europe-west3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the Filestore
     instance to restore. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The zone of the Filestore instance.

          To set the zone attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + set the property filestore/zone.

REQUIRED FLAGS
     --file-share=FILE_SHARE
        File share to restore from the backup.

     --source-backup=SOURCE_BACKUP
        Name of the Filestore backup to restore from.

     --source-backup-region=SOURCE_BACKUP_REGION
        Region of the Filestore backup to restore from.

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

API REFERENCE
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore instances restore

        $ gcloud beta filestore instances restore
```

### gcloud beta filestore instances restore

```text
NAME
    gcloud beta filestore instances restore - restore a Filestore instance from
        a backup

SYNOPSIS
    gcloud beta filestore instances restore (INSTANCE : --zone=ZONE)
        --file-share=FILE_SHARE --source-backup=SOURCE_BACKUP
        --source-backup-region=SOURCE_BACKUP_REGION [--async]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore instances restore

```text
NAME
    gcloud alpha filestore instances restore - restore a Filestore instance
        from a snapshot or backup

SYNOPSIS
    gcloud alpha filestore instances restore (INSTANCE : --zone=ZONE)
        --file-share=FILE_SHARE
        (--source-backup=SOURCE_BACKUP
          --source-backup-region=SOURCE_BACKUP_REGION
          | [--source-snapshot=SOURCE_SNAPSHOT
          : --source-snapshot-region=SOURCE_SNAPSHOT_REGION]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud filestore instances restore` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud filestore instances restore` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the Filestore instance. |
| `gcloud filestore instances restore` | `--file-share=FILE_SHARE` | REQUIRED FLAGS | File share to restore from the backup. |
| `gcloud filestore instances restore` | `--source-backup=SOURCE_BACKUP` | REQUIRED FLAGS | Name of the Filestore backup to restore from. |
| `gcloud filestore instances restore` | `--source-backup-region=SOURCE_BACKUP_REGION` | REQUIRED FLAGS | Region of the Filestore backup to restore from. |
| `gcloud filestore instances restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `restore` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/restore (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
