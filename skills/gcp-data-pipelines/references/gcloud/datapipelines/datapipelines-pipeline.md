---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/datapipelines/pipeline
---

# gcloud datapipelines pipeline

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta datapipelines pipeline create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline create - creates Data Pipelines Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline create (PIPELINE : --region=REGION)
        --pipeline-type=PIPELINE_TYPE
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY]
        [--dataflow-service-account-email=DATAFLOW_SERVICE_ACCOUNT_EMAIL]
        [--disable-public-ips] [--display-name=DISPLAY_NAME]
        [--enable-streaming-engine] [--flexrs-goal=FLEXRS_GOAL]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--schedule=SCHEDULE]
        [--scheduler-service-account-email=SCHEDULER_SERVICE_ACCOUNT_EMAIL]
        [--subnetwork=SUBNETWORK] [--temp-location=TEMP_LOCATION]
        [--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION]
        [--template-type=TEMPLATE_TYPE; default="FLEX"] [--time-zone=TIME_ZONE]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...] --[no-]update]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a BATCH Data Pipeline PIPELINE_NAME in project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline create PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1 --pipeline-type=BATCH \
             --template-file-gcs-location='gs://path_to_template_file' \
             --parameters=inputFile="gs://path_to_input_file",output="gs://path_to_output_file" --schedule="0 * * * *" \
             --temp-location="gs://path_to_temp_location"
```

### gcloud beta datapipelines pipeline delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline delete - delete Data Pipelines Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline delete (PIPELINE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Data Pipeline PIPELINE_NAME of project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline delete PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1
```

