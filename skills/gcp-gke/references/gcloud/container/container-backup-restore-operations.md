---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/operations
---

# gcloud container backup-restore operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore operations describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore operations describe - describe an
        operation

SYNOPSIS
    gcloud beta container backup-restore operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an operation OPERATION in project my-project, run:

        $ gcloud beta container backup-restore operations describe \
            OPERATION --project=my-project \
            --location=LOCATION
```

### gcloud beta container backup-restore operations list

```text
NAME
    gcloud beta container backup-restore operations list - list operations

SYNOPSIS
    gcloud beta container backup-restore operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all operations in project my-project in location us-central1, run:

        $ gcloud beta container backup-restore operations list \
            --project=my-project --location=us-central1

    To list all operations in project my-project across all locations, run:

        $ gcloud beta container backup-restore operations list \
            --project=my-project
```

### gcloud alpha container backup-restore operations describe

```text
NAME
    gcloud alpha container backup-restore operations describe - describe an
        operation

SYNOPSIS
    gcloud alpha container backup-restore operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore operations list

```text
NAME
    gcloud alpha container backup-restore operations list - list operations

SYNOPSIS
    gcloud alpha container backup-restore operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta container backup-restore operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore operations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta container backup-restore operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
