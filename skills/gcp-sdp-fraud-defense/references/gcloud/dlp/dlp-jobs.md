---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/jobs
---

# gcloud dlp jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dlp jobs cancel

```text
NAME
    gcloud alpha dlp jobs cancel - start the asynchronous cancellation of a
        Cloud DLP job

SYNOPSIS
    gcloud alpha dlp jobs cancel JOB [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dlp jobs cancel JOB_ID \
    --project=PROJECT_ID
```

### gcloud alpha dlp jobs delete

```text
NAME
    gcloud alpha dlp jobs delete - delete a Cloud DLP job

SYNOPSIS
    gcloud alpha dlp jobs delete JOB [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dlp jobs delete JOB_ID \
    --project=PROJECT_ID
```

### gcloud alpha dlp jobs describe

```text
NAME
    gcloud alpha dlp jobs describe - get the latest status of a Cloud DLP job

SYNOPSIS
    gcloud alpha dlp jobs describe JOB [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dlp jobs describe JOB_ID \
    --project=PROJECT_ID
```

### gcloud alpha dlp jobs list

```text
NAME
    gcloud alpha dlp jobs list - list Cloud DLP jobs

SYNOPSIS
    gcloud alpha dlp jobs list [--endpoint-mode=ENDPOINT_MODE]
        [--job-type=JOB_TYPE; default="inspect"] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dlp jobs list \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dlp jobs cancel` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud alpha dlp jobs delete` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud alpha dlp jobs describe` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud alpha dlp jobs list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha dlp jobs list` | `--job-type=JOB_TYPE` | FLAGS | The type of Cloud DLP jobs to list. Default: "inspect". |
| `gcloud alpha dlp jobs list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha dlp jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha dlp jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha dlp jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha dlp jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha dlp jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha dlp jobs cancel` / `gcloud alpha dlp jobs delete` / `gcloud alpha dlp jobs describe` / `gcloud alpha dlp jobs list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha dlp jobs cancel` / `gcloud alpha dlp jobs delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
