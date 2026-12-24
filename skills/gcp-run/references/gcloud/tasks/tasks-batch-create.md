---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/batch-create
---

# gcloud tasks batch-create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud tasks batch-create

Adapted (not in the official docs): in this help text, the `batch-create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks batch-create - create multiple tasks from a file in a single
        batch operation

SYNOPSIS
    gcloud tasks batch-create --queue=QUEUE --tasks-from-file=TASKS_FROM_FILE
        [--dry-run] [--failed-tasks-file=FAILED_TASKS_FILE]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create multiple tasks from a file in a single batch operation.

EXAMPLES
    To create multiple tasks from a JSON or YAML file:

        $ gcloud tasks batch-create --queue=my-queue \
          --tasks-from-file=tasks.yaml \
          --project=PROJECT_ID

REQUIRED FLAGS
     --queue=QUEUE
        The queue the tasks belong to.

     --tasks-from-file=TASKS_FROM_FILE
        Path to a JSON or YAML file containing a list of tasks to create, or -
        to read from stdin.

OPTIONAL FLAGS
     --dry-run
        If set to true, validates the task specifications without creating the
        tasks.

     --failed-tasks-file=FAILED_TASKS_FILE
        Optional path to a file where a JSON record of failed tasks will be
        written.

     --location=LOCATION
        The location where we want to manage the queue or task. If not
        specified, uses the location of the current project's App Engine app if
        there is an associated app.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks batch-create

        $ gcloud beta tasks batch-create
```

### gcloud beta tasks batch-create

```text
NAME
    gcloud beta tasks batch-create - create multiple tasks from a file in a
        single batch operation

SYNOPSIS
    gcloud beta tasks batch-create --queue=QUEUE
        --tasks-from-file=TASKS_FROM_FILE [--dry-run]
        [--failed-tasks-file=FAILED_TASKS_FILE] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks batch-create

```text
NAME
    gcloud alpha tasks batch-create - create multiple tasks from a file in a
        single batch operation

SYNOPSIS
    gcloud alpha tasks batch-create --queue=QUEUE
        --tasks-from-file=TASKS_FROM_FILE [--dry-run]
        [--failed-tasks-file=FAILED_TASKS_FILE] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud tasks batch-create` | `--queue=QUEUE` | REQUIRED FLAGS | The queue the tasks belong to. |
| `gcloud tasks batch-create` | `--tasks-from-file=TASKS_FROM_FILE` | REQUIRED FLAGS | Path to a JSON or YAML file containing a list of tasks to create, or - to read from stdin. |
| `gcloud tasks batch-create` | `--dry-run` | OPTIONAL FLAGS | If set to true, validates the task specifications without creating the tasks. |
| `gcloud tasks batch-create` | `--failed-tasks-file=FAILED_TASKS_FILE` | OPTIONAL FLAGS | Optional path to a file where a JSON record of failed tasks will be written. |
| `gcloud tasks batch-create` | `--location=LOCATION` | OPTIONAL FLAGS | The location where we want to manage the queue or task. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `batch-create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/batch-create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
