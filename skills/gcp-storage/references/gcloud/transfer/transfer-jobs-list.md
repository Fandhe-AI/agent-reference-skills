---
source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/jobs/list
---

# gcloud transfer jobs list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud transfer jobs list

```text
NAME
    gcloud transfer jobs list - list Transfer Service transfer jobs

SYNOPSIS
    gcloud transfer jobs list [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=256] [--job-names=[JOB_NAMES,...]]
        [--job-statuses=[JOB_STATUSES,...]] [--expand-table]
        [--job-type=JOB_TYPE; default="transfer"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Transfer Service transfer jobs in a given project to show their
    configurations and latest operations.

EXAMPLES
    To list all jobs in your current project, run:

        $ gcloud transfer jobs list

    To list all disabled jobs in your project, run:

        $ gcloud transfer jobs list --job-statuses=disabled

    To list jobs 'foo' and 'bar', run:

        $ gcloud transfer jobs list --job-names=foo,bar

    To list all information about all jobs formatted as JSON, run:

        $ gcloud transfer jobs list --format=json

    To list all information about jobs 'foo' and 'bar' formatted as YAML, run:

        $ gcloud transfer jobs list --job-names=foo,bar --format=YAML

FLAGS
     --limit=LIMIT
        Return the first items from the API up to this limit.

     --page-size=PAGE_SIZE; default=256
        Retrieve batches of this many items from the API.

     --job-names=[JOB_NAMES,...]
        The names of the jobs you want to list. Separate multiple job names
        with commas (e.g., --job-names=foo,bar). If not specified, all jobs
        will be listed.

     --job-statuses=[JOB_STATUSES,...]
        List only jobs with the statuses you specify. Options include
        'enabled', 'disabled', 'deleted' (case insensitive). Separate multiple
        statuses with commas (e.g., --job-statuses=enabled,deleted). If not
        specified, all jobs will be listed.

     --expand-table
        Include additional table columns (job name, source, destination,
        frequency, lastest operation name, job status) in command output. Tip:
        increase the size of your terminal before running the command.

     --job-type=JOB_TYPE; default="transfer"
        The type of the job you want to list. JOB_TYPE must be one of:
        transfer, replication.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer jobs list
```

### gcloud alpha transfer jobs list

```text
NAME
    gcloud alpha transfer jobs list - list Transfer Service transfer jobs

SYNOPSIS
    gcloud alpha transfer jobs list [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=256] [--job-names=[JOB_NAMES,...]]
        [--job-statuses=[JOB_STATUSES,...]] [--expand-table]
        [--job-type=JOB_TYPE; default="transfer"] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud transfer jobs list` | `--limit=LIMIT` | FLAGS | Return the first items from the API up to this limit. |
| `gcloud transfer jobs list` | `--page-size=PAGE_SIZE` | FLAGS | Retrieve batches of this many items from the API. Default: 256. |
| `gcloud transfer jobs list` | `--job-names=[JOB_NAMES,...]` | FLAGS | The names of the jobs you want to list. |
| `gcloud transfer jobs list` | `--job-statuses=[JOB_STATUSES,...]` | FLAGS | List only jobs with the statuses you specify. |
| `gcloud transfer jobs list` | `--expand-table` | FLAGS | Include additional table columns (job name, source, destination, frequency, lastest operation name, job status) in command output. |
| `gcloud transfer jobs list` | `--job-type=JOB_TYPE` | FLAGS | The type of the job you want to list. Default: "transfer". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/jobs/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
