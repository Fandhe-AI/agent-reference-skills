---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataflow/logs
---

# gcloud dataflow logs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta dataflow logs list

```text
NAME
    gcloud beta dataflow logs list - retrieve the job logs for a specific job

SYNOPSIS
    gcloud beta dataflow logs list JOB_ID [--after=AFTER] [--before=BEFORE]
        [--importance=IMPORTANCE; default="warning"] [--region=REGION_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Retrieve only error logs:

        $ gcloud beta dataflow logs list --importance=error

    Retrieve all logs after some date:

        $ gcloud beta dataflow logs list --after="2016-08-12 00:00:00"

    Retrieve logs from this year:

        $ gcloud beta dataflow logs list --after=2018-01-01

    Retrieve logs more than a week old:

        $ gcloud beta dataflow logs list --before=-P1W
```

### gcloud alpha dataflow logs list

```text
NAME
    gcloud alpha dataflow logs list - retrieve the job logs for a specific job

SYNOPSIS
    gcloud alpha dataflow logs list JOB_ID [--after=AFTER] [--before=BEFORE]
        [--importance=IMPORTANCE; default="warning"] [--region=REGION_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta dataflow logs list` | `JOB_ID` | POSITIONAL ARGUMENTS | Job ID to operate on. |
| `gcloud beta dataflow logs list` | `--after=AFTER` | FLAGS | Only display messages logged after the given time. |
| `gcloud beta dataflow logs list` | `--before=BEFORE` | FLAGS | Only display messages logged before the given time. |
| `gcloud beta dataflow logs list` | `--importance=IMPORTANCE` | FLAGS | Minimum importance a message must have to be displayed. Default: "warning". |
| `gcloud beta dataflow logs list` | `--region=REGION_ID` | FLAGS | Region ID of the job's regional endpoint. |
| `gcloud beta dataflow logs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta dataflow logs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Incomplete example: the `gcloud beta dataflow logs list` examples omit the `JOB_ID` positional argument, which the SYNOPSIS requires (gcloud 593.0.0: "argument JOB_ID: Must be specified."). Add the ID of the job before the flags.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataflow/logs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
