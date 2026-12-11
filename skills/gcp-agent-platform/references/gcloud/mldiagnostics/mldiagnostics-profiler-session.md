---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/profiler-session
---

# gcloud mldiagnostics profiler-session

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha mldiagnostics profiler-session capture

Adapted (not in the official docs): in this help text, the `capture` example names the target project with the `PROJECT_ID` placeholder; the "Sample output" drops the three backquotes at the end of the `storageFolderUri` line and writes `locations/us-central1/machineLearningRuns/`, the format that the same help gives (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics profiler-session capture - capture profiler
        sessions

SYNOPSIS
    gcloud alpha mldiagnostics profiler-session capture PROFILER_SESSION
        --targets=[TARGETS,...] [--async]
        [--device-tracer-level=DEVICE_TRACER_LEVEL;
          default="device-tracer-level-enabled"] [--duration=DURATION]
        [--host-tracer-level=HOST_TRACER_LEVEL;
          default="host-tracer-level-info"] [--is-trace-enabled]
        [--kind=KIND; default="on-demand"] [--location=LOCATION]
        [--machine-learning-run=MACHINE_LEARNING_RUN]
        [--python-tracer-level=PYTHON_TRACER_LEVEL;
          default="python-tracer-level-disabled"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To capture the profiler session, run:

        $ gcloud alpha mldiagnostics profiler-session capture \
          on-demand-session --location=us-central1 \
          --machine-learning-run=my-ml-run \
          --targets mldiag-prod-demo-jobset-tpu-slice-0-0-qmx7s \
          --duration 5000ms \
          --project=PROJECT_ID

        Sample output:
          Request issued for: [on-demand-session]
          Waiting for operation [projects/PROJECT_ID/locations/us-central1operations/operation-1770310771938-64a1698b41364-06f905e7-8eab435b] to complete...done.
          createTime: '2026-02-05T16:59:32.307511739Z'
          deviceTracerLevel: DEVICE_TRACER_LEVEL_ENABLED
          duration: 5000s
          etag: d3f59473-ad4c-47f3-b64b-6855575ab622
          hostTracerLevel: HOST_TRACER_LEVEL_INFO
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260205-164642/profilerSessions/on-demand-session
          profilerTargets:
          - projects/PROJECT_ID/locations/us-central1/machineLearningRuns/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260205-164642/profilerTargets/mldiag-prod-demo-jobset-tpu-slice-0-0-qmx7s
          pythonTracerLevel: PYTHON_TRACER_LEVEL_DISABLED
          storageFolderUri: gs://diagon-prod-data/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260205-164642
```

### gcloud alpha mldiagnostics profiler-session describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MACHINE_LEARNING_RUN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics profiler-session describe - describe a profiler
        session

SYNOPSIS
    gcloud alpha mldiagnostics profiler-session describe
        (PROFILER_SESSION
          : --location=LOCATION --machine-learning-run=MACHINE_LEARNING_RUN)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get details of a specific profiler session by ID, run:

        $ gcloud alpha mldiagnostics profiler-session describe \
          auto-capture-session-01 --location=us-central1 \
          --machine-learning-run=MACHINE_LEARNING_RUN_ID --format=json \
          --project=PROJECT_ID

    To get details of an auto-captured profiler session using the full
    profilerSession resource name from monitored-events describe, run:

        $ gcloud alpha mldiagnostics profiler-session describe \
          projects/PROJECT_ID/locations/us-central1/machineLearningRuns/MACHINE_LEARNING_RUN_ID/profilerSessions/auto-capture-session-01 --format=json

        Sample output:
          {
            "autoCaptured": true,
            "createTime": "2026-05-01T12:00:05Z",
            "dashboardUri": "https://console.cloud.google.com/kubernetes/profiler/us-central1/my-run-123/auto-capture-session-01?project=PROJECT_ID",
            "deviceTracerLevel": "DEVICE_TRACER_LEVEL_ENABLED",
            "duration": "10s",
            "hostTracerLevel": "HOST_TRACER_LEVEL_INFO",
            "kind": "KIND_SNAPSHOT",
            "monitoredEvents": [
              "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/monitoredEvents/abc-123-def-456"
            ],
            "name": "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/profilerSessions/auto-capture-session-01",
            "profilerTargets": [
              "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run-123/profilerTargets/target-0"
            ],
            "pythonTracerLevel": "PYTHON_TRACER_LEVEL_DISABLED",
            "state": "SUCCEEDED",
            "storageFolderUri": "gs://diagon-prod-data/my-run-123/auto-capture-session-01"
          }
```

### gcloud alpha mldiagnostics profiler-session list

```text
NAME
    gcloud alpha mldiagnostics profiler-session list - list profiler sessions

SYNOPSIS
    gcloud alpha mldiagnostics profiler-session list
        (--machine-learning-run=MACHINE_LEARNING_RUN : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all profiler sessions, run:

        $ gcloud alpha mldiagnostics profiler-session list \
          --location=us-central1 --machine-learning-run=my-ml-run

        This list all capture profiler sessions which are completed and provides sharable
        dashboard URIs for each session to visualize the profiling data.

        Sample output:
          ---
          createTime: '2026-02-27T05:08:12.588Z'
          dashboardUri: https://6541a9e59c4f6445-dot-datalab-vm-staging.googleusercontent.com?session_path=gs%3A%2F%2Fdiagon-prod-data%2Fmldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640%2Fplugins%2Fprofile%2Fon-demand-session
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640/profilerSessions/on-demand-session
          storageFolderUri: gs://diagon-prod-data/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640/plugins/profile/on-demand-session
          ---
          createTime: '2026-02-27T05:07:18.619Z'
          dashboardUri: https://6541a9e59c4f6445-dot-datalab-vm-staging.googleusercontent.com?session_path=gs%3A%2F%2Fdiagon-prod-data%2Fmldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640%2Fplugins%2Fprofile%2Fprogrammatic-session
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640/profilerSessions/programmatic-session
          storageFolderUri: gs://diagon-prod-data/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260227-050640/plugins/profile/programmatic-session
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha mldiagnostics profiler-session capture` | `PROFILER_SESSION` | POSITIONAL ARGUMENTS | ID of the profilerSession or fully qualified identifier for the profilerSession. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--targets=[TARGETS,...]` | REQUIRED FLAGS | IDs of the profilerTargets or fully qualified identifiers for the profilerTargets. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--device-tracer-level=DEVICE_TRACER_LEVEL` | OPTIONAL FLAGS | Device tracer level for the session. Default: "device-tracer-level-enabled". |
| `gcloud alpha mldiagnostics profiler-session capture` | `--duration=DURATION` | OPTIONAL FLAGS | Duration for the profiler session. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--host-tracer-level=HOST_TRACER_LEVEL` | OPTIONAL FLAGS | Host tracer level for the session. Default: "host-tracer-level-info". |
| `gcloud alpha mldiagnostics profiler-session capture` | `--is-trace-enabled` | OPTIONAL FLAGS | Customer setting to enable trace level details for the session. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--kind=KIND` | OPTIONAL FLAGS | Profiler session kind. Default: "on-demand". |
| `gcloud alpha mldiagnostics profiler-session capture` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[profiler\_session, targets\], provides fallback value for resource location attribute. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--machine-learning-run=MACHINE_LEARNING_RUN` | OPTIONAL FLAGS | For resources \[profiler\_session, targets\], provides fallback value for resource machine-learning-run attribute. |
| `gcloud alpha mldiagnostics profiler-session capture` | `--python-tracer-level=PYTHON_TRACER_LEVEL` | OPTIONAL FLAGS | Python tracer level for the session. Default: "python-tracer-level-disabled". |
| `gcloud alpha mldiagnostics profiler-session describe` | `PROFILER_SESSION` | POSITIONAL ARGUMENTS | ID of the profilerSession or fully qualified identifier for the profilerSession. |
| `gcloud alpha mldiagnostics profiler-session describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the profilerSession resource. |
| `gcloud alpha mldiagnostics profiler-session describe` | `--machine-learning-run=MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | The machine learning run id of the profilerSession resource. |
| `gcloud alpha mldiagnostics profiler-session describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha mldiagnostics profiler-session list` | `--machine-learning-run=MACHINE_LEARNING_RUN` | REQUIRED FLAGS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics profiler-session list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics profiler-session list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha mldiagnostics profiler-session list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha mldiagnostics profiler-session list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha mldiagnostics profiler-session list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha mldiagnostics profiler-session list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `capture` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: in the "Sample output" of the `capture` example, the `storageFolderUri` line ends with spaces and three backquotes (in `surface/mldiagnostics/profiler_session/capture.yaml` of Google Cloud CLI 593.0.0, the three backquotes that close the sample are put at the end of that line, and another line of three backquotes follows), and the `name` and `profilerTargets` values write `locations/us-central1machineLearningRuns/` while the same file gives the format "projects/{project}/locations/{location}/machineLearningRuns/{machine_learning_run}/profilerSessions/{profiler_session}". This page drops the trailing backquotes and writes `locations/us-central1/machineLearningRuns/` (Adapted).
- Caution: the "Waiting for operation" line of the same sample output writes `projects/PROJECT_ID/locations/us-central1operations/...` (also in the source); the help does not give the format of the operation name, so this page leaves it as it is.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/profiler-session (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