### gcloud beta datapipelines pipeline describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline describe - describe Data Pipelines
        Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline describe (PIPELINE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Data Pipeline PIPELINE_NAME of project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline describe PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1
```

### gcloud beta datapipelines pipeline job list

```text
NAME
    gcloud beta datapipelines pipeline job list - list Jobs within a pipeline
        in a specific project and region

SYNOPSIS
    gcloud beta datapipelines pipeline job list
        (--pipeline=PIPELINE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all the jobs within a pipeline pipeline-1 in project project-1 and
    region us-central1, run:

        $ gcloud beta datapipelines pipeline job list \
             --pipeline=pipeline-1 --project=project-1 --region=us-central1
```

### gcloud beta datapipelines pipeline list

```text
NAME
    gcloud beta datapipelines pipeline list - list Pipelines in a project and
        location

SYNOPSIS
    gcloud beta datapipelines pipeline list --region=REGION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all the Data Pipelines for project example in region us-central1,
    run:

        $ gcloud beta datapipelines pipeline list --project=example \
             --region=us-central1
```

### gcloud beta datapipelines pipeline run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline run - run Data Pipelines Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline run (PIPELINE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run a Data Pipeline PIPELINE_NAME of project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline run PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1
```

### gcloud beta datapipelines pipeline stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline stop - stop Data Pipelines Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline stop (PIPELINE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop a Data Pipeline PIPELINE_NAME of project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline stop PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1
```

### gcloud beta datapipelines pipeline update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta datapipelines pipeline update - updates a Data Pipelines
        Pipeline

SYNOPSIS
    gcloud beta datapipelines pipeline update (PIPELINE : --region=REGION)
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY]
        [--dataflow-service-account-email=DATAFLOW_SERVICE_ACCOUNT_EMAIL]
        [--disable-public-ips] [--display-name=DISPLAY_NAME]
        [--enable-streaming-engine] [--flexrs-goal=FLEXRS_GOAL]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--schedule=SCHEDULE]
        [--scheduler-service-account-email=SCHEDULER_SERVICE_ACCOUNT_EMAIL]
        [--subnetwork=SUBNETWORK] [--temp-location=TEMP_LOCATION]
        [--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION]
        [--template-type=TEMPLATE_TYPE; default="FLEX"] [--time-zone=TIME_ZONE]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...] --[no-]update]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a Data Pipeline PIPELINE_NAME of project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta datapipelines pipeline update abc PIPELINE_NAME \
             --project=PROJECT_ID --region=us-central1 --display-name="new_name"
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta datapipelines pipeline create` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline create` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline create` | `--pipeline-type=PIPELINE_TYPE` | REQUIRED FLAGS | Type of the pipeline. |
| `gcloud beta datapipelines pipeline create` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | OPTIONAL FLAGS | Default experiment flags for the job. |
| `gcloud beta datapipelines pipeline create` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | OPTIONAL FLAGS | Default user labels to be specified for the job. |
| `gcloud beta datapipelines pipeline create` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | OPTIONAL FLAGS | Default Cloud KMS key to protect the job resources. |
| `gcloud beta datapipelines pipeline create` | `--dataflow-service-account-email=DATAFLOW_SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Default service account to run the dataflow workers as. |
| `gcloud beta datapipelines pipeline create` | `--disable-public-ips` | OPTIONAL FLAGS | Specifies that Cloud Dataflow workers must not use public IP addresses by default. |
| `gcloud beta datapipelines pipeline create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the Data Pipelines pipeline. |
| `gcloud beta datapipelines pipeline create` | `--enable-streaming-engine` | OPTIONAL FLAGS | Specifies that enabling Streaming Engine for the job by default. |
| `gcloud beta datapipelines pipeline create` | `--flexrs-goal=FLEXRS_GOAL` | OPTIONAL FLAGS | FlexRS goal for the flex template job. |
| `gcloud beta datapipelines pipeline create` | `--max-workers=MAX_WORKERS` | OPTIONAL FLAGS | Maximum number of workers to run by default. |
| `gcloud beta datapipelines pipeline create` | `--network=NETWORK` | OPTIONAL FLAGS | Default Compute Engine network for launching instances to run your pipeline. |
| `gcloud beta datapipelines pipeline create` | `--num-workers=NUM_WORKERS` | OPTIONAL FLAGS | Initial number of workers to run by default. |
| `gcloud beta datapipelines pipeline create` | `--parameters=[PARAMETERS,...]` | OPTIONAL FLAGS | User defined parameters for the template. |
| `gcloud beta datapipelines pipeline create` | `--schedule=SCHEDULE` | OPTIONAL FLAGS | Unix-cron format of the schedule for scheduling recurrent jobs. |
| `gcloud beta datapipelines pipeline create` | `--scheduler-service-account-email=SCHEDULER_SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Default service account used by the Cloud Scheduler job for launching jobs. |
| `gcloud beta datapipelines pipeline create` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Default Compute Engine subnetwork for launching instances to run your pipeline. |
| `gcloud beta datapipelines pipeline create` | `--temp-location=TEMP_LOCATION` | OPTIONAL FLAGS | Default Google Cloud Storage location to stage temporary files. |
| `gcloud beta datapipelines pipeline create` | `--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION` | OPTIONAL FLAGS | Location of the template file or container spec file in Google Cloud Storage. |
| `gcloud beta datapipelines pipeline create` | `--template-type=TEMPLATE_TYPE` | OPTIONAL FLAGS | Type of the template. Default: "FLEX". |
| `gcloud beta datapipelines pipeline create` | `--time-zone=TIME_ZONE` | OPTIONAL FLAGS | Timezone ID. |
| `gcloud beta datapipelines pipeline create` | `--worker-machine-type=WORKER_MACHINE_TYPE` | OPTIONAL FLAGS | Default type of machine to use for workers. |
| `gcloud beta datapipelines pipeline create` | `--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]` | OPTIONAL FLAGS | Transform name mappings for the streaming update job. |
| `gcloud beta datapipelines pipeline create` | `--[no-]update` | OPTIONAL FLAGS | Set this to true for streaming update jobs. |
| `gcloud beta datapipelines pipeline create` | `--worker-region=WORKER_REGION` | OPTIONAL FLAGS | Default Compute Engine region in which worker processing will occur. |
| `gcloud beta datapipelines pipeline create` | `--worker-zone=WORKER_ZONE` | OPTIONAL FLAGS | Default Compute Engine zone in which worker processing will occur. |
| `gcloud beta datapipelines pipeline delete` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline describe` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline job list` | `--pipeline=PIPELINE` | REQUIRED FLAGS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline job list` | `--region=REGION` | REQUIRED FLAGS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline job list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta datapipelines pipeline job list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta datapipelines pipeline job list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta datapipelines pipeline job list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta datapipelines pipeline job list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta datapipelines pipeline list` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud beta datapipelines pipeline list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta datapipelines pipeline list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta datapipelines pipeline list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta datapipelines pipeline list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta datapipelines pipeline list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta datapipelines pipeline run` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline run` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline stop` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline stop` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline update` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud beta datapipelines pipeline update` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the pipeline. |
| `gcloud beta datapipelines pipeline update` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | FLAGS | Default experiment flags for the job. |
| `gcloud beta datapipelines pipeline update` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | FLAGS | Default user labels to be specified for the job. |
| `gcloud beta datapipelines pipeline update` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | FLAGS | Default Cloud KMS key to protect the job resources. |
| `gcloud beta datapipelines pipeline update` | `--dataflow-service-account-email=DATAFLOW_SERVICE_ACCOUNT_EMAIL` | FLAGS | Default service account to run the dataflow workers as. |
| `gcloud beta datapipelines pipeline update` | `--disable-public-ips` | FLAGS | Specifies that Cloud Dataflow workers must not use public IP addresses by default. |
| `gcloud beta datapipelines pipeline update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the Data Pipelines pipeline. |
| `gcloud beta datapipelines pipeline update` | `--enable-streaming-engine` | FLAGS | Specifies that enabling Streaming Engine for the job by default. |
| `gcloud beta datapipelines pipeline update` | `--flexrs-goal=FLEXRS_GOAL` | FLAGS | FlexRS goal for the flex template job. |
| `gcloud beta datapipelines pipeline update` | `--max-workers=MAX_WORKERS` | FLAGS | Maximum number of workers to run by default. |
| `gcloud beta datapipelines pipeline update` | `--network=NETWORK` | FLAGS | Default Compute Engine network for launching instances to run your pipeline. |
| `gcloud beta datapipelines pipeline update` | `--num-workers=NUM_WORKERS` | FLAGS | Initial number of workers to run by default. |
| `gcloud beta datapipelines pipeline update` | `--parameters=[PARAMETERS,...]` | FLAGS | User defined parameters for the template. |
| `gcloud beta datapipelines pipeline update` | `--schedule=SCHEDULE` | FLAGS | Unix-cron format of the schedule for scheduling recurrent jobs. |
| `gcloud beta datapipelines pipeline update` | `--scheduler-service-account-email=SCHEDULER_SERVICE_ACCOUNT_EMAIL` | FLAGS | Default service account used by the Cloud Scheduler job for launching jobs. |
| `gcloud beta datapipelines pipeline update` | `--subnetwork=SUBNETWORK` | FLAGS | Default Compute Engine subnetwork for launching instances to run your pipeline. |
| `gcloud beta datapipelines pipeline update` | `--temp-location=TEMP_LOCATION` | FLAGS | Default Google Cloud Storage location to stage temporary files. |
| `gcloud beta datapipelines pipeline update` | `--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION` | FLAGS | Location of the template file or container spec file in Google Cloud Storage. |
| `gcloud beta datapipelines pipeline update` | `--template-type=TEMPLATE_TYPE` | FLAGS | Type of the template. Default: "FLEX". |
| `gcloud beta datapipelines pipeline update` | `--time-zone=TIME_ZONE` | FLAGS | Timezone ID. |
| `gcloud beta datapipelines pipeline update` | `--worker-machine-type=WORKER_MACHINE_TYPE` | FLAGS | Default type of machine to use for workers. |
| `gcloud beta datapipelines pipeline update` | `--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]` | FLAGS | Transform name mappings for the streaming update job. |
| `gcloud beta datapipelines pipeline update` | `--[no-]update` | FLAGS | Set this to true for streaming update jobs. |
| `gcloud beta datapipelines pipeline update` | `--worker-region=WORKER_REGION` | FLAGS | Default Compute Engine region in which worker processing will occur. |
| `gcloud beta datapipelines pipeline update` | `--worker-zone=WORKER_ZONE` | FLAGS | Default Compute Engine zone in which worker processing will occur. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `run` / `stop` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Extra argument: the `gcloud beta datapipelines pipeline update abc PIPELINE_NAME` example passes two positional arguments, but the SYNOPSIS takes one (`PIPELINE`); gcloud 593.0.0 rejects the second ("unrecognized arguments: PIPELINE_NAME"). Pass only the ID of the pipeline.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/datapipelines/pipeline (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
