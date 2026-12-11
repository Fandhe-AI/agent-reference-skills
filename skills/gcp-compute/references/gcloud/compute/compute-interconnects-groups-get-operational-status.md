---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/groups/get-operational-status
---

# gcloud compute interconnects groups get-operational-status

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects groups get-operational-status

```text
NAME
    gcloud compute interconnects groups get-operational-status - get the
        operational status of a Compute Engine interconnect group

SYNOPSIS
    gcloud compute interconnects groups get-operational-status NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects groups get-operational-status is used to get
    the operational status of an interconnect group.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To get the operational status of interconnect group
    example-interconnect-group, run:

        $ gcloud compute interconnects groups get-operational-status \
            example-interconnect-group

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect group to get operational status.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects groups get-operational-status

        $ gcloud beta compute interconnects groups get-operational-status
```

### gcloud beta compute interconnects groups get-operational-status

```text
NAME
    gcloud beta compute interconnects groups get-operational-status - get the
        operational status of a Compute Engine interconnect group

SYNOPSIS
    gcloud beta compute interconnects groups get-operational-status NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects groups get-operational-status

```text
NAME
    gcloud alpha compute interconnects groups get-operational-status - get the
        operational status of a Compute Engine interconnect group

SYNOPSIS
    gcloud alpha compute interconnects groups get-operational-status NAME
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects groups get-operational-status` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect group to get operational status. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/groups/get-operational-status (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
