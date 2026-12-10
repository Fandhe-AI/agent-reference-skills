---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/logs
---

# gcloud run services logs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run services logs read

```text
NAME
    gcloud run services logs read - read logs for a Cloud Run service

SYNOPSIS
    gcloud run services logs read SERVICE [--freshness=FRESHNESS; default="1d"]
        [--log-filter=LOG_FILTER] [--order=ORDER; default="desc"]
        [--region=REGION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud run services logs read reads log entries. Log entries matching
    --log-filter are returned according to the specified --order. If the log
    entries come from multiple logs, then entries from different logs might be
    intermingled in the results.

EXAMPLES
    To read log entries from for a Cloud Run Service, run:

        $ gcloud run services logs read my-service

    To read log entries with severity ERROR or higher, run:

        $ gcloud run services logs read my-service \
            --log-filter="severity>=ERROR"

    To read log entries written in a specific time window, run:

        $ gcloud run services logs read my-service \
            --log-filter='timestamp<="2015-05-31T23:59:59Z" AND
         timestamp>="2015-05-31T00:00:00Z"'

    To read up to 10 log entries in your service payloads that include the word
    SearchText and format the output in JSON format, run:

        $ gcloud run services logs read my-service \
            --log-filter="textPayload:SearchText" --limit=10 --format=json

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters

POSITIONAL ARGUMENTS
     SERVICE
        Name for a Cloud Run service.

FLAGS
     --freshness=FRESHNESS; default="1d"
        Return entries that are not older than this value. Works only with DESC
        ordering and filters without a timestamp. See $ gcloud topic datetimes
        for information on duration formats.

     --log-filter=LOG_FILTER
        Filter expression that specifies the log entries to return. Detailed
        information about filters can be found at:
        https://cloud.google.com/logging/docs/view/logging-query-language

     --order=ORDER; default="desc"
        Ordering of returned log entries based on timestamp field. ORDER must
        be one of: desc, asc.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

LIST COMMAND FLAGS
     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha run services logs read

        $ gcloud beta run services logs read
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud run services logs read my-service \
    --log-filter='timestamp<="2015-05-31T23:59:59Z" AND timestamp>="2015-05-31T00:00:00Z"'
```

### gcloud beta run services logs read

```text
NAME
    gcloud beta run services logs read - read logs for a Cloud Run service

SYNOPSIS
    gcloud beta run services logs read SERVICE
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run services logs tail

```text
NAME
    gcloud beta run services logs tail - tail logs for a Cloud Run service

SYNOPSIS
    gcloud beta run services logs tail SERVICE [--log-filter=LOG_FILTER]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To tail log entries for a Cloud Run Service, run:

        $ gcloud beta run services logs tail my-service

    To tail log entries with severity ERROR or higher, run:

        $ gcloud beta run services logs tail my-service \
            --log-filter="severity>=ERROR"

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/advanced_filters
```

### gcloud alpha run services logs read

```text
NAME
    gcloud alpha run services logs read - read logs for a Cloud Run service

SYNOPSIS
    gcloud alpha run services logs read SERVICE
        [--freshness=FRESHNESS; default="1d"] [--log-filter=LOG_FILTER]
        [--order=ORDER; default="desc"] [--region=REGION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run services logs tail

```text
NAME
    gcloud alpha run services logs tail - tail logs for a Cloud Run service

SYNOPSIS
    gcloud alpha run services logs tail SERVICE [--log-filter=LOG_FILTER]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run services logs read` | `SERVICE` | POSITIONAL ARGUMENTS | Name for a Cloud Run service. |
| `gcloud run services logs read` | `--freshness=FRESHNESS` | FLAGS | Return entries that are not older than this value. Default: "1d". |
| `gcloud run services logs read` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud run services logs read` | `--order=ORDER` | FLAGS | Ordering of returned log entries based on timestamp field. Default: "desc". |
| `gcloud run services logs read` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run services logs read` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta run services logs tail` | `SERVICE` | POSITIONAL ARGUMENTS | Name for a Cloud Run service. |
| `gcloud beta run services logs tail` | `--log-filter=LOG_FILTER` | FLAGS | Filter expression that specifies the log entries to return. |
| `gcloud beta run services logs tail` | `--region=REGION` | FLAGS | Region in which the resource can be found. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/logs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
