---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/disks/get-async-replication-status
---

# gcloud compute disks get-async-replication-status

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute disks get-async-replication-status

Adapted (not in the official docs): in this help text, the word `or` that ends the first command line of the example is removed (the two commands are alternatives); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute disks get-async-replication-status - retrieves the
        status of asynchronous replication for a Compute Engine persistent
        disk-pair

SYNOPSIS
    gcloud alpha compute disks get-async-replication-status DISK_NAME
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Replication status can be fetched by using either the primary or the
    secondary disk. To get the current replication status of the disk-pair with
    the primary disk 'primary-disk-1' in zone 'us-east1-a', and project
    'my-project1' and the secondary disk 'secondary-disk-1' in zone
    'us-west1-a', and the project 'my-project2', the following commands can be
    used:

        $ gcloud alpha compute disks get-async-replication-status \
            primary-disk-1 --zone=us-east1-a --project=my-project1
        $ gcloud alpha compute disks get-async-replication-status \
            secondary-disk-1 --zone=us-west1-a --project=my-project2
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute disks get-async-replication-status` | `DISK_NAME` | POSITIONAL ARGUMENTS | Name of the disk to operate on. |
| `gcloud alpha compute disks get-async-replication-status` | `--region=REGION` | FLAGS | Region of the disk to operate on. |
| `gcloud alpha compute disks get-async-replication-status` | `--zone=ZONE` | FLAGS | Zone of the disk to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Corrected from the official docs: the example in `gcloud help` ends its first command line with the word `or` (`... --project=my-project1 or`), which a shell passes to the command as an extra positional argument (the SYNOPSIS takes only `DISK_NAME`); this page removes it. The two commands are alternatives: run one of them, using either the primary or the secondary disk.
- Text taken verbatim (except the example marked Adapted (see the Corrected line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the example marked Adapted (see the Corrected line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/disks/get-async-replication-status (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
