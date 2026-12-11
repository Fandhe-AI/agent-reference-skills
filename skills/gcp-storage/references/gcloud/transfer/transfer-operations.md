---
source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/operations
---

# gcloud transfer operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud transfer operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer operations cancel - cancel a transfer operation

SYNOPSIS
    gcloud transfer operations cancel NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a transfer operation.

EXAMPLES
    To cancel an operation, run:

        $ gcloud transfer operations cancel OPERATION-NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the transfer operation you want to cancel.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations cancel
```

### gcloud transfer operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer operations describe - get configuration and latest transfer
        operation details

SYNOPSIS
    gcloud transfer operations describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details about a specific transfer operation.

EXAMPLES
    To describe an operation, run:

        $ gcloud transfer operations describe OPERATION-NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the operation you want to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations describe
```

### gcloud transfer operations list

```text
NAME
    gcloud transfer operations list - list Transfer Service transfer operations

SYNOPSIS
    gcloud transfer operations list [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=256] [--job-names=[JOB_NAMES,...]]
        [--operation-names=[OPERATION_NAMES,...]]
        [--operation-statuses=[OPERATION_STATUSES,...]] [--expand-table]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Transfer Service transfer operations to view their progress details at
    a glance.

EXAMPLES
    To list all transfer operations in your current project, run:

        $ gcloud transfer operations list

    To list all failed operations in your project, run:

        $ gcloud transfer operations list --operation-statuses=failed

    To list operations 'foo' and 'bar', run:

        $ gcloud transfer operations list --operation-names=foo,bar

    To list all operations in your current project as JSON, which provides all
    fields and formatting available in the API, run:

        $ gcloud transfer operations list --format=json

FLAGS
     --limit=LIMIT
        Return the first items from the API up to this limit.

     --page-size=PAGE_SIZE; default=256
        Retrieve batches of this many items from the API.

     --job-names=[JOB_NAMES,...]
        The names of the jobs whose operations you want to list. Separate
        multiple job names with commas (e.g., --job-names=foo,bar). If not
        specified, operations for all jobs are listed.

     --operation-names=[OPERATION_NAMES,...]
        The names of operations you want to list. Separate multiple operation
        names with commas (e.g., --operation-names-name=foo,bar). If not
        specified, all operations are listed.

     --operation-statuses=[OPERATION_STATUSES,...]
        List only transfer operations with the statuses you specify. Options
        include 'in_progress', 'paused', 'success','failed', 'aborted'.
        Separate multiple statuses with commas (e.g.,
        --operation-statuses=failed,aborted).

     --expand-table
        Include additional table columns (operation name, start time, status,
        data copied, status, has errors, job name) in command output. Tip:
        increase the size of your terminal before running the command.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations list
```

### gcloud transfer operations monitor

Adapted (not in the official docs): in this help text, the `monitor` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer operations monitor - track progress in real time for a
        transfer operation

SYNOPSIS
    gcloud transfer operations monitor NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Track progress in real time for a transfer operation.

EXAMPLES
    To monitor an operation, run:

        $ gcloud transfer operations monitor OPERATION-NAME \
            --project=PROJECT_ID

    If you're looking for specific error details, use the "operations describe"
    command:

        $ gcloud transfer operations describe OPERATION-NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the operation you want to monitor.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations monitor
```

### gcloud transfer operations pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer operations pause - pause a currently running transfer
        operation

SYNOPSIS
    gcloud transfer operations pause NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Pause a currently running transfer operation.

EXAMPLES
    To pause an operation, run:

        $ gcloud transfer operations pause OPERATION-NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the paused transfer operation you want to cancel.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations pause
```

### gcloud transfer operations resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer operations resume - resume a currently paused transfer
        operation

SYNOPSIS
    gcloud transfer operations resume NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume a currently paused transfer operation.

EXAMPLES
    To resume an operation, run:

        $ gcloud transfer operations resume OPERATION-NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the paused transfer operation you want to resume.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer operations resume
```

### gcloud alpha transfer operations cancel

```text
NAME
    gcloud alpha transfer operations cancel - cancel a transfer operation

SYNOPSIS
    gcloud alpha transfer operations cancel NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha transfer operations describe

```text
NAME
    gcloud alpha transfer operations describe - get configuration and latest
        transfer operation details

SYNOPSIS
    gcloud alpha transfer operations describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha transfer operations list

```text
NAME
    gcloud alpha transfer operations list - list Transfer Service transfer
        operations

SYNOPSIS
    gcloud alpha transfer operations list [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=256] [--job-names=[JOB_NAMES,...]]
        [--operation-names=[OPERATION_NAMES,...]]
        [--operation-statuses=[OPERATION_STATUSES,...]] [--expand-table]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha transfer operations monitor

```text
NAME
    gcloud alpha transfer operations monitor - track progress in real time for
        a transfer operation

SYNOPSIS
    gcloud alpha transfer operations monitor NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha transfer operations pause

```text
NAME
    gcloud alpha transfer operations pause - pause a currently running transfer
        operation

SYNOPSIS
    gcloud alpha transfer operations pause NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha transfer operations resume

```text
NAME
    gcloud alpha transfer operations resume - resume a currently paused
        transfer operation

SYNOPSIS
    gcloud alpha transfer operations resume NAME [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud transfer operations cancel` | `NAME` | POSITIONAL ARGUMENTS | The name of the transfer operation you want to cancel. |
| `gcloud transfer operations describe` | `NAME` | POSITIONAL ARGUMENTS | The name of the operation you want to describe. |
| `gcloud transfer operations list` | `--limit=LIMIT` | FLAGS | Return the first items from the API up to this limit. |
| `gcloud transfer operations list` | `--page-size=PAGE_SIZE` | FLAGS | Retrieve batches of this many items from the API. Default: 256. |
| `gcloud transfer operations list` | `--job-names=[JOB_NAMES,...]` | FLAGS | The names of the jobs whose operations you want to list. |
| `gcloud transfer operations list` | `--operation-names=[OPERATION_NAMES,...]` | FLAGS | The names of operations you want to list. |
| `gcloud transfer operations list` | `--operation-statuses=[OPERATION_STATUSES,...]` | FLAGS | List only transfer operations with the statuses you specify. |
| `gcloud transfer operations list` | `--expand-table` | FLAGS | Include additional table columns (operation name, start time, status, data copied, status, has errors, job name) in command output. |
| `gcloud transfer operations monitor` | `NAME` | POSITIONAL ARGUMENTS | The name of the operation you want to monitor. |
| `gcloud transfer operations pause` | `NAME` | POSITIONAL ARGUMENTS | The name of the paused transfer operation you want to cancel. |
| `gcloud transfer operations resume` | `NAME` | POSITIONAL ARGUMENTS | The name of the paused transfer operation you want to resume. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `monitor` / `pause` / `resume` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (the help text above is verbatim): the `--operation-names` description of `list` gives the example "--operation-names-name=foo,bar", but there is no `--operation-names-name` flag (gcloud 593.0.0: "unrecognized arguments: --operation-names-name=foo,bar (did you mean '--operation-names'?)"); use `--operation-names=foo,bar`, as in the EXAMPLES.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
