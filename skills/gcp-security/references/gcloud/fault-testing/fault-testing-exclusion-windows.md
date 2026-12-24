---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/exclusion-windows
---

# gcloud fault-testing exclusion-windows

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha fault-testing exclusion-windows create

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows create` example adds the arguments that the SYNOPSIS requires (`EXCLUSION_WINDOW --location=LOCATION --duration=DURATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows create - create
        exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows create
        (EXCLUSION_WINDOW : --location=LOCATION) --duration=DURATION
        [--description=DESCRIPTION] [--tags=[TAGS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create the exclusionWindow, run:

        $ gcloud alpha fault-testing exclusion-windows create EXCLUSION_WINDOW --location=LOCATION --duration=DURATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows delete` example adds the arguments that the SYNOPSIS requires (`EXCLUSION_WINDOW --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows delete - delete
        exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows delete
        (EXCLUSION_WINDOW : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the exclusionWindow, run:

        $ gcloud alpha fault-testing exclusion-windows delete EXCLUSION_WINDOW --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows describe` example adds the arguments that the SYNOPSIS requires (`EXCLUSION_WINDOW --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows describe - describe
        exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows describe
        (EXCLUSION_WINDOW : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the exclusionWindow, run:

        $ gcloud alpha fault-testing exclusion-windows describe EXCLUSION_WINDOW --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows list - list exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all exclusionWindows, run:

        $ gcloud alpha fault-testing exclusion-windows list --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows start

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows start` example adds the arguments that the SYNOPSIS requires (`EXCLUSION_WINDOW --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows start - start exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows start
        (EXCLUSION_WINDOW : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To start all exclusionWindows, run:

        $ gcloud alpha fault-testing exclusion-windows start EXCLUSION_WINDOW --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows stop

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows stop` example adds the arguments that the SYNOPSIS requires (`EXCLUSION_WINDOW --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows stop - stop exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows stop
        (EXCLUSION_WINDOW : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop all exclusionWindows, run:

        $ gcloud alpha fault-testing exclusion-windows stop EXCLUSION_WINDOW --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing exclusion-windows update

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing exclusion-windows update` example adds the arguments that the SYNOPSIS requires and a field to change (`EXCLUSION_WINDOW --location=LOCATION --description=DESCRIPTION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing exclusion-windows update - update
        exclusionWindows

SYNOPSIS
    gcloud alpha fault-testing exclusion-windows update
        (EXCLUSION_WINDOW : --location=LOCATION) [--description=DESCRIPTION]
        [--duration=DURATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of the exclusionWindow, run:

        $ gcloud alpha fault-testing exclusion-windows update EXCLUSION_WINDOW --location=LOCATION --description=DESCRIPTION --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha fault-testing exclusion-windows create` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows create` | `--duration=DURATION` | REQUIRED FLAGS | The length of time the exclusion window remains active once started. |
| `gcloud alpha fault-testing exclusion-windows create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the exclusion window's purpose (for example, "Black Friday freeze"). |
| `gcloud alpha fault-testing exclusion-windows create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tag keys/values directly bound to this resource. |
| `gcloud alpha fault-testing exclusion-windows delete` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows describe` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha fault-testing exclusion-windows list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha fault-testing exclusion-windows list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha fault-testing exclusion-windows list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha fault-testing exclusion-windows list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha fault-testing exclusion-windows list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha fault-testing exclusion-windows start` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows stop` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows update` | `EXCLUSION_WINDOW` | POSITIONAL ARGUMENTS | ID of the exclusionWindow or fully qualified identifier for the exclusionWindow. |
| `gcloud alpha fault-testing exclusion-windows update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the exclusionWindow resource. |
| `gcloud alpha fault-testing exclusion-windows update` | `--description=DESCRIPTION` | FLAGS | Description of the exclusion window's purpose (for example, "Black Friday freeze"). |
| `gcloud alpha fault-testing exclusion-windows update` | `--duration=DURATION` | FLAGS | The length of time the exclusion window remains active once started. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows create` example in `gcloud alpha fault-testing exclusion-windows create --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION --duration=DURATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows delete` example in `gcloud alpha fault-testing exclusion-windows delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows describe` example in `gcloud alpha fault-testing exclusion-windows describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows list` example in `gcloud alpha fault-testing exclusion-windows list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows start` example in `gcloud alpha fault-testing exclusion-windows start --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows stop` example in `gcloud alpha fault-testing exclusion-windows stop --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing exclusion-windows update` example in `gcloud alpha fault-testing exclusion-windows update --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXCLUSION_WINDOW --location=LOCATION --description=DESCRIPTION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (update example): the `gcloud alpha fault-testing exclusion-windows update` example names no field to change; the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud alpha fault-testing exclusion-windows update` example in `gcloud help` ("To update the exclusionWindow, run:") does not match the arguments that the example now passes; this page writes "To update the description of the exclusionWindow, run:" (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/exclusion-windows (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
