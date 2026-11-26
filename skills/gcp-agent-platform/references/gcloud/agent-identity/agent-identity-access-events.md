---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events
---

# gcloud agent-identity access-events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha agent-identity access-events describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity access-events describe` example adds the arguments that the SYNOPSIS requires (`ACCESS_EVENT --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity access-events describe - describe accessEvents

SYNOPSIS
    gcloud alpha agent-identity access-events describe
        (ACCESS_EVENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the accessEvent, run:

        $ gcloud alpha agent-identity access-events describe ACCESS_EVENT --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity access-events list

```text
NAME
    gcloud alpha agent-identity access-events list - list accessEvents

SYNOPSIS
    gcloud alpha agent-identity access-events list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list access events for a workload, run:

        $ gcloud alpha agent-identity access-events list \
          --location=us-central1 --filter='workload_id="my-workload"' \
          --project="my-project"
```

## Options / Props

| Command | Argument | Help section | Group | Description |
| --- | --- | --- | --- | --- |
| `gcloud alpha agent-identity access-events describe` | `ACCESS_EVENT` | POSITIONAL ARGUMENTS | This must be specified. | ID of the accessEvent or fully qualified identifier for the accessEvent. |
| `gcloud alpha agent-identity access-events describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | This must be specified. | The location id of the accessEvent resource. |
| `gcloud alpha agent-identity access-events list` | `--location=LOCATION` | REQUIRED FLAGS | — | Location to list access events for. |
| `gcloud alpha agent-identity access-events list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | — | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha agent-identity access-events list` | `--limit=LIMIT` | LIST COMMAND FLAGS | — | Maximum number of resources to list. |
| `gcloud alpha agent-identity access-events list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | — | Some services group resource list output into pages. |
| `gcloud alpha agent-identity access-events list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | — | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha agent-identity access-events list` | `--uri` | LIST COMMAND FLAGS | — | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. Group lists, from the outermost, the conditions that the help gives for the groups an argument is nested in (for example "This must be specified. / At most one of these can be specified:") and the first sentence of the help line that introduces its sub-group (for example "Configuration for 3-legged OAuth (3LO) authentication."): a condition such as "At most one of these" applies to the sub-groups listed under it, and the flags of one sub-group are used together; a flag in REQUIRED FLAGS is required only as those conditions say; sub-groups and the conditions inside each description (such as "must be specified if any of the other arguments in this group are specified") are in the help text. Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `gcloud alpha agent-identity access-events describe` example in `gcloud alpha agent-identity access-events describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`ACCESS_EVENT --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
