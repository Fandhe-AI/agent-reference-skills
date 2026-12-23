---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/monitored-events
---

# gcloud mldiagnostics monitored-events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha mldiagnostics monitored-events create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MACHINE_LEARNING_RUN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics monitored-events create - run an on-demand
        analysis of a machine learning run

SYNOPSIS
    gcloud alpha mldiagnostics monitored-events create
        (MONITORED_EVENT
          : --location=LOCATION --machine-learning-run=MACHINE_LEARNING_RUN)
        --analyzer-type=ANALYZER_TYPE [--async] [--display-name=DISPLAY_NAME]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run the performance analyzers on the machine learning run MACHINE_LEARNING_RUN_ID in
    us-central1 and name the event perf-check-1, run the following command.
    Because --display-name is omitted, perf-check-1 is also the display name of
    the event:

        $ gcloud alpha mldiagnostics monitored-events create perf-check-1 \
          --location=us-central1 --machine-learning-run=MACHINE_LEARNING_RUN_ID \
          --analyzer-type=performance \
          --project=PROJECT_ID

        Sample output:
          Create request issued for: [perf-check-1]
          Waiting for operation [projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID] to complete...done.
          Created monitoredEvent [perf-check-1].

    To run the slice health analyzer with the display name Slice check 1, run:

        $ gcloud alpha mldiagnostics monitored-events create slice-check-1 \
          --location=us-central1 --machine-learning-run=MACHINE_LEARNING_RUN_ID \
          --analyzer-type=slice-health --display-name="Slice check 1" \
          --project=PROJECT_ID

    To check the progress and results of that analysis, run:

        $ gcloud alpha mldiagnostics monitored-events describe \
          slice-check-1 --location=us-central1 \
          --machine-learning-run=MACHINE_LEARNING_RUN_ID \
          --project=PROJECT_ID
```

### gcloud alpha mldiagnostics monitored-events describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MACHINE_LEARNING_RUN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics monitored-events describe - display the details
        of a specific monitored event

SYNOPSIS
    gcloud alpha mldiagnostics monitored-events describe
        (MONITORED_EVENT
          : --location=LOCATION --machine-learning-run=MACHINE_LEARNING_RUN)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get details of a specific monitored event, run:

        $ gcloud alpha mldiagnostics monitored-events describe \
          abc-123-def-456 --location=us-central1 \
          --machine-learning-run=MACHINE_LEARNING_RUN_ID --format=json \
          --project=PROJECT_ID

        Sample output:
          {
            "analyzerReports": [
              {
                "analyzer": "ICI Link Analyzer",
                "autoCaptureConfig": {
                  "duration": "10s",
                  "profilerTargets": [
                    "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/profilerTargets/target-0"
                  ]
                },
                "autoCaptureDetails": [
                  {
                    "createTime": "2026-05-01T12:00:05Z",
                    "profilerSession": "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/profilerSessions/auto-capture-session-01",
                    "state": "SUCCEEDED"
                  }
                ],
                "detectionState": "DETECTED",
                "details": "ICI Link issues detected in <instance_ids>: This indicates networking issues on ICI links connected between TPU processors.",
                "recommendedActions": [
                  {
                    "description": "Contact Google team for further diagnosis. Potential action could be to Outkast affected nodes, but there could be other causes that need further investigation.",
                    "documentationUrl": "https://docs.cloud.google.com/tpu/docs/ml-diagnostics/workload-monitoring"
                  }
                ]
              }
            ],
            "displayName": "Performance degradation - 2026-05-01T12:00:00Z",
            "endTime": "2026-05-01T12:10:00Z",
            "name": "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/monitoredEvents/abc-123-def-456",
            "startTime": "2026-05-01T12:00:00Z",
            "type": "PERFORMANCE_DEGRADATION"
          }

        To view the details and `dashboardUri` of an auto-captured profiler session from `autoCaptureDetails`, run:

        $ gcloud alpha mldiagnostics profiler-session describe \
          projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/profilerSessions/auto-capture-session-01 --format=json
```

### gcloud alpha mldiagnostics monitored-events list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics monitored-events list - list monitored events
        associated with a specific machine learning run

SYNOPSIS
    gcloud alpha mldiagnostics monitored-events list
        (--machine-learning-run=MACHINE_LEARNING_RUN : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all monitored events for a machine learning run, run:

        $ gcloud alpha mldiagnostics monitored-events list \
          --location=us-central1 --machine-learning-run=my-run-123 \
          --limit=1 \
          --filter="type=PERFORMANCE_DEGRADATION AND start_time > '2026-05-18T10:00:00Z'" --sort-by="~start_time"

        Sample output:
          ---
          displayName: Performance degradation - 2026-05-01T12:00:00Z
          endTime: '2026-05-01T12:10:00Z'
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/monitoredEvents/abc-123-def-456
          startTime: '2026-05-01T12:00:00Z'
          type: PERFORMANCE_DEGRADATION
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha mldiagnostics monitored-events create` | `MONITORED_EVENT` | POSITIONAL ARGUMENTS | ID of the monitoredEvent or fully qualified identifier for the monitoredEvent. |
| `gcloud alpha mldiagnostics monitored-events create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the monitoredEvent resource. |
| `gcloud alpha mldiagnostics monitored-events create` | `--machine-learning-run=MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | The machine learning run id of the monitoredEvent resource. |
| `gcloud alpha mldiagnostics monitored-events create` | `--analyzer-type=ANALYZER_TYPE` | REQUIRED FLAGS | Analyzer to run. |
| `gcloud alpha mldiagnostics monitored-events create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics monitored-events create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the monitored event, for example Perf check 1. |
| `gcloud alpha mldiagnostics monitored-events create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha mldiagnostics monitored-events describe` | `MONITORED_EVENT` | POSITIONAL ARGUMENTS | ID of the monitoredEvent or fully qualified identifier for the monitoredEvent. |
| `gcloud alpha mldiagnostics monitored-events describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the monitoredEvent resource. |
| `gcloud alpha mldiagnostics monitored-events describe` | `--machine-learning-run=MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | The machine learning run id of the monitoredEvent resource. |
| `gcloud alpha mldiagnostics monitored-events list` | `--machine-learning-run=MACHINE_LEARNING_RUN` | REQUIRED FLAGS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics monitored-events list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics monitored-events list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha mldiagnostics monitored-events list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha mldiagnostics monitored-events list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha mldiagnostics monitored-events list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha mldiagnostics monitored-events list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MACHINE_LEARNING_RUN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/monitored-events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
