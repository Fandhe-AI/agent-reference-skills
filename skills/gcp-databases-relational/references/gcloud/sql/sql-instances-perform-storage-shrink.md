---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/perform-storage-shrink
---

# gcloud sql instances perform-storage-shrink

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances perform-storage-shrink

```text
NAME
    gcloud sql instances perform-storage-shrink - performs a storage size
        decrease of a Cloud SQL instance

SYNOPSIS
    gcloud sql instances perform-storage-shrink INSTANCE [--async]
        [--storage-size=STORAGE_SIZE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Performs a storage size decrease of a Cloud SQL instance.

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --storage-size=STORAGE_SIZE
        The target storage size must be an integer that represents the number
        of GB. For example, --storage-size=10GB. Only supported for primary or
        standalone instances. You can't set a target storage size for a replica
        instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances perform-storage-shrink

        $ gcloud beta sql instances perform-storage-shrink
```

### gcloud beta sql instances perform-storage-shrink

```text
NAME
    gcloud beta sql instances perform-storage-shrink - performs a storage size
        decrease of a Cloud SQL instance

SYNOPSIS
    gcloud beta sql instances perform-storage-shrink INSTANCE [--async]
        [--storage-size=STORAGE_SIZE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances perform-storage-shrink

```text
NAME
    gcloud alpha sql instances perform-storage-shrink - performs a storage size
        decrease of a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql instances perform-storage-shrink INSTANCE [--async]
        [--storage-size=STORAGE_SIZE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances perform-storage-shrink` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances perform-storage-shrink` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances perform-storage-shrink` | `--storage-size=STORAGE_SIZE` | FLAGS | The target storage size must be an integer that represents the number of GB. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/perform-storage-shrink (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
