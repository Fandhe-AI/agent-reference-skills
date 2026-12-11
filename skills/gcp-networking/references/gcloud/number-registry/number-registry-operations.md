---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/operations
---

# gcloud number-registry operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry operations cancel

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha number-registry operations cancel` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry operations cancel - cancel operations

SYNOPSIS
    gcloud alpha number-registry operations cancel
        (OPERATION : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel the operation, run:

        $ gcloud alpha number-registry operations cancel OPERATION --location=LOCATION --organization=ORGANIZATION
```

### gcloud alpha number-registry operations delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha number-registry operations delete` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry operations delete - delete operations

SYNOPSIS
    gcloud alpha number-registry operations delete
        (OPERATION : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the operation, run:

        $ gcloud alpha number-registry operations delete OPERATION --location=LOCATION --organization=ORGANIZATION
```

### gcloud alpha number-registry operations describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha number-registry operations describe` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry operations describe - describe operations

SYNOPSIS
    gcloud alpha number-registry operations describe
        (OPERATION : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the operation, run:

        $ gcloud alpha number-registry operations describe OPERATION --location=LOCATION --organization=ORGANIZATION
```

### gcloud alpha number-registry operations list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha number-registry operations list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry operations list - list operations

SYNOPSIS
    gcloud alpha number-registry operations list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all operations, run:

        $ gcloud alpha number-registry operations list --location=LOCATION --organization=ORGANIZATION
```

### gcloud alpha number-registry operations wait

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha number-registry operations wait` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry operations wait - wait operations

SYNOPSIS
    gcloud alpha number-registry operations wait
        (OPERATION : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait the operation, run:

        $ gcloud alpha number-registry operations wait OPERATION --location=LOCATION --organization=ORGANIZATION
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha number-registry operations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud alpha number-registry operations cancel` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the operation resource. |
| `gcloud alpha number-registry operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha number-registry operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud alpha number-registry operations delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the operation resource. |
| `gcloud alpha number-registry operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha number-registry operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud alpha number-registry operations describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the operation resource. |
| `gcloud alpha number-registry operations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry operations list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization id of the location resource. |
| `gcloud alpha number-registry operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha number-registry operations wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud alpha number-registry operations wait` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the operation resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `gcloud alpha number-registry operations cancel` example in `gcloud alpha number-registry operations cancel --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION --organization=ORGANIZATION`), so replace them with your values.
- Corrected from the official docs: the `gcloud alpha number-registry operations delete` example in `gcloud alpha number-registry operations delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION --organization=ORGANIZATION`), so replace them with your values.
- Corrected from the official docs: the `gcloud alpha number-registry operations describe` example in `gcloud alpha number-registry operations describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION --organization=ORGANIZATION`), so replace them with your values.
- Corrected from the official docs: the `gcloud alpha number-registry operations list` example in `gcloud alpha number-registry operations list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION --organization=ORGANIZATION`), so replace them with your values.
- Corrected from the official docs: the `gcloud alpha number-registry operations wait` example in `gcloud alpha number-registry operations wait --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`OPERATION --location=LOCATION --organization=ORGANIZATION`), so replace them with your values.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
