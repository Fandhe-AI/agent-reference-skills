---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/delete
---

# gcloud tasks delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud tasks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks delete - delete a task or multiple tasks from a queue

SYNOPSIS
    gcloud tasks delete [TASK ...] [--failed-tasks-file=FAILED_TASKS_FILE]
        [--location=LOCATION] [--queue=QUEUE]
        [--tasks-from-file=TASKS_FROM_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a task or multiple tasks from a queue.

EXAMPLES
    To delete a task:

        $ gcloud tasks delete --queue=my-queue my-task \
            --project=PROJECT_ID

    To delete multiple tasks:

        $ gcloud tasks delete --queue=my-queue task1 task2 task3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [TASK ...]
        The task to delete.

FLAGS
     --failed-tasks-file=FAILED_TASKS_FILE
        Path to a file to output JSON details of tasks that failed or were
        skipped during batch deletion.

     --location=LOCATION
        The location where we want to manage the queue or task. If not
        specified, uses the location of the current project's App Engine app if
        there is an associated app.

     --queue=QUEUE
        The queue the task belongs to.

     --tasks-from-file=TASKS_FROM_FILE
        Path to a file containing task IDs/names to delete, one per line or in
        JSON/YAML format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks delete

        $ gcloud beta tasks delete
```

### gcloud beta tasks delete

```text
NAME
    gcloud beta tasks delete - delete a task or multiple tasks from a queue

SYNOPSIS
    gcloud beta tasks delete [TASK ...] [--failed-tasks-file=FAILED_TASKS_FILE]
        [--location=LOCATION] [--queue=QUEUE]
        [--tasks-from-file=TASKS_FROM_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks delete

```text
NAME
    gcloud alpha tasks delete - delete a task or multiple tasks from a queue

SYNOPSIS
    gcloud alpha tasks delete [TASK ...]
        [--failed-tasks-file=FAILED_TASKS_FILE] [--location=LOCATION]
        [--queue=QUEUE] [--tasks-from-file=TASKS_FROM_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud tasks delete` | `[TASK ...]` | POSITIONAL ARGUMENTS | The task to delete. |
| `gcloud tasks delete` | `--failed-tasks-file=FAILED_TASKS_FILE` | FLAGS | Path to a file to output JSON details of tasks that failed or were skipped during batch deletion. |
| `gcloud tasks delete` | `--location=LOCATION` | FLAGS | The location where we want to manage the queue or task. |
| `gcloud tasks delete` | `--queue=QUEUE` | FLAGS | The queue the task belongs to. |
| `gcloud tasks delete` | `--tasks-from-file=TASKS_FROM_FILE` | FLAGS | Path to a file containing task IDs/names to delete, one per line or in JSON/YAML format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
