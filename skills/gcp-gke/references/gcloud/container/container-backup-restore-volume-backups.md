---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/volume-backups
---

# gcloud container backup-restore volume-backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore volume-backups describe

```text
NAME
    gcloud beta container backup-restore volume-backups describe - describe a
        volume backup

SYNOPSIS
    gcloud beta container backup-restore volume-backups describe
        (VOLUME_BACKUP
          : --backup=BACKUP --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a volume backup my-volume-backup in project my-project in
    location us-central1 under backup plan my-backup-plan under backup
    my-backup, run:

        $ gcloud beta container backup-restore volume-backups describe \
            my-volume-backup --project=my-project --location=us-central1 \
            --backup-plan=my-backup-plan --backup=my-backup
```

### gcloud beta container backup-restore volume-backups list

```text
NAME
    gcloud beta container backup-restore volume-backups list - list volume
        backups

SYNOPSIS
    gcloud beta container backup-restore volume-backups list
        [--backup=BACKUP --backup-plan=BACKUP_PLAN --location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all volume backups in project my-project in location us-central1
    under backup plan my-backup-plan under backup my-backup, run:

        $ gcloud beta container backup-restore volume-backups list \
            --backup-plan=my-backup-plan --backup=my-backup \
            --project=my-project --location=us-central1

    To list all volume backups in project 'my-project' in location
    'us-central1' under all backup plans under all backups, run:

        $ gcloud beta container backup-restore volume-backups list \
            --project=my-project --location=us-central1

    To list all volume backups in project 'my-project' across all locations
    under all backup plans under all backups, run:

        $ gcloud beta container backup-restore volume-backups list \
            --project=my-project
```

### gcloud alpha container backup-restore volume-backups describe

```text
NAME
    gcloud alpha container backup-restore volume-backups describe - describe a
        volume backup

SYNOPSIS
    gcloud alpha container backup-restore volume-backups describe
        (VOLUME_BACKUP
          : --backup=BACKUP --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore volume-backups list

```text
NAME
    gcloud alpha container backup-restore volume-backups list - list volume
        backups

SYNOPSIS
    gcloud alpha container backup-restore volume-backups list
        [--backup=BACKUP --backup-plan=BACKUP_PLAN --location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore volume-backups describe` | `VOLUME_BACKUP` | POSITIONAL ARGUMENTS | ID of the volume backup or fully qualified identifier for the volume backup. |
| `gcloud beta container backup-restore volume-backups describe` | `--backup=BACKUP` | POSITIONAL ARGUMENTS | Backup name. |
| `gcloud beta container backup-restore volume-backups describe` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore volume-backups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore volume-backups list` | `--backup=BACKUP` | FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore volume-backups list` | `--backup-plan=BACKUP_PLAN` | FLAGS | Backup Plan name. |
| `gcloud beta container backup-restore volume-backups list` | `--location=LOCATION` | FLAGS | Google Cloud location. |
| `gcloud beta container backup-restore volume-backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore volume-backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore volume-backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore volume-backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore volume-backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/volume-backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
