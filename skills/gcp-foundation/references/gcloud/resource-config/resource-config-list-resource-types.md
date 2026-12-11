---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/list-resource-types
---

# gcloud resource-config list-resource-types

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta resource-config list-resource-types

```text
NAME
    gcloud beta resource-config list-resource-types - list all resources
        supported by bulk-export

SYNOPSIS
    gcloud beta resource-config list-resource-types
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all exportable resource types, run:

        $ gcloud beta resource-config list-resource-types

    To list all exportable resource types in yaml format, run:

        $ gcloud beta resource-config list-resource-types --format=yaml

    To list all exportable resource types in project my-project in json format,
    run:

        $ gcloud beta resource-config list-resource-types --format=json \
            --project=my-project
```

### gcloud alpha resource-config list-resource-types

```text
NAME
    gcloud alpha resource-config list-resource-types - list all resources
        supported by bulk-export

SYNOPSIS
    gcloud alpha resource-config list-resource-types
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta resource-config list-resource-types` | `--folder=FOLDER` | FLAGS | Folder ID to list supported resources for. |
| `gcloud beta resource-config list-resource-types` | `--organization=ORGANIZATION` | FLAGS | Organization ID to list supported resources for. |
| `gcloud beta resource-config list-resource-types` | `--project=PROJECT` | FLAGS | Project ID to list supported resources for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/list-resource-types (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
