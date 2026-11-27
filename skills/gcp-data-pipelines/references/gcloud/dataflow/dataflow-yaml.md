---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/yaml
---

# gcloud dataflow yaml

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataflow yaml run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow yaml run - runs a job from the specified path

SYNOPSIS
    gcloud dataflow yaml run JOB_NAME
        (--yaml-pipeline=YAML_PIPELINE
          | --yaml-pipeline-file=YAML_PIPELINE_FILE)
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--jinja-variables=JSON_OBJECT]
        [--launcher-machine-type=LAUNCHER_MACHINE_TYPE]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS]
        [--pipeline-options=[OPTIONS=VALUE;OPTION=VALUE,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Runs a job from the specified YAML description or Cloud Storage path.

EXAMPLES
    To run a job from YAML, run:

        $ gcloud dataflow yaml run JOB_NAME_ID \
            --yaml-pipeline-file=gs://yaml-path --region=europe-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_NAME
        Unique name to assign to the job.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --yaml-pipeline=YAML_PIPELINE
          Inline definition of the YAML pipeline to run.

       --yaml-pipeline-file=YAML_PIPELINE_FILE
          Path of a file defining the YAML pipeline to run. (Must be a local
          file or a URL beginning with 'gs://'.)

OPTIONAL FLAGS
     --additional-experiments=[ADDITIONAL_EXPERIMENTS,...]
        Additional experiments to pass to the job. Example:
        --additional-experiments=experiment1,experiment2=value2

     --additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]
        Additional pipeline options to pass to the job. Example:
        --additional-pipeline-options=option1=value1,option2=value2 For a list
        of available options, see the Dataflow reference:
        https://cloud.google.com/dataflow/docs/reference/pipeline-options

     --additional-user-labels=[ADDITIONAL_USER_LABELS,...]
        Additional user labels to pass to the job. Example:
        --additional-user-labels='key1=value1,key2=value2'

     --dataflow-kms-key=DATAFLOW_KMS_KEY
        Cloud KMS key to protect the job resources.

     --disable-public-ips
        If specified, Cloud Dataflow workers will not use public IP addresses.
        Overrides the default dataflow/disable_public_ips property value for
        this command invocation.

     --enable-streaming-engine
        Enable Streaming Engine for the streaming job. Overrides the default
        dataflow/enable_streaming_engine property value for this command
        invocation.

     --jinja-variables=JSON_OBJECT
        Jinja2 variables to be used in reifying the yaml.

     --launcher-machine-type=LAUNCHER_MACHINE_TYPE
        The machine type to use for launching the job. If not set, Dataflow
        will select a default machine type.

     --max-workers=MAX_WORKERS
        Maximum number of workers to run.

     --network=NETWORK
        Compute Engine network for launching worker instances to run the
        pipeline. If not set, the default network is used.

     --num-workers=NUM_WORKERS
        Initial number of workers to use.

     --pipeline-options=[OPTIONS=VALUE;OPTION=VALUE,...]
        (DEPRECATED) Pipeline options to pass to the job.

        The --pipeline-options flag is deprecated. Pipeline options should be
        passed using --additional-pipeline-options flag.

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

     --service-account-email=SERVICE_ACCOUNT_EMAIL
        Service account to run the workers as.

     --staging-location=STAGING_LOCATION
        Google Cloud Storage location to stage local files. If not set,
        defaults to the value for --temp-location.(Must be a URL beginning with
        'gs://'.)

     --subnetwork=SUBNETWORK
        Compute Engine subnetwork for launching worker instances to run the
        pipeline. If not set, the default subnetwork is used.

     --temp-location=TEMP_LOCATION
        Google Cloud Storage location to stage temporary files. If not set,
        defaults to the value for --staging-location.(Must be a URL beginning
        with 'gs://'.)

     --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION
        Google Cloud Storage location of the YAML template to run. (Must be a
        URL beginning with 'gs://'.)

     --worker-machine-type=WORKER_MACHINE_TYPE
        Type of machine to use for workers. Defaults to server-specified.

     --[no-]update
        Specify this flag to update a streaming job. Use --update to enable and
        --no-update to disable.

     --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]
        Transform name mappings for the streaming update job.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow yaml run
