---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/machine-learning-run
---

# gcloud mldiagnostics machine-learning-run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha mldiagnostics machine-learning-run create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `gcloud-cli-run-id-01` example passes the `--gke-cluster-name` value once and names the target project with `--project=PROJECT_ID` (Notes); the description of the second example names the bucket `BUCKET_NAME` as its command does (Notes); the `--gcs-path` values name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run create - create a machine
        learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run create
        (MACHINE_LEARNING_RUN : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--gcs-path=GCS_PATH]
        [--labels=[LABELS,...]] [--orchestrator=ORCHESTRATOR]
        [--run-group=RUN_GROUP] [--run-phase=RUN_PHASE; default="active"]
        [--tools=[xprof=XPROF]; default="xprof"]
        [--auto-capture-default-duration=AUTO_CAPTURE_DEFAULT_DURATION
          --auto-capture-default-profiler-targets=[AUTO_CAPTURE_DEFAULT_PROFILER_TARGETS,
          ...]
          --auto-capture-device-tracer-level=AUTO_CAPTURE_DEVICE_TRACER_LEVEL
          --auto-capture-enabled
          --auto-capture-host-tracer-level=AUTO_CAPTURE_HOST_TRACER_LEVEL
          --auto-capture-max-session-count-per-event=AUTO_CAPTURE_MAX_SESSION_COUNT_PER_EVENT --auto-capture-python-tracer-level=AUTO_CAPTURE_PYTHON_TRACER_LEVEL --auto-capture-type=AUTO_CAPTURE_TYPE]
        [--configs-hardware=[CONFIGS_HARDWARE,...]
          --configs-software=[CONFIGS_SOFTWARE,...]]
        [--workload-targets=[display-name=DISPLAY-NAME],
          [hostname=HOSTNAME],[instance-id=INSTANCE-ID],[zone=ZONE]
          [--custom-workload-display-name=CUSTOM_WORKLOAD_DISPLAY_NAME
          --custom-workload-id=CUSTOM_WORKLOAD_ID
          : --custom-workload-create-time=CUSTOM_WORKLOAD_CREATE_TIME]
          | --gke-cluster-name=GKE_CLUSTER_NAME --gke-kind=GKE_KIND
          --gke-namespace=GKE_NAMESPACE
          --gke-workload-create-time=GKE_WORKLOAD_CREATE_TIME
          --gke-workload-name=GKE_WORKLOAD_NAME
          | --slurm-cluster-name=SLURM_CLUSTER_NAME --slurm-job-id=SLURM_JOB_ID
          --slurm-job-name=SLURM_JOB_NAME
          --slurm-job-submit-time=SLURM_JOB_SUBMIT_TIME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create the new machine learning run, run:

        $ gcloud alpha mldiagnostics machine-learning-run create \
          gcloud-cli-run-id-01 --orchestrator gke \
          --run-group group-gcloud-cli --tools xprof \
          --gcs-path gs://BUCKET_NAME \
          --display-name gcloud-cli-run \
          --gke-cluster-name \
          projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster --project=PROJECT_ID --gke-namespace diagon \
            --gke-workload-name mldiag-prod-demo-jobset --gke-kind JobSet \
            --gke-workload-create-time 2026-02-20T06:00:00Z \
            --labels "created_by"="cli" --run-phase ACTIVE \
            --auto-capture-enabled --auto-capture-default-duration 10s \
            --auto-capture-type snapshot-over-on-demand \
            --auto-capture-host-tracer-level host-tracer-level-info \
            --auto-capture-device-tracer-level device-tracer-level-enabled \
            --auto-capture-python-tracer-level \
            python-tracer-level-disabled \
            --auto-capture-max-session-count-per-event 5 \
            --location=LOCATION

        Sample output:
          Create request issued for: [gcloud-cli-run-id-01]
          Waiting for operation [projects/PROJECT_ID/locations/us-central1/operations/operation-1770308728284-64a161ee4640d-38e79884-425e56e2] to complete...done.
          Created machine_learning_run [gcloud-cli-run-id-01].

        If user want to list all the profiler session capture in Google Cloud Storage bucket (recursively), create a special machine learning run with a special lable `list_existing_sessions_only` as shown below:

        $ gcloud alpha mldiagnostics machine-learning-run create \
          gcloud-cli-run-id-02 --run-group group-gcloud-cli \
          --gcs-path gs://BUCKET_NAME/my-parent-directory \
          --display-name gcloud-cli-run-02 --labels "created_by"="cli" \
          --labels "list_existing_sessions_only"="true" \
          --project=PROJECT_ID \
          --location=LOCATION

        This will create a machine learning run in COMPLETED state without any workload
        details. User can navigate to the profiler list page to see all the
        profiler sessions captured under gs://BUCKET_NAME/my-parent-directory (recursively).
        User can visualize any profiler session by passing the link and share it with others.
        No further update is possible for this machine learning run as it is marked as COMPLETED.
```

### gcloud alpha mldiagnostics machine-learning-run delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MACHINE_LEARNING_RUN_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run delete - delete a machine
        learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run delete
        (MACHINE_LEARNING_RUN : --location=LOCATION) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the machine learning run, run:

        $ gcloud alpha mldiagnostics machine-learning-run delete MACHINE_LEARNING_RUN_ID \
          --location=us-central1 \
          --project=PROJECT_ID

        User will be prompted to confirm the deletion. This command will delete the machine learning run and all its child resources.

        Sample output:
          You are about to delete machine_learning_run [my-run]

          Do you want to continue (Y/n)?  Y

          Delete request issued for: [my-run]
          Waiting for operation [projects/PROJECT_ID/locations/us-central1/operations/operation-1770309647854-64a1655b3ecc2-08de807c-e28f3b16] to complete...done.
          Deleted machine_learning_run [my-run].
```

### gcloud alpha mldiagnostics machine-learning-run describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MACHINE_LEARNING_RUN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the "Sample output" drops the single backquote after the end of the output (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run describe - view the details
        of a machine learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run describe
        (MACHINE_LEARNING_RUN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get details of the machine learning run, run:

        $ gcloud alpha mldiagnostics machine-learning-run describe MACHINE_LEARNING_RUN_ID \
          --location=us-central1 --format json \
          --project=PROJECT_ID

        Sample output:
          {
            "artifacts": {
              "gcsPath": "gs://diagon-prod-data"
            },
            "autoCaptureSettings": {
              "captureType": "SNAPSHOT_OVER_ON_DEMAND",
              "defaultDuration": "10s",
              "deviceTracerLevel": "DEVICE_TRACER_LEVEL_ENABLED",
              "enabled": true,
              "hostTracerLevel": "HOST_TRACER_LEVEL_INFO",
              "maxSessionCountPerEvent": 5,
              "pythonTracerLevel": "PYTHON_TRACER_LEVEL_DISABLED"
            },
            "createTime": "2026-02-05T16:25:28.367865234Z",
            "displayName": "gcloud-cli-run",
            "endTime": "0001-01-01T00:00:00Z",
            "etag": "1f54a7f4-bd25-4f98-a91c-97bfa1c5b7a6",
            "labels": {
              "on_demand_xprof": "enabled"
            },
            "name": "projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run",
            "orchestrator": "GKE",
            "runPhase": "ACTIVE",
            "runSet": "group-gcloud-cli",
            "tools": [
              {
                "xprof": {}
              }
            ],
            "updateTime": "2026-02-05T16:25:28.367865344Z",
            "workloadDetails": {
              "gke": {
                "cluster": "projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-cluster",
                "id": "mldiag-prod-demo-jobset",
                "kind": "JobSet",
                "namespace": "diagon"
              }
            }
          }
```

### gcloud alpha mldiagnostics machine-learning-run list

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run list - list machine
        learning runs

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all machine learning runs, run:

        $ gcloud alpha mldiagnostics machine-learning-run list \
          --location=us-central1 --limit 2

        Sample output:
          ---
          artifacts:
            gcsPath: gs://diagon-prod-data
          createTime: '2026-02-05T16:25:28.367865234Z'
          displayName: updated-gcloud-cli-run
          endTime: '0001-01-01T00:00:00Z'
          etag: 2a9dad60-a18b-4680-b63d-d0e16214713c
          labels:
            on_demand_xprof: enabled
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run
          orchestrator: GKE
          runPhase: ACTIVE
          runSet: group-gcloud-cli
          tools:
          - xprof: {}
          updateTime: '2026-02-05T16:32:35.885684490Z'
          workloadDetails:
            gke:
              cluster: projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-cluster
              id: mldiag-prod-demo-jobset
              kind: JobSet
              namespace: diagon
          ---
          artifacts:
            gcsPath: gs://diagon-prod-data
          configs:
            hardwareConfigs:
              device_type: TPU v5 lite
              devices_per_slice: '8'
              num_slices: '1'
            softwareConfigs:
              framework: JAX
              framework_version: 0.9.0
              libtpu_version: 0.0.34
              xla_flags: default
          createTime: '2026-02-05T11:02:28.961113732Z'
          displayName: demo-run-2026-02-05T11:02:01Z
          endTime: '0001-01-01T00:00:00Z'
          etag: 5ac79afc-1afc-4689-8ccb-06b0c2a5b541
          labels:
            create-tool-mode: regular
            created_by: diagon_sdk
            diagon_sdk_version: 0-5-10
            on_demand_xprof: enabled
          metrics:
            avgHbmUtilization: 0.217357
            avgLatency: 0.502287369s
            avgMfu: 74.8107
            avgStep: 0.082316534s
            avgThroughput: 502.521
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/mldiag-prod-cluster-diagon-jobset-mldiag-prod-demo-jobset-20260205-110201
          orchestrator: GKE
          runPhase: COMPLETED
          runSet: demo-group
          tools:
          - xprof: {}
          updateTime: '2026-02-05T15:50:55.144914944Z'
          workloadDetails:
            gke:
              cluster: projects/PROJECT_ID/locations/us-central1-a/clusters/mldiag-prod-cluster
              id: mldiag-prod-demo-jobset
              kind: JobSet
              labels:
                job-name: mldiag-prod-demo-jobset-tpu-slice-0
                managed-mldiagnostics-gke: 'true'
              namespace: diagon
              parentWorkload: mldiag-prod-demo-jobset-tpu-slice-0
```

### gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling

Adapted (not in the official docs): in this help text, the `start-continuous-profiling` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling
        - start continuous profiling for a machine learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling
        --targets=[TARGETS,...] [--async]
        [--device-tracer-level=DEVICE_TRACER_LEVEL; default="enabled"]
        [--location=LOCATION] [--machine-learning-run=MACHINE_LEARNING_RUN]
        [--xprof-server-port=XPROF_SERVER_PORT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To start continuous profiling on the profiler targets my-node-0 and
    my-node-1 of the machine learning run my-run in us-central1, run:

        $ gcloud alpha mldiagnostics machine-learning-run \
          start-continuous-profiling --machine-learning-run=my-run \
          --location=us-central1 --targets=my-node-0,my-node-1 \
          --project=PROJECT_ID

    To start continuous profiling when the XProf profiler server in your
    workload listens on port 9012, run:

        $ gcloud alpha mldiagnostics machine-learning-run \
          start-continuous-profiling --machine-learning-run=my-run \
          --location=us-central1 --targets=my-node-0 \
          --xprof-server-port=9012 \
          --project=PROJECT_ID

    To list the profiler targets of the machine learning run my-run, run:

        $ gcloud alpha mldiagnostics profiler-target list \
          --machine-learning-run=my-run --location=us-central1 \
          --project=PROJECT_ID
```

### gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling

Adapted (not in the official docs): in this help text, the `stop-continuous-profiling` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling -
        stop continuous profiling for a machine learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling
        (--machine-learning-run=MACHINE_LEARNING_RUN : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop continuous profiling for the machine learning run my-run in
    us-central1, run:

        $ gcloud alpha mldiagnostics machine-learning-run \
          stop-continuous-profiling --machine-learning-run=my-run \
          --location=us-central1 \
          --project=PROJECT_ID
```

### gcloud alpha mldiagnostics machine-learning-run update

Adapted (not in the official docs): in this help text, the `update` example adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `gcloud-cli-run-id-01` example passes the `--gke-cluster-name` value once and names the target project with `--project=PROJECT_ID` (Notes); the `--gcs-path` values name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha mldiagnostics machine-learning-run update - update a machine
        learning run

SYNOPSIS
    gcloud alpha mldiagnostics machine-learning-run update
        (MACHINE_LEARNING_RUN : --location=LOCATION) --etag=ETAG [--async]
        [--display-name=DISPLAY_NAME] [--gcs-path=GCS_PATH]
        [--labels=[LABELS,...]] [--orchestrator=ORCHESTRATOR]
        [--run-group=RUN_GROUP] [--run-phase=RUN_PHASE; default="active"]
        [--tools=[xprof=XPROF]; default="xprof"]
        [--auto-capture-default-duration=AUTO_CAPTURE_DEFAULT_DURATION
          --auto-capture-default-profiler-targets=[AUTO_CAPTURE_DEFAULT_PROFILER_TARGETS,
          ...]
          --auto-capture-device-tracer-level=AUTO_CAPTURE_DEVICE_TRACER_LEVEL
          --auto-capture-enabled
          --auto-capture-host-tracer-level=AUTO_CAPTURE_HOST_TRACER_LEVEL
          --auto-capture-max-session-count-per-event=AUTO_CAPTURE_MAX_SESSION_COUNT_PER_EVENT --auto-capture-python-tracer-level=AUTO_CAPTURE_PYTHON_TRACER_LEVEL --auto-capture-type=AUTO_CAPTURE_TYPE]
        [--configs-hardware=[CONFIGS_HARDWARE,...]
          --configs-software=[CONFIGS_SOFTWARE,...]]
        [--workload-targets=[display-name=DISPLAY-NAME],
          [hostname=HOSTNAME],[instance-id=INSTANCE-ID],[zone=ZONE]
          [--custom-workload-display-name=CUSTOM_WORKLOAD_DISPLAY_NAME
          --custom-workload-id=CUSTOM_WORKLOAD_ID
          : --custom-workload-create-time=CUSTOM_WORKLOAD_CREATE_TIME]
          | --gke-cluster-name=GKE_CLUSTER_NAME --gke-kind=GKE_KIND
          --gke-namespace=GKE_NAMESPACE
          --gke-workload-create-time=GKE_WORKLOAD_CREATE_TIME
          --gke-workload-name=GKE_WORKLOAD_NAME
          | --slurm-cluster-name=SLURM_CLUSTER_NAME --slurm-job-id=SLURM_JOB_ID
          --slurm-job-name=SLURM_JOB_NAME
          --slurm-job-submit-time=SLURM_JOB_SUBMIT_TIME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the machine learning run, run:

        $ gcloud alpha mldiagnostics machine-learning-run update \
          gcloud-cli-run-id-01 --orchestrator gke \
          --run-group group-gcloud-cli --tools xprof \
          --gcs-path gs://BUCKET_NAME \
          --display-name gcloud-cli-run \
          --gke-cluster-name \
          projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster --project=PROJECT_ID --gke-namespace diagon \
            --gke-workload-name mldiag-prod-demo-jobset --gke-kind JobSet \
            --gke-workload-create-time 2026-02-20T06:00:00Z \
            --labels "created_by"="cli" --run-phase COMPLETED \
            --etag "1f54a7f4-bd25-4f98-a91c-97bfa1c5b7a6" \
            --auto-capture-enabled --auto-capture-default-duration 10s \
            --auto-capture-type snapshot-over-on-demand \
            --auto-capture-host-tracer-level host-tracer-level-info \
            --auto-capture-device-tracer-level device-tracer-level-enabled \
            --auto-capture-python-tracer-level \
            python-tracer-level-disabled \
            --auto-capture-max-session-count-per-event 5 \
            --location=LOCATION

        Update command support only full update (partial update is not supported). Hence, user
        should get the existing metadata of the ML run using get/list command and modify
        required fields. User need to pass latest `etag` for ML Run to ensure latest ML Run
        details were read before the update operation.

        Sample output:
          Request issued for: [my-run]
          Waiting for operation [projects/PROJECT_ID/locations/us-central1/operations/operation-1770309155834-64a1638604a06-34b8ba32-966d4a8f] to complete...done.
          Updated machine_learning_run [my-run].
          artifacts:
            gcsPath: gs://diagon-prod-data
          autoCaptureSettings:
            captureType: SNAPSHOT_OVER_ON_DEMAND
            defaultDuration: 10s
            deviceTracerLevel: DEVICE_TRACER_LEVEL_ENABLED
            enabled: true
            hostTracerLevel: HOST_TRACER_LEVEL_INFO
            maxSessionCountPerEvent: 5
            pythonTracerLevel: PYTHON_TRACER_LEVEL_DISABLED
          createTime: '2026-02-05T16:25:28.367865234Z'
          displayName: updated-gcloud-cli-run
          endTime: '0001-01-01T00:00:00Z'
          etag: 2a9dad60-a18b-4680-b63d-d0e16214713c
          labels:
            on_demand_xprof: enabled
          name: projects/PROJECT_ID/locations/us-central1/machineLearningRuns/my-run
          orchestrator: GKE
          runPhase: COMPLETED
          runSet: group-gcloud-cli
          tools:
          - xprof: {}
          updateTime: '2026-02-05T16:32:35.885684490Z'
          workloadDetails:
            gke:
              cluster: projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-cluster
              id: mldiag-prod-demo-jobset
              kind: JobSet
              namespace: diagon
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha mldiagnostics machine-learning-run create` | `MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--display-name=DISPLAY_NAME` | FLAGS | Display name for the run. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gcs-path=GCS_PATH` | FLAGS | The Cloud Storage path where the artifacts of the run are stored. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--labels=[LABELS,...]` | FLAGS | Any custom labels for this run Example: type:workload, type:simulation etc. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--orchestrator=ORCHESTRATOR` | FLAGS | The orchestrator used for the run. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--run-group=RUN_GROUP` | FLAGS | Allows grouping of similar runs. \* Helps improve UI rendering performance. \* Allows comparing similar runs via fast filters. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--run-phase=RUN_PHASE` | FLAGS | RunPhase defines the phase of the run. Default: "active". |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--tools=[xprof=XPROF]` | FLAGS | List of tools enabled for this run. Default: "xprof". |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-default-duration=AUTO_CAPTURE_DEFAULT_DURATION` | FLAGS | Default duration for on-demand profiler session during auto-capture. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-default-profiler-targets=[AUTO_CAPTURE_DEFAULT_PROFILER_TARGETS,...]` | FLAGS | Targets actively being profiled. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-device-tracer-level=AUTO_CAPTURE_DEVICE_TRACER_LEVEL` | FLAGS | The device tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-enabled` | FLAGS | Enable auto-capture for the Machine Learning Run. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-host-tracer-level=AUTO_CAPTURE_HOST_TRACER_LEVEL` | FLAGS | The host tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-max-session-count-per-event=AUTO_CAPTURE_MAX_SESSION_COUNT_PER_EVENT` | FLAGS | Max number of profiler sessions per monitored event. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-python-tracer-level=AUTO_CAPTURE_PYTHON_TRACER_LEVEL` | FLAGS | The python tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--auto-capture-type=AUTO_CAPTURE_TYPE` | FLAGS | Capture type for profiler session. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--configs-hardware=[CONFIGS_HARDWARE,...]` | FLAGS | Hardware configs. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--configs-software=[CONFIGS_SOFTWARE,...]` | FLAGS | Software configs. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--workload-targets=[display-name=DISPLAY-NAME],[hostname=HOSTNAME],[instance-id=INSTANCE-ID],[zone=ZONE]` | FLAGS | List of targets/hosts associated with the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--custom-workload-display-name=CUSTOM_WORKLOAD_DISPLAY_NAME` | FLAGS | The display name of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--custom-workload-id=CUSTOM_WORKLOAD_ID` | FLAGS | The identifier of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--custom-workload-create-time=CUSTOM_WORKLOAD_CREATE_TIME` | FLAGS | The create timestamp of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gke-cluster-name=GKE_CLUSTER_NAME` | FLAGS | The cluster of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gke-kind=GKE_KIND` | FLAGS | The kind of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gke-namespace=GKE_NAMESPACE` | FLAGS | The namespace of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gke-workload-create-time=GKE_WORKLOAD_CREATE_TIME` | FLAGS | The create timestamp of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--gke-workload-name=GKE_WORKLOAD_NAME` | FLAGS | The identifier of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--slurm-cluster-name=SLURM_CLUSTER_NAME` | FLAGS | The cluster of the slurm job. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--slurm-job-id=SLURM_JOB_ID` | FLAGS | The identifier of the slurm job. |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--slurm-job-name=SLURM_JOB_NAME` | FLAGS | The display name of the slurm job (job\_name). |
| `gcloud alpha mldiagnostics machine-learning-run create` | `--slurm-job-submit-time=SLURM_JOB_SUBMIT_TIME` | FLAGS | The time when the slurm job was submitted. |
| `gcloud alpha mldiagnostics machine-learning-run delete` | `MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics machine-learning-run delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics machine-learning-run delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics machine-learning-run delete` | `--force` | FLAGS | If force=false and if a user tries to delete an ml run resource that still has child resources (e.g., ProfilerTarget), the request should fail with a FAILED\_PRECONDITION error. |
| `gcloud alpha mldiagnostics machine-learning-run describe` | `MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics machine-learning-run describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha mldiagnostics machine-learning-run list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--targets=[TARGETS,...]` | REQUIRED FLAGS | IDs of the profilerTargets or fully qualified identifiers for the profilerTargets. |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--device-tracer-level=DEVICE_TRACER_LEVEL` | OPTIONAL FLAGS | Device tracer level for the session. Default: "enabled". |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[machine-learning-run, targets\], provides fallback value for resource location attribute. |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--machine-learning-run=MACHINE_LEARNING_RUN` | OPTIONAL FLAGS | For resources \[machine-learning-run, targets\], provides fallback value for resource machine-learning-run attribute. |
| `gcloud alpha mldiagnostics machine-learning-run start-continuous-profiling` | `--xprof-server-port=XPROF_SERVER_PORT` | OPTIONAL FLAGS | Port of the XProf profiler server that runs in your workload on each profiler target. |
| `gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling` | `--machine-learning-run=MACHINE_LEARNING_RUN` | REQUIRED FLAGS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics machine-learning-run stop-continuous-profiling` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `MACHINE_LEARNING_RUN` | POSITIONAL ARGUMENTS | ID of the machine\_learning\_run or fully qualified identifier for the machine\_learning\_run. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the machine\_learning\_run resource. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--etag=ETAG` | REQUIRED FLAGS | ETag for the run. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name for the run. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gcs-path=GCS_PATH` | OPTIONAL FLAGS | The Cloud Storage path where the artifacts of the run are stored. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Any custom labels for this run Example: type:workload, type:simulation etc. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--orchestrator=ORCHESTRATOR` | OPTIONAL FLAGS | The orchestrator used for the run. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--run-group=RUN_GROUP` | OPTIONAL FLAGS | Allows grouping of similar runs. \* Helps improve UI rendering performance. \* Allows comparing similar runs via fast filters. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--run-phase=RUN_PHASE` | OPTIONAL FLAGS | RunPhase defines the phase of the run. Default: "active". |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--tools=[xprof=XPROF]` | OPTIONAL FLAGS | List of tools enabled for this run. Default: "xprof". |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-default-duration=AUTO_CAPTURE_DEFAULT_DURATION` | OPTIONAL FLAGS | Default duration for on-demand profiler session during auto-capture. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-default-profiler-targets=[AUTO_CAPTURE_DEFAULT_PROFILER_TARGETS,...]` | OPTIONAL FLAGS | Targets actively being profiled. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-device-tracer-level=AUTO_CAPTURE_DEVICE_TRACER_LEVEL` | OPTIONAL FLAGS | The device tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-enabled` | OPTIONAL FLAGS | Enable auto-capture for the Machine Learning Run. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-host-tracer-level=AUTO_CAPTURE_HOST_TRACER_LEVEL` | OPTIONAL FLAGS | The host tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-max-session-count-per-event=AUTO_CAPTURE_MAX_SESSION_COUNT_PER_EVENT` | OPTIONAL FLAGS | Max number of profiler sessions per monitored event. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-python-tracer-level=AUTO_CAPTURE_PYTHON_TRACER_LEVEL` | OPTIONAL FLAGS | The python tracer level for the profiler session activity. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--auto-capture-type=AUTO_CAPTURE_TYPE` | OPTIONAL FLAGS | Capture type for profiler session. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--configs-hardware=[CONFIGS_HARDWARE,...]` | OPTIONAL FLAGS | Hardware configs. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--configs-software=[CONFIGS_SOFTWARE,...]` | OPTIONAL FLAGS | Software configs. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--workload-targets=[display-name=DISPLAY-NAME],[hostname=HOSTNAME],[instance-id=INSTANCE-ID],[zone=ZONE]` | OPTIONAL FLAGS | List of targets/hosts associated with the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--custom-workload-display-name=CUSTOM_WORKLOAD_DISPLAY_NAME` | OPTIONAL FLAGS | The display name of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--custom-workload-id=CUSTOM_WORKLOAD_ID` | OPTIONAL FLAGS | The identifier of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--custom-workload-create-time=CUSTOM_WORKLOAD_CREATE_TIME` | OPTIONAL FLAGS | The create timestamp of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gke-cluster-name=GKE_CLUSTER_NAME` | OPTIONAL FLAGS | The cluster of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gke-kind=GKE_KIND` | OPTIONAL FLAGS | The kind of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gke-namespace=GKE_NAMESPACE` | OPTIONAL FLAGS | The namespace of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gke-workload-create-time=GKE_WORKLOAD_CREATE_TIME` | OPTIONAL FLAGS | The create timestamp of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--gke-workload-name=GKE_WORKLOAD_NAME` | OPTIONAL FLAGS | The identifier of the workload. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--slurm-cluster-name=SLURM_CLUSTER_NAME` | OPTIONAL FLAGS | The cluster of the slurm job. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--slurm-job-id=SLURM_JOB_ID` | OPTIONAL FLAGS | The identifier of the slurm job. |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--slurm-job-name=SLURM_JOB_NAME` | OPTIONAL FLAGS | The display name of the slurm job (job\_name). |
| `gcloud alpha mldiagnostics machine-learning-run update` | `--slurm-job-submit-time=SLURM_JOB_SUBMIT_TIME` | OPTIONAL FLAGS | The time when the slurm job was submitted. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `start-continuous-profiling` / `stop-continuous-profiling` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MACHINE_LEARNING_RUN_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: the `gcloud-cli-run-id-01` examples of `gcloud alpha mldiagnostics machine-learning-run create` and `update` repeat the value of `--gke-cluster-name` (`projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster` twice), so gcloud 593.0.0 rejects the second one ("unrecognized arguments: projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster"); this page passes the cluster once (Adapted). With the second copy removed, nothing else names the project of the run, so this page also adds `--project=PROJECT_ID` (the project of the cluster path in the same example), as for the other examples of commands that change resources.
- Corrected from the official docs: the `create` and `update` examples (`--gcs-path`) and the description of the second `create` example name Cloud Storage buckets with fixed names (`gs://diagon-prod-data-bucket`, `gs://diagon-prod-data-bucket/my-parent-directory`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Corrected from the official docs: the "Sample output" of the `describe` example ends with a line that holds a single backquote. In `surface/mldiagnostics/machine_learning_run/describe.yaml` of Google Cloud CLI 593.0.0, that line follows the line of three backquotes that closes the sample, so it is not part of the output; this page drops it (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/mldiagnostics/machine-learning-run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
