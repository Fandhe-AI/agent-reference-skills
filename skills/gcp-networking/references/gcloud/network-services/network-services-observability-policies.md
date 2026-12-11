---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/observability-policies
---

# gcloud network-services observability-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha network-services observability-policies delete

```text
NAME
    gcloud alpha network-services observability-policies delete - delete
        observability policy

SYNOPSIS
    gcloud alpha network-services observability-policies delete
        (OBSERVABILITY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha network-services observability-policies delete OBSERVABILITY_POLICY_ID \
    --location=LOCATION
```

### gcloud alpha network-services observability-policies describe

```text
NAME
    gcloud alpha network-services observability-policies describe - describe an
        observability policy

SYNOPSIS
    gcloud alpha network-services observability-policies describe
        (OBSERVABILITY_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Show details about an observability policy named 'my-observability-policy'.

        $ gcloud alpha network-services observability-policies describe \
            my-observability-policy --location=global
```

### gcloud alpha network-services observability-policies export

```text
NAME
    gcloud alpha network-services observability-policies export - export
        observability policy

SYNOPSIS
    gcloud alpha network-services observability-policies export
        (OBSERVABILITY_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha network-services observability-policies export OBSERVABILITY_POLICY_ID \
    --location=LOCATION
```

### gcloud alpha network-services observability-policies import

```text
NAME
    gcloud alpha network-services observability-policies import - import
        observability policy

SYNOPSIS
    gcloud alpha network-services observability-policies import
        (OBSERVABILITY_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha network-services observability-policies import OBSERVABILITY_POLICY_ID \
    --location=LOCATION
```

### gcloud alpha network-services observability-policies list

```text
NAME
    gcloud alpha network-services observability-policies list - list
        observability policies

SYNOPSIS
    gcloud alpha network-services observability-policies list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud alpha network-services observability-policies list \
    --location=LOCATION
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha network-services observability-policies delete` | `OBSERVABILITY_POLICY` | POSITIONAL ARGUMENTS | ID of the observability policy or fully qualified identifier for the observability policy. |
| `gcloud alpha network-services observability-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services observability-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services observability-policies describe` | `OBSERVABILITY_POLICY` | POSITIONAL ARGUMENTS | ID of the observability policy or fully qualified identifier for the observability policy. |
| `gcloud alpha network-services observability-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services observability-policies export` | `OBSERVABILITY_POLICY` | POSITIONAL ARGUMENTS | ID of the observability policy or fully qualified identifier for the observability policy. |
| `gcloud alpha network-services observability-policies export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services observability-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud alpha network-services observability-policies import` | `OBSERVABILITY_POLICY` | POSITIONAL ARGUMENTS | ID of the observability policy or fully qualified identifier for the observability policy. |
| `gcloud alpha network-services observability-policies import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services observability-policies import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services observability-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud alpha network-services observability-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha network-services observability-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha network-services observability-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha network-services observability-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha network-services observability-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha network-services observability-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha network-services observability-policies delete` / `gcloud alpha network-services observability-policies export` / `gcloud alpha network-services observability-policies import` / `gcloud alpha network-services observability-policies list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud alpha network-services observability-policies delete` / `gcloud alpha network-services observability-policies export` / `gcloud alpha network-services observability-policies import`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/observability-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
