---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/trace/sinks
---

# gcloud trace sinks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha trace sinks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha trace sinks create - creates a sink

SYNOPSIS
    gcloud alpha trace sinks create SINK_NAME DESTINATION [--project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
        $ gcloud alpha trace sinks create my-sink \
            bigquery.googleapis.com/projects/PROJECT_ID/datasets/my_dataset \
            --project=PROJECT_ID
```

### gcloud alpha trace sinks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha trace sinks delete - deletes a sink

SYNOPSIS
    gcloud alpha trace sinks delete SINK_NAME [--project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    /

        $ gcloud alpha trace sinks delete SINK_NAME_ID \
            --project=PROJECT_ID
```

### gcloud alpha trace sinks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha trace sinks describe - displays information about a sink

SYNOPSIS
    gcloud alpha trace sinks describe SINK_NAME [--project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    /

        $ gcloud alpha trace sinks describe SINK_NAME_ID \
            --project=PROJECT_ID
```

### gcloud alpha trace sinks list

```text
NAME
    gcloud alpha trace sinks list - lists the defined sinks for the project

SYNOPSIS
    gcloud alpha trace sinks list [--project=PROJECT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    /

        $ gcloud alpha trace sinks list
```

### gcloud alpha trace sinks update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `update` example adds a field to change (`--project=PROJECT`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha trace sinks update - updates a sink

SYNOPSIS
    gcloud alpha trace sinks update SINK_NAME DESTINATION [--project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    /

        $ gcloud alpha trace sinks update SINK_NAME_ID \
        bigquery.googleapis.com/projects/PROJECT_ID/datasets/my_new_dataset \
        --project=PROJECT_ID --project=PROJECT
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha trace sinks create` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name for the sink. |
| `gcloud alpha trace sinks create` | `DESTINATION` | POSITIONAL ARGUMENTS | The destination must be a fully qualified BigQuery resource name. |
| `gcloud alpha trace sinks create` | `--project=PROJECT` | FLAGS | Create a sink associated with this project. |
| `gcloud alpha trace sinks delete` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to delete. |
| `gcloud alpha trace sinks delete` | `--project=PROJECT` | FLAGS | Delete a sink associated with this project. |
| `gcloud alpha trace sinks describe` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to describe. |
| `gcloud alpha trace sinks describe` | `--project=PROJECT` | FLAGS | Describe a sink associated with this project. |
| `gcloud alpha trace sinks list` | `--project=PROJECT` | FLAGS | List all sinks associated with this project. |
| `gcloud alpha trace sinks update` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to update. |
| `gcloud alpha trace sinks update` | `DESTINATION` | POSITIONAL ARGUMENTS | The new destination for the sink. |
| `gcloud alpha trace sinks update` | `--project=PROJECT` | FLAGS | Update a sink associated with this project. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SINK_NAME_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud alpha trace sinks update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--project=PROJECT`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated: the Cloud Trace guide says that as of February 18, 2026 export of span data to BigQuery by using Cloud Trace sinks is deprecated, that you cannot create or modify trace sinks, and that sinks used to export spans to BigQuery will be removed on or after February 18, 2027 (https://docs.cloud.google.com/trace/docs/trace-export-overview, retrieved 2026-11-18). The `create` and `update` commands are still in the gcloud 593.0.0 alpha help; use Observability Analytics instead (https://docs.cloud.google.com/trace/docs/analytics-migrate).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/trace/sinks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
