---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/manage/billing-metadata/describe
---

# gcloud scc manage billing-metadata describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc manage billing-metadata describe

```text
NAME
    gcloud alpha scc manage billing-metadata describe - get the billing
        metadata for a specific resource

SYNOPSIS
    gcloud alpha scc manage billing-metadata describe
        (--organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a billing metadata for organization 123, run:

        $ gcloud alpha scc manage billing-metadata describe \
            --organization=123

    To get the details of a billing metadata for project 456, run:

        $ gcloud alpha scc manage billing-metadata describe --project=456

    You can also specify the parent more generally for organizations:

        $ gcloud alpha scc manage billing-metadata describe \
            --parent=organizations/123

    Or you can specify the parent for projects:

        $ gcloud alpha scc manage billing-metadata describe \
            --parent=projects/123
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha scc manage billing-metadata describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the billing metadata. |
| `gcloud alpha scc manage billing-metadata describe` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the billing metadata. |
| `gcloud alpha scc manage billing-metadata describe` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the billing metadata. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/manage/billing-metadata/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
