---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/instances/logs
---

# gcloud run instances logs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta run instances logs read

```text
NAME
    gcloud beta run instances logs read - read logs for a Cloud Run instance

SYNOPSIS
    gcloud beta run instances logs read INSTANCE
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To read log entries from for a Cloud Run instance, run:

        $ gcloud beta run instances logs read my-instance

    To read log entries with severity ERROR or higher, run:

        $ gcloud beta run instances logs read my-instance \
            --log-filter="severity>=ERROR"

    To read log entries written in a specific time window, run:

        $ gcloud beta run instances logs read my-instance \
            --log-filter='timestamp<="2015-05-31T23:59:59Z" AND
         timestamp>="2015-05-31T00:00:00Z"'

    To read up to 10 log entries in your instance payloads that include the
    word SearchText and format the output in JSON format, run:

        $ gcloud beta run instances logs read my-instance \
            --log-filter="textPayload:SearchText" --limit=10 --format=json

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

### gcloud alpha run instances logs read

```text
NAME
    gcloud alpha run instances logs read - read logs for a Cloud Run instance

SYNOPSIS
    gcloud alpha run instances logs read INSTANCE
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run instances logs tail

```text
NAME
    gcloud alpha run instances logs tail - tail logs for a Cloud Run instance

SYNOPSIS
    gcloud alpha run instances logs tail INSTANCE [--container=CONTAINER]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To tail log entries for a Cloud Run instance, run:

        $ gcloud alpha run instances logs tail my-instance
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta run instances logs read` | `INSTANCE` | POSITIONAL ARGUMENTS | Name for a Cloud Run instance. |
| `gcloud beta run instances logs read` | `--freshness=FRESHNESS` | FLAGS | Return entries that are not older than this value. Default: "1d". |
| `gcloud beta run instances logs read` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud beta run instances logs read` | `--order=ORDER` | FLAGS | Ordering of returned log entries based on timestamp field. Default: "desc". |
| `gcloud beta run instances logs read` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud beta run instances logs read` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha run instances logs tail` | `INSTANCE` | POSITIONAL ARGUMENTS | Name for a Cloud Run instance. |
| `gcloud alpha run instances logs tail` | `--container=CONTAINER` | FLAGS | Name of a specific container to SSH into. |
| `gcloud alpha run instances logs tail` | `--region=REGION` | FLAGS | Region in which the resource can be found. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/instances/logs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
