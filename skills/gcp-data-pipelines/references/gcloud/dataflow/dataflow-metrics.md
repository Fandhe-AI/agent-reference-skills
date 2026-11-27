---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataflow/metrics
---

# gcloud dataflow metrics

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta dataflow metrics list

```text
NAME
    gcloud beta dataflow metrics list - retrieves the metrics from a specific
        job

SYNOPSIS
    gcloud beta dataflow metrics list JOB_ID [--changed-after=CHANGED_AFTER]
        [--hide-committed] [--region=REGION_ID]
        [--source=SOURCE; default="all"] [--tentative] [--transform=TRANSFORM]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Filter metrics with the given name:

        $ gcloud beta dataflow metrics list JOB --filter="name=ElementCount"

    Filter child metrics with matching transforms:

        $ gcloud beta dataflow metrics list JOB --transform=WordCount

    Filter child output metrics:

        $ gcloud beta dataflow metrics list JOB \
            --transform=WordCount/Write.*out

    Filter all output metrics:

        $ gcloud beta dataflow metrics list JOB --transform=.*out

    Filter all custom-defined user metrics

        $ gcloud beta dataflow metrics list JOB --source=user

    Filter metrics with a scalar value greater than a threshold.

        $ gcloud beta dataflow metrics list JOB --filter="scalar > 50"

    List metrics that have changed in the last 2 weeks:

        $ gcloud beta dataflow metrics list JOB --changed-after=-P2W
```

### gcloud alpha dataflow metrics list

```text
NAME
    gcloud alpha dataflow metrics list - retrieves the metrics from a specific
        job

SYNOPSIS
    gcloud alpha dataflow metrics list JOB_ID [--changed-after=CHANGED_AFTER]
        [--hide-committed] [--region=REGION_ID]
        [--source=SOURCE; default="all"] [--tentative] [--transform=TRANSFORM]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta dataflow metrics list` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud beta dataflow metrics list` | `--changed-after=CHANGED_AFTER` | FLAGS | Only display metrics that have changed after the given time. |
| `gcloud beta dataflow metrics list` | `--hide-committed` | FLAGS | If true, hide committed values. |
| `gcloud beta dataflow metrics list` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud beta dataflow metrics list` | `--source=SOURCE` | FLAGS | Set the metrics source. Default: "all". |
| `gcloud beta dataflow metrics list` | `--tentative` | FLAGS | If true, display tentative values. |
| `gcloud beta dataflow metrics list` | `--transform=TRANSFORM` | FLAGS | Filters only the metrics that prefix match the given regex. |
| `gcloud beta dataflow metrics list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta dataflow metrics list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataflow/metrics (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
