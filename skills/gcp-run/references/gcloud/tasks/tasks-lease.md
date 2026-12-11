---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/tasks/lease
---

# gcloud tasks lease

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha tasks lease

```text
NAME
    gcloud alpha tasks lease - leases a list of tasks and displays them

SYNOPSIS
    gcloud alpha tasks lease --lease-duration=LEASE_DURATION --queue=QUEUE
        [--location=LOCATION] [--oldest-tag | --tag=TAG] [--filter=EXPRESSION]
        [--limit=LIMIT; default=1000] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha tasks lease \
    --lease-duration=1 \
    --queue=QUEUE \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha tasks lease` | `--lease-duration=LEASE_DURATION` | REQUIRED FLAGS | The number of seconds for the desired new lease duration for all tasks leased, starting from now. |
| `gcloud alpha tasks lease` | `--queue=QUEUE` | REQUIRED FLAGS | The queue the tasks belong to. |
| `gcloud alpha tasks lease` | `--location=LOCATION` | FLAGS | The location where we want to manage the queue or task. |
| `gcloud alpha tasks lease` | `--oldest-tag` | FLAGS | Only lease tasks which have the same tag as the task with the oldest schedule time. |
| `gcloud alpha tasks lease` | `--tag=TAG` | FLAGS | A tag to filter each task to be leased. |
| `gcloud alpha tasks lease` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha tasks lease` | `--limit=LIMIT` | LIST COMMAND FLAGS | The maximum number of tasks to lease. Default: 1000. |
| `gcloud alpha tasks lease` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha tasks lease` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha tasks lease` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha tasks lease`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/tasks/lease (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
