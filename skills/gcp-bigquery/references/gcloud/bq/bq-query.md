---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/query
---

# gcloud bq query

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha bq query

```text
NAME
    gcloud alpha bq query - execute a BigQuery SQL query

SYNOPSIS
    gcloud alpha bq query [SQL_QUERY] [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--job-creation-mode=JOB_CREATION_MODE] [--job-id=JOB_ID]
        [--location=LOCATION] [--[no-]use-cache] [--[no-]use-legacy-sql]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To execute a simple query:

        $ gcloud alpha bq query 'SELECT 1'

    To execute a query passed through stdin:

        $ echo 'SELECT 1' | gcloud alpha bq query

    To run a query asynchronously with a custom job ID:

        $ gcloud alpha bq query 'SELECT 1' --async --job-id=my-job-id
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha bq query` | `[SQL_QUERY]` | POSITIONAL ARGUMENTS | SQL query to execute. (When it is omitted, the help says: "If not specified, query will be read from stdin.") |
| `gcloud alpha bq query` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq query` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq query` | `--job-creation-mode=JOB_CREATION_MODE` | FLAGS | Specifies whether a job should be created. |
| `gcloud alpha bq query` | `--job-id=JOB_ID` | FLAGS | A unique job ID to use for the query job. |
| `gcloud alpha bq query` | `--location=LOCATION` | FLAGS | The geographic location where the query should run. |
| `gcloud alpha bq query` | `--[no-]use-cache` | FLAGS | Whether to look for the result in the query cache. |
| `gcloud alpha bq query` | `--[no-]use-legacy-sql` | FLAGS | Whether to use BigQuery's legacy SQL dialect for this query. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/query (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
