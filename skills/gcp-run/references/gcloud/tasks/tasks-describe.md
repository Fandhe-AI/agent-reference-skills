---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/describe
---

# gcloud tasks describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud tasks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks describe - show details about a task

SYNOPSIS
    gcloud tasks describe TASK [--location=LOCATION] [--queue=QUEUE]
        [--response-view=RESPONSE_VIEW; default="basic"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a task.

EXAMPLES
    To describe a task:

        $ gcloud tasks describe --queue=my-queue my-task \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TASK
        The task to describe.

FLAGS
     --location=LOCATION
        The location where we want to manage the queue or task. If not
        specified, uses the location of the current project's App Engine app if
        there is an associated app.

     --queue=QUEUE
        The queue the task belongs to.

     --response-view=RESPONSE_VIEW; default="basic"
        Task response view. RESPONSE_VIEW must be one of: basic, full,
        view-unspecified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks describe

        $ gcloud beta tasks describe
```

### gcloud beta tasks describe

```text
NAME
    gcloud beta tasks describe - show details about a task

SYNOPSIS
    gcloud beta tasks describe TASK [--location=LOCATION] [--queue=QUEUE]
        [--response-view=RESPONSE_VIEW; default="basic"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks describe

```text
NAME
    gcloud alpha tasks describe - show details about a task

SYNOPSIS
    gcloud alpha tasks describe TASK [--location=LOCATION] [--queue=QUEUE]
        [--response-view=RESPONSE_VIEW; default="basic"] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud tasks describe` | `TASK` | POSITIONAL ARGUMENTS | The task to describe. |
| `gcloud tasks describe` | `--location=LOCATION` | FLAGS | The location where we want to manage the queue or task. |
| `gcloud tasks describe` | `--queue=QUEUE` | FLAGS | The queue the task belongs to. |
| `gcloud tasks describe` | `--response-view=RESPONSE_VIEW` | FLAGS | Task response view. Default: "basic". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
