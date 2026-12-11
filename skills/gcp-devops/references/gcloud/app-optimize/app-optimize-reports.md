---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-optimize/reports
---

# gcloud app-optimize reports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app-optimize reports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROJECT_ID`), also in its description; the flag is written as `--scopes=project=projects/PROJECT_ID` as in the SYNOPSIS (the help text has `--scope=projects=PROJECTS`, Notes); the example starts on its own line instead of after "metrics:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-optimize reports create - creates an AppOptimize Report

SYNOPSIS
    gcloud beta app-optimize reports create (REPORT : --location=LOCATION)
        --dimensions=[DIMENSIONS,...] --metrics=[METRICS,...] [--async]
        [--report-filter=REPORT_FILTER]
        [--scopes=[application=APPLICATION],[project=PROJECT]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a report called 'my-report' for a scope with project as
    'PROJECT_ID' with resource and cost metrics:

        $ gcloud beta app-optimize reports create \
            --dimensions=resource,product --metrics=cost \
            --scopes=project=projects/PROJECT_ID --location=global my-report \
            --project=PROJECT_ID
```

### gcloud beta app-optimize reports delete

```text
NAME
    gcloud beta app-optimize reports delete - deletes an existing AppOptimize
        Report

SYNOPSIS
    gcloud beta app-optimize reports delete (REPORT : --location=LOCATION)
        [--allow-missing] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta app-optimize reports delete REPORT_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta app-optimize reports describe

```text
NAME
    gcloud beta app-optimize reports describe - gets an existing AppOptimize
        Report

SYNOPSIS
    gcloud beta app-optimize reports describe (REPORT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta app-optimize reports describe REPORT_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta app-optimize reports list

```text
NAME
    gcloud beta app-optimize reports list - lists existing AppOptimize Reports

SYNOPSIS
    gcloud beta app-optimize reports list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta app-optimize reports list \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta app-optimize reports read

```text
NAME
    gcloud beta app-optimize reports read - reads an existing AppOptimize
        Report

SYNOPSIS
    gcloud beta app-optimize reports read (REPORT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta app-optimize reports read REPORT_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app-optimize reports create` | `REPORT` | POSITIONAL ARGUMENTS | ID of the report or fully qualified identifier for the report. |
| `gcloud beta app-optimize reports create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the report resource. |
| `gcloud beta app-optimize reports create` | `--dimensions=[DIMENSIONS,...]` | REQUIRED FLAGS | The list of dimensions to include in the report. |
| `gcloud beta app-optimize reports create` | `--metrics=[METRICS,...]` | REQUIRED FLAGS | The list of metrics to include in the report. |
| `gcloud beta app-optimize reports create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta app-optimize reports create` | `--report-filter=REPORT_FILTER` | OPTIONAL FLAGS | The Common Expression Language (CEL) filter to apply to the report. |
| `gcloud beta app-optimize reports create` | `--scopes=[application=APPLICATION],[project=PROJECT]` | OPTIONAL FLAGS | The resource containers for which to fetch data. |
| `gcloud beta app-optimize reports delete` | `REPORT` | POSITIONAL ARGUMENTS | ID of the report or fully qualified identifier for the report. |
| `gcloud beta app-optimize reports delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the report resource. |
| `gcloud beta app-optimize reports delete` | `--allow-missing` | FLAGS | If set to true, and the report is not found, the request will succeed but no action will be taken on the server. |
| `gcloud beta app-optimize reports describe` | `REPORT` | POSITIONAL ARGUMENTS | ID of the report or fully qualified identifier for the report. |
| `gcloud beta app-optimize reports describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the report resource. |
| `gcloud beta app-optimize reports list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta app-optimize reports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta app-optimize reports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta app-optimize reports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta app-optimize reports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta app-optimize reports list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta app-optimize reports read` | `REPORT` | POSITIONAL ARGUMENTS | ID of the report or fully qualified identifier for the report. |
| `gcloud beta app-optimize reports read` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the report resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta app-optimize reports delete` / `gcloud beta app-optimize reports describe` / `gcloud beta app-optimize reports list` / `gcloud beta app-optimize reports read` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta app-optimize reports delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--scopes=key=value,...` are written as placeholders (`PROJECT_ID`), also in their descriptions.
- Corrected from the official docs: the `gcloud beta app-optimize reports create` example in `gcloud help` writes `--scope=projects=PROJECTS`; the flag in the SYNOPSIS and in the `## Options / Props` table is `--scopes=[application=APPLICATION],[project=PROJECT]`, so the example here uses `--scopes=project=projects/PROJECT_ID` (Adapted); the project value is the full resource name `projects/PROJECT_ID`, as in the CLI and REST examples of the Create Report guide (`app-optimize-device-platform/create-report.md`).
- Corrected from the official docs: the help puts the `gcloud beta app-optimize reports create` example on the same line as the sentence before it ("... metrics:        $ gcloud beta app-optimize reports create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-optimize/reports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
