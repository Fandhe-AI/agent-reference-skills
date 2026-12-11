---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/tensorboard-time-series
---

# gcloud ai tensorboard-time-series

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ai tensorboard-time-series create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_EXPERIMENT_ID`, `TENSORBOARD_ID`, `TENSORBOARD_RUN_ID`), and adds `--region=REGION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series create - create a new Vertex AI
        Tensorboard time series

SYNOPSIS
    gcloud beta ai tensorboard-time-series create
        (TENSORBOARD_RUN : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID) --display-name=DISPLAY_NAME
        --type=TYPE [--description=DESCRIPTION] [--plugin-data=PLUGIN_DATA]
        [--plugin-name=PLUGIN_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Tensorboard Time Series in Tensorboard TENSORBOARD_ID, Tensorboard
    Experiment TENSORBOARD_EXPERIMENT_ID, and in Tensorboard Run
    TENSORBOARD_RUN_ID, with the display name my tensorboard time series and
    type Scalar:

        $ gcloud beta ai tensorboard-time-series create TENSORBOARD_RUN_ID \
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID \
          --tensorboard-id=TENSORBOARD_ID \
          --display-name="my tensorboard time series" --type=SCALAR \
          --project=PROJECT_ID \
          --region=REGION

    You may also provide a description:

        $ gcloud beta ai tensorboard-time-series create TENSORBOARD_RUN_ID \
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID \
          --tensorboard-id=TENSORBOARD_ID \
          --display-name="my tensorboard time series" --type=SCALAR \
          --description="my description" \
          --project=PROJECT_ID \
          --region=REGION

    To create a Tensorboard Time Series in Tensorboard TENSORBOARD_ID, Tensorboard
    Experiment TENSORBOARD_EXPERIMENT_ID, Tensorboard Run TENSORBOARD_RUN_ID,
    region us-central1, and project PROJECT_ID:

        $ gcloud beta ai tensorboard-time-series create \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID/experiments/TENSORBOARD_EXPERIMENT_ID/runs/TENSORBOARD_RUN_ID \
            --display-name="my tensorboard time series" --type=SCALAR
```

### gcloud beta ai tensorboard-time-series delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_EXPERIMENT_ID`, `TENSORBOARD_ID`, `TENSORBOARD_RUN_ID`, `TENSORBOARD_TIME_SERIES_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series delete - delete an existing Vertex
        AI Tensorboard time series

SYNOPSIS
    gcloud beta ai tensorboard-time-series delete
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Tensorboard Time Series TENSORBOARD_TIME_SERIES_ID in Tensorboard TENSORBOARD_ID, Tensorboard
    Experiment TENSORBOARD_EXPERIMENT_ID, Tensorboard Run TENSORBOARD_RUN_ID,
    region us-central1, and project PROJECT_ID:

        $ gcloud beta ai tensorboard-time-series delete \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID/experiments/TENSORBOARD_EXPERIMENT_ID/runs/TENSORBOARD_RUN_ID/timeSeries/TENSORBOARD_TIME_SERIES_ID

    Or with flags:

        $ gcloud beta ai tensorboard-time-series delete TENSORBOARD_TIME_SERIES_ID \
          --tensorboard-id=TENSORBOARD_ID \
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID \
          --tensorboard-run-id=TENSORBOARD_RUN_ID \
          --project=PROJECT_ID \
          --region=us-central1
```

### gcloud beta ai tensorboard-time-series describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_EXPERIMENT_ID`, `TENSORBOARD_ID`, `TENSORBOARD_RUN_ID`, `TENSORBOARD_TIME_SERIES_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series describe - get detailed Tensorboard
        time series information about the given Tensorboard time series id

SYNOPSIS
    gcloud beta ai tensorboard-time-series describe
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Tensorboard Time Series TENSORBOARD_TIME_SERIES_ID in Tensorboard TENSORBOARD_ID, Tensorboard
    Experiment TENSORBOARD_EXPERIMENT_ID, Tensorboard Run TENSORBOARD_RUN_ID,
    region us-central1, and project PROJECT_ID:

        $ gcloud beta ai tensorboard-time-series describe \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID/experiments/TENSORBOARD_EXPERIMENT_ID/runs/TENSORBOARD_RUN_ID/timeSeries/TENSORBOARD_TIME_SERIES_ID

    Or with flags:

        $ gcloud beta ai tensorboard-time-series describe TENSORBOARD_TIME_SERIES_ID \
          --tensorboard-id=TENSORBOARD_ID \
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID \
          --tensorboard-run-id=TENSORBOARD_RUN_ID \
          --project=PROJECT_ID \
          --region=us-central1
```

### gcloud beta ai tensorboard-time-series list

Adapted (not in the official docs): in this help text, the `list` example adds `--region=REGION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series list - list the Tensorboard time
        series of the given project, region, and Tensorboard run

SYNOPSIS
    gcloud beta ai tensorboard-time-series list
        (--tensorboard-run-id=TENSORBOARD_RUN_ID : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list Tensorboard Time Series in Tensorboard 12345, Tensorboard
    Experiment my-tensorboard-experiment, and Tensorboard Run
    my-tensorboard-run:

        $ gcloud beta ai tensorboard-time-series list \
          --tensorboard-id=12345 \
          --tensorboard-experiment-id=my-tensorboard-experiment \
          --tensorboard-run-id=my-tensorboard-run \
          --region=REGION
```

### gcloud beta ai tensorboard-time-series read

Adapted (not in the official docs): in this help text, the `read` example adds `--region=us-central1`, which the SYNOPSIS requires with the short ID, and `--project` (the region and project of the full resource name before it) (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series read - read the Tensorboard time
        series data from the given Tensorboard time series id

SYNOPSIS
    gcloud beta ai tensorboard-time-series read
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [--filter=FILTER]
        [--max-data-points=MAX_DATA_POINTS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To read Tensorboard Time Series 123 data in Tensorboard 12345, Tensorboard
    Experiment my-tensorboard-experiment, Tensorboard Run my-tensorboard-run,
    region us-central1, and project my-project:

        $ gcloud beta ai tensorboard-time-series read \
          projects/my-project/locations/us-central1/tensorboards/12345/experiments/my-tensorboard-experiment/runs/my-tensorboard-run/timeSeries/123

    Or with flags:

        $ gcloud beta ai tensorboard-time-series read 123 \
          --tensorboard-id=12345 \
          --tensorboard-experiment-id=my-tensorboard-experiment \
          --tensorboard-run-id=my-tensorboard-run \
          --region=us-central1 \
          --project=my-project
```

### gcloud beta ai tensorboard-time-series update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_EXPERIMENT_ID`, `TENSORBOARD_ID`, `TENSORBOARD_RUN_ID`, `TENSORBOARD_TIME_SERIES_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai tensorboard-time-series update - update an existing Vertex
        AI Tensorboard time series

SYNOPSIS
    gcloud beta ai tensorboard-time-series update
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--plugin-data=PLUGIN_DATA]
        [--plugin-name=PLUGIN_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a Tensorboard Time Series TENSORBOARD_TIME_SERIES_ID in Tensorboard TENSORBOARD_ID, Tensorboard
    Experiment TENSORBOARD_EXPERIMENT_ID, Tensorboard Run TENSORBOARD_RUN_ID,
    region us-central1, and project PROJECT_ID, with the display name updated
    display name:

        $ gcloud beta ai tensorboard-time-series update \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID/experiments/TENSORBOARD_EXPERIMENT_ID/runs/TENSORBOARD_RUN_ID/timeSeries/TENSORBOARD_TIME_SERIES_ID --display-name="updated display name"

    Or with flags:

        $ gcloud beta ai tensorboard-time-series update TENSORBOARD_TIME_SERIES_ID \
          --tensorboard-id=TENSORBOARD_ID \
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID \
          --tensorboard-run-id=TENSORBOARD_RUN_ID \
          --display-name="updated display name" \
          --project=PROJECT_ID \
          --region=us-central1
```

### gcloud alpha ai tensorboard-time-series create

```text
NAME
    gcloud alpha ai tensorboard-time-series create - create a new Vertex AI
        Tensorboard time series

SYNOPSIS
    gcloud alpha ai tensorboard-time-series create
        (TENSORBOARD_RUN : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID) --display-name=DISPLAY_NAME
        --type=TYPE [--description=DESCRIPTION] [--plugin-data=PLUGIN_DATA]
        [--plugin-name=PLUGIN_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboard-time-series delete

```text
NAME
    gcloud alpha ai tensorboard-time-series delete - delete an existing Vertex
        AI Tensorboard time series

SYNOPSIS
    gcloud alpha ai tensorboard-time-series delete
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboard-time-series describe

```text
NAME
    gcloud alpha ai tensorboard-time-series describe - get detailed Tensorboard
        time series information about the given Tensorboard time series id

SYNOPSIS
    gcloud alpha ai tensorboard-time-series describe
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboard-time-series list

```text
NAME
    gcloud alpha ai tensorboard-time-series list - list the Tensorboard time
        series of the given project, region, and Tensorboard run

SYNOPSIS
    gcloud alpha ai tensorboard-time-series list
        (--tensorboard-run-id=TENSORBOARD_RUN_ID : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboard-time-series read

```text
NAME
    gcloud alpha ai tensorboard-time-series read - read the Tensorboard time
        series data from the given Tensorboard time series id

SYNOPSIS
    gcloud alpha ai tensorboard-time-series read
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [--filter=FILTER]
        [--max-data-points=MAX_DATA_POINTS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboard-time-series update

```text
NAME
    gcloud alpha ai tensorboard-time-series update - update an existing Vertex
        AI Tensorboard time series

SYNOPSIS
    gcloud alpha ai tensorboard-time-series update
        (TENSORBOARD_TIME_SERIES : --region=REGION
          --tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID
          --tensorboard-id=TENSORBOARD_ID
          --tensorboard-run-id=TENSORBOARD_RUN_ID) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--plugin-data=PLUGIN_DATA]
        [--plugin-name=PLUGIN_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ai tensorboard-time-series create` | `TENSORBOARD_RUN` | POSITIONAL ARGUMENTS | ID of the tensorboard\_run or fully qualified identifier for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series create` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series create` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard experiment for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series create` | `--tensorboard-id=TENSORBOARD_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series create` | `--type=TYPE` | REQUIRED FLAGS | Value type of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series create` | `--plugin-data=PLUGIN_DATA` | OPTIONAL FLAGS | Plugin data of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series create` | `--plugin-name=PLUGIN_NAME` | OPTIONAL FLAGS | Plugin name of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series delete` | `TENSORBOARD_TIME_SERIES` | POSITIONAL ARGUMENTS | ID of the tensorboard\_time\_series or fully qualified identifier for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series delete` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard experiment for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series delete` | `--tensorboard-id=TENSORBOARD_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series delete` | `--tensorboard-run-id=TENSORBOARD_RUN_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard run for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series describe` | `TENSORBOARD_TIME_SERIES` | POSITIONAL ARGUMENTS | ID of the tensorboard\_time\_series or fully qualified identifier for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series describe` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard experiment for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series describe` | `--tensorboard-id=TENSORBOARD_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series describe` | `--tensorboard-run-id=TENSORBOARD_RUN_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard run for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series list` | `--tensorboard-run-id=TENSORBOARD_RUN_ID` | REQUIRED FLAGS | ID of the tensorboard\_run or fully qualified identifier for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series list` | `--region=REGION` | REQUIRED FLAGS | Cloud region for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series list` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | REQUIRED FLAGS | ID of the tensorboard experiment for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series list` | `--tensorboard-id=TENSORBOARD_ID` | REQUIRED FLAGS | ID of the tensorboard for the tensorboard\_run. |
| `gcloud beta ai tensorboard-time-series list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ai tensorboard-time-series list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ai tensorboard-time-series list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ai tensorboard-time-series list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ai tensorboard-time-series list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta ai tensorboard-time-series read` | `TENSORBOARD_TIME_SERIES` | POSITIONAL ARGUMENTS | ID of the tensorboard\_time\_series or fully qualified identifier for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series read` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series read` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard experiment for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series read` | `--tensorboard-id=TENSORBOARD_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series read` | `--tensorboard-run-id=TENSORBOARD_RUN_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard run for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series read` | `--filter=FILTER` | FLAGS | Filter for the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series read` | `--max-data-points=MAX_DATA_POINTS` | FLAGS | Max data points to read from the Tensorboard time series |
| `gcloud beta ai tensorboard-time-series update` | `TENSORBOARD_TIME_SERIES` | POSITIONAL ARGUMENTS | ID of the tensorboard\_time\_series or fully qualified identifier for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series update` | `--tensorboard-experiment-id=TENSORBOARD_EXPERIMENT_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard experiment for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series update` | `--tensorboard-id=TENSORBOARD_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series update` | `--tensorboard-run-id=TENSORBOARD_RUN_ID` | POSITIONAL ARGUMENTS | ID of the tensorboard run for the tensorboard\_time\_series. |
| `gcloud beta ai tensorboard-time-series update` | `--description=DESCRIPTION` | FLAGS | Description of the tensorboard time series. |
| `gcloud beta ai tensorboard-time-series update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the tensorboard time series. |
| `gcloud beta ai tensorboard-time-series update` | `--plugin-data=PLUGIN_DATA` | FLAGS | Plugin data of the tensorboard-time-series. |
| `gcloud beta ai tensorboard-time-series update` | `--plugin-name=PLUGIN_NAME` | FLAGS | Plugin name of the tensorboard-time-series. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TENSORBOARD_EXPERIMENT_ID`, `TENSORBOARD_ID`, `TENSORBOARD_RUN_ID`, `TENSORBOARD_TIME_SERIES_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION` / `--region=us-central1`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=us-central1`.
- Corrected from the official docs: the "Or with flags" examples give the resource by its short ID, without the project (or with another one) of the full resource name in the example before them; this page adds the same project with `--project`, the help's value in read-only examples and `PROJECT_ID` in the others (Adapted).
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--region`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--region=REGION` / `--region=us-central1` and leave the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/tensorboard-time-series (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
