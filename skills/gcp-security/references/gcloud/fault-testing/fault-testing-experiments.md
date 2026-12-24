---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/experiments
---

# gcloud fault-testing experiments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha fault-testing experiments affected-resources describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID`, for checking a resource before a change (give it the same project, location and ID as the change; Notes).

Adapted (not in the official docs): in the EXAMPLES of this help text, the `describe` example is joined onto one command line (the help text has a backslash followed by spaces inside the command name, which the shell reads as an escaped space); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments affected-resources describe -
        describe an affected resource

SYNOPSIS
    gcloud alpha fault-testing experiments affected-resources describe
        (AFFECTED_RESOURCE : --experiment=EXPERIMENT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an affected resource test-affected-resource-id associated with
    experiment test-experiment-id in location asia-east1 run

    $ gcloud alpha fault-testing experiments affected-resources describe test-affected-resource-id \
        --experiment=test-experiment-id --location=asia-east1 \
        --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments affected-resources list

```text
NAME
    gcloud alpha fault-testing experiments affected-resources list - list
        affected resources

SYNOPSIS
    gcloud alpha fault-testing experiments affected-resources list
        (--experiment=EXPERIMENT : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all affected resources associated with experiment
    test-experiment-id in location asia-east1 run

        $ gcloud alpha fault-testing experiments affected-resources list \
            --experiment=test-experiment-id --location=asia-east1
```

### gcloud alpha fault-testing experiments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments create - create an experiment

SYNOPSIS
    gcloud alpha fault-testing experiments create EXPERIMENT
        --experiment-template=EXPERIMENT_TEMPLATE [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--location=LOCATION]
        [--start-on-create-enabled] [--tags=[TAGS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an experiment test-experiment-id associated with experiment
    template test-template-id in location asia-east1 with display name
    test-experiment run:

        $ gcloud alpha fault-testing experiments create test-experiment-id \
            --experiment-template=test-template-id --location=asia-east1 \
            --display-name=test-experiment \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments delete - delete an experiment

SYNOPSIS
    gcloud alpha fault-testing experiments delete
        (EXPERIMENT : --location=LOCATION) [--force] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an experiment test-experiment-id in location asia-east1 run:

        $ gcloud alpha fault-testing experiments delete test-experiment-id \
            --location=asia-east1 --force \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments describe - describe a current or
        past experiment

SYNOPSIS
    gcloud alpha fault-testing experiments describe
        (EXPERIMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an experiment test-experiment-id in location asia-east1 run:

        $ gcloud alpha fault-testing experiments describe \
            test-experiment-id --location=asia-east1 \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments list

```text
NAME
    gcloud alpha fault-testing experiments list - list current or past
        experiments

SYNOPSIS
    gcloud alpha fault-testing experiments list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list experiments in location asia-east1 run

        $ gcloud alpha fault-testing experiments list --location=asia-east1
```

### gcloud alpha fault-testing experiments start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments start - start a new experiment run

SYNOPSIS
    gcloud alpha fault-testing experiments start
        (EXPERIMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To start an experiment test-experiment-id in location asia-east1 run

        $ gcloud alpha fault-testing experiments start test-experiment-id \
            --location=asia-east1 \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments stop - cancel a running experiment

SYNOPSIS
    gcloud alpha fault-testing experiments stop
        (EXPERIMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop an experiment test-experiment-id in location asia-east1 run

        $ gcloud alpha fault-testing experiments stop test-experiment-id \
            --location=asia-east1 \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing experiments stop-all

Adapted (not in the official docs): in this help text, the `stop-all` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing experiments stop-all - cancel all experiments in
        a given location

SYNOPSIS
    gcloud alpha fault-testing experiments stop-all --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop experiments in location asia-east1 run

        $ gcloud alpha fault-testing experiments stop-all \
            --location=asia-east1 \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha fault-testing experiments affected-resources describe` | `AFFECTED_RESOURCE` | POSITIONAL ARGUMENTS | ID of the affectedResource or fully qualified identifier for the affectedResource. |
| `gcloud alpha fault-testing experiments affected-resources describe` | `--experiment=EXPERIMENT` | POSITIONAL ARGUMENTS | The experiment id of the affectedResource resource. |
| `gcloud alpha fault-testing experiments affected-resources describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the affectedResource resource. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--experiment=EXPERIMENT` | REQUIRED FLAGS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the experiment resource. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha fault-testing experiments affected-resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha fault-testing experiments create` | `EXPERIMENT` | POSITIONAL ARGUMENTS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments create` | `--experiment-template=EXPERIMENT_TEMPLATE` | REQUIRED FLAGS | ID of the experimentTemplate or fully qualified identifier for the experimentTemplate. |
| `gcloud alpha fault-testing experiments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Notes or details to describe the purpose or context of the experiment. |
| `gcloud alpha fault-testing experiments create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | A human-readable name of the experiment. |
| `gcloud alpha fault-testing experiments create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[experiment, experiment-template\], provides fallback value for resource location attribute. |
| `gcloud alpha fault-testing experiments create` | `--start-on-create-enabled` | OPTIONAL FLAGS | If true, the experiment will be started immediately after creation. |
| `gcloud alpha fault-testing experiments create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tag keys/values directly bound to this resource. |
| `gcloud alpha fault-testing experiments delete` | `EXPERIMENT` | POSITIONAL ARGUMENTS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the experiment resource. |
| `gcloud alpha fault-testing experiments delete` | `--force` | FLAGS | Should always be set to true. |
| `gcloud alpha fault-testing experiments describe` | `EXPERIMENT` | POSITIONAL ARGUMENTS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the experiment resource. |
| `gcloud alpha fault-testing experiments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha fault-testing experiments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha fault-testing experiments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha fault-testing experiments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha fault-testing experiments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha fault-testing experiments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha fault-testing experiments start` | `EXPERIMENT` | POSITIONAL ARGUMENTS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the experiment resource. |
| `gcloud alpha fault-testing experiments stop` | `EXPERIMENT` | POSITIONAL ARGUMENTS | ID of the experiment or fully qualified identifier for the experiment. |
| `gcloud alpha fault-testing experiments stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the experiment resource. |
| `gcloud alpha fault-testing experiments stop-all` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `start` / `stop` / `stop-all` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Corrected from the official docs: the `gcloud alpha fault-testing experiments affected-resources describe` example in `gcloud alpha fault-testing experiments affected-resources describe --help` has a backslash followed by spaces between `affected-resources` and `describe`, so a copy runs with an extra space argument; the example joins them on one line (retrieved 2026-11-14).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/experiments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
