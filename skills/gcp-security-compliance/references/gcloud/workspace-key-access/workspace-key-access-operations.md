---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/operations
---

# gcloud workspace-key-access operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta workspace-key-access operations cancel

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta workspace-key-access operations cancel` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access operations cancel - cancel operations

SYNOPSIS
    gcloud beta workspace-key-access operations cancel
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel the operation, run:

        $ gcloud beta workspace-key-access operations cancel OPERATION --location=LOCATION --project=PROJECT_ID
```

### gcloud beta workspace-key-access operations delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta workspace-key-access operations delete` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access operations delete - delete operations

SYNOPSIS
    gcloud beta workspace-key-access operations delete
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the operation, run:

        $ gcloud beta workspace-key-access operations delete OPERATION --location=LOCATION --project=PROJECT_ID
```

### gcloud beta workspace-key-access operations describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta workspace-key-access operations describe` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access operations describe - describe operations

SYNOPSIS
    gcloud beta workspace-key-access operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the operation, run:

        $ gcloud beta workspace-key-access operations describe OPERATION --location=LOCATION --project=PROJECT_ID
```

### gcloud beta workspace-key-access operations list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta workspace-key-access operations list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access operations list - list operations

SYNOPSIS
    gcloud beta workspace-key-access operations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all operations, run:

        $ gcloud beta workspace-key-access operations list --location=LOCATION --project=PROJECT_ID
```

### gcloud beta workspace-key-access operations wait

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta workspace-key-access operations wait` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access operations wait - wait operations

SYNOPSIS
    gcloud beta workspace-key-access operations wait
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait the operation, run:

        $ gcloud beta workspace-key-access operations wait OPERATION --location=LOCATION --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta workspace-key-access operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta workspace-key-access operations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud beta workspace-key-access operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta workspace-key-access operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud beta workspace-key-access operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta workspace-key-access operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud beta workspace-key-access operations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta workspace-key-access operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workspace-key-access operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workspace-key-access operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workspace-key-access operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workspace-key-access operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta workspace-key-access operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta workspace-key-access operations wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `gcloud beta workspace-key-access operations cancel` example in `gcloud beta workspace-key-access operations cancel --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta workspace-key-access operations delete` example in `gcloud beta workspace-key-access operations delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta workspace-key-access operations describe` example in `gcloud beta workspace-key-access operations describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta workspace-key-access operations list` example in `gcloud beta workspace-key-access operations list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta workspace-key-access operations wait` example in `gcloud beta workspace-key-access operations wait --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
