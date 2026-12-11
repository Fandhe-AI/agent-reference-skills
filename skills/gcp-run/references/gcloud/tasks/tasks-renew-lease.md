---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/tasks/renew-lease
---

# gcloud tasks renew-lease

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha tasks renew-lease

```text
NAME
    gcloud alpha tasks renew-lease - renew the lease on a task in a pull queue

SYNOPSIS
    gcloud alpha tasks renew-lease TASK --lease-duration=LEASE_DURATION
        --schedule-time=SCHEDULE_TIME [--location=LOCATION] [--queue=QUEUE]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha tasks renew-lease TASK_ID \
    --lease-duration=1 \
    --schedule-time=SCHEDULE_TIME \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha tasks renew-lease` | `TASK` | POSITIONAL ARGUMENTS | The task to renew the lease of. |
| `gcloud alpha tasks renew-lease` | `--lease-duration=LEASE_DURATION` | REQUIRED FLAGS | The number of seconds for the desired new lease duration, starting from now. |
| `gcloud alpha tasks renew-lease` | `--schedule-time=SCHEDULE_TIME` | REQUIRED FLAGS | The task's current schedule time. |
| `gcloud alpha tasks renew-lease` | `--location=LOCATION` | OPTIONAL FLAGS | The location where we want to manage the queue or task. |
| `gcloud alpha tasks renew-lease` | `--queue=QUEUE` | OPTIONAL FLAGS | The queue the task belongs to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha tasks renew-lease` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha tasks renew-lease`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/tasks/renew-lease (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