```

### gcloud beta dataflow yaml run

```text
NAME
    gcloud beta dataflow yaml run - runs a job from the specified path

SYNOPSIS
    gcloud beta dataflow yaml run JOB_NAME
        (--yaml-pipeline=YAML_PIPELINE
          | --yaml-pipeline-file=YAML_PIPELINE_FILE)
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--jinja-variables=JSON_OBJECT]
        [--launcher-machine-type=LAUNCHER_MACHINE_TYPE]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS]
        [--pipeline-options=[OPTIONS=VALUE;OPTION=VALUE,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataflow yaml run` | `JOB_NAME` | POSITIONAL ARGUMENTS | Unique name to assign to the job. |
| `gcloud dataflow yaml run` | `--yaml-pipeline=YAML_PIPELINE` | REQUIRED FLAGS | Inline definition of the YAML pipeline to run. |
| `gcloud dataflow yaml run` | `--yaml-pipeline-file=YAML_PIPELINE_FILE` | REQUIRED FLAGS | Path of a file defining the YAML pipeline to run. |
| `gcloud dataflow yaml run` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | OPTIONAL FLAGS | Additional experiments to pass to the job. |
| `gcloud dataflow yaml run` | `--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]` | OPTIONAL FLAGS | Additional pipeline options to pass to the job. |
| `gcloud dataflow yaml run` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | OPTIONAL FLAGS | Additional user labels to pass to the job. |
| `gcloud dataflow yaml run` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | OPTIONAL FLAGS | Cloud KMS key to protect the job resources. |
| `gcloud dataflow yaml run` | `--disable-public-ips` | OPTIONAL FLAGS | If specified, Cloud Dataflow workers will not use public IP addresses. |
| `gcloud dataflow yaml run` | `--enable-streaming-engine` | OPTIONAL FLAGS | Enable Streaming Engine for the streaming job. |
| `gcloud dataflow yaml run` | `--jinja-variables=JSON_OBJECT` | OPTIONAL FLAGS | Jinja2 variables to be used in reifying the yaml. |
| `gcloud dataflow yaml run` | `--launcher-machine-type=LAUNCHER_MACHINE_TYPE` | OPTIONAL FLAGS | The machine type to use for launching the job. |
| `gcloud dataflow yaml run` | `--max-workers=MAX_WORKERS` | OPTIONAL FLAGS | Maximum number of workers to run. |
| `gcloud dataflow yaml run` | `--network=NETWORK` | OPTIONAL FLAGS | Compute Engine network for launching worker instances to run the pipeline. |
| `gcloud dataflow yaml run` | `--num-workers=NUM_WORKERS` | OPTIONAL FLAGS | Initial number of workers to use. |
| `gcloud dataflow yaml run` | `--pipeline-options=[OPTIONS=VALUE;OPTION=VALUE,...]` | OPTIONAL FLAGS | (DEPRECATED) Pipeline options to pass to the job. |
| `gcloud dataflow yaml run` | `--region=REGION_ID` | OPTIONAL FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow yaml run` | `--service-account-email=SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Service account to run the workers as. |
| `gcloud dataflow yaml run` | `--staging-location=STAGING_LOCATION` | OPTIONAL FLAGS | Google Cloud Storage location to stage local files. |
| `gcloud dataflow yaml run` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Compute Engine subnetwork for launching worker instances to run the pipeline. |
| `gcloud dataflow yaml run` | `--temp-location=TEMP_LOCATION` | OPTIONAL FLAGS | Google Cloud Storage location to stage temporary files. |
| `gcloud dataflow yaml run` | `--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION` | OPTIONAL FLAGS | Google Cloud Storage location of the YAML template to run. |
| `gcloud dataflow yaml run` | `--worker-machine-type=WORKER_MACHINE_TYPE` | OPTIONAL FLAGS | Type of machine to use for workers. |
| `gcloud dataflow yaml run` | `--[no-]update` | OPTIONAL FLAGS | Specify this flag to update a streaming job. |
| `gcloud dataflow yaml run` | `--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]` | OPTIONAL FLAGS | Transform name mappings for the streaming update job. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`JOB_NAME_ID`), also in their descriptions.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud dataflow yaml run --pipeline-options`: "The --pipeline-options flag is deprecated. Pipeline options should be passed using --additional-pipeline-options flag.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/yaml (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
