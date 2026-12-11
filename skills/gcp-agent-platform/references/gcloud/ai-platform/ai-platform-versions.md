---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/versions
---

# gcloud ai-platform versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai-platform versions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL`), also in its description; the YAML example in the `--config` description names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions create - create a new AI Platform version

SYNOPSIS
    gcloud ai-platform versions create VERSION --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]] [--async] [--config=CONFIG]
        [--description=DESCRIPTION] [--framework=FRAMEWORK]
        [--labels=[KEY=VALUE,...]] [--machine-type=MACHINE_TYPE]
        [--origin=ORIGIN] [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--staging-bucket=STAGING_BUCKET]
        [--max-nodes=MAX_NODES
          --metric-targets=[METRIC-NAME=TARGET,...] --min-nodes=MIN_NODES]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new version of an AI Platform model.

    For more details on managing AI Platform models and versions see
    https://cloud.google.com/ai-platform/prediction/docs/managing-models-jobs

EXAMPLES
    To create an AI Platform version model with the version ID 'versionId' and
    with the name 'MODEL', run:

        $ gcloud ai-platform versions create versionId --model=MODEL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the model version.

REQUIRED FLAGS
     --model=MODEL
        Name of the model.

OPTIONAL FLAGS
     --accelerator=[count=COUNT],[type=TYPE]
        Manage the accelerator config for GPU serving. When deploying a model
        with Compute Engine Machine Types, a GPU accelerator may also be
        selected.

         type
            The type of the accelerator. Choices are 'nvidia-tesla-a100',
            'nvidia-tesla-k80', 'nvidia-tesla-p100', 'nvidia-tesla-p4',
            'nvidia-tesla-t4', 'nvidia-tesla-v100'.

         count
            The number of accelerators to attach to each machine running the
            job. If not specified, the default value is 1. Your model must be
            specially designed to accommodate more than 1 accelerator per
            machine. To configure how many replicas your model has, set the
            manualScaling or autoScaling parameters.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --config=CONFIG
        Path to a YAML configuration file containing configuration parameters
        for the Version
        (https://cloud.google.com/ai-platform/prediction/docs/reference/rest/v1/projects.models.versions)
        to create.

        The file is in YAML format. Note that not all attributes of a version
        are configurable; available attributes (with example values) are:

            description: A free-form description of the version.
            deploymentUri: gs://BUCKET_NAME/path/to/source
            runtimeVersion: '2.1'
            #  Set only one of either manualScaling or autoScaling.
            manualScaling:
              nodes: 10  # The number of nodes to allocate for this model.
            autoScaling:
              minNodes: 0  # The minimum number of nodes to allocate for this model.
            labels:
              user-defined-key: user-defined-value

        The name of the version must always be specified via the required
        VERSION argument.

        Only one of manualScaling or autoScaling can be specified. If both are
        specified in same yaml file an error will be returned.

        If an option is specified both in the configuration file and via
        command-line arguments, the command-line arguments override the
        configuration file.

     --description=DESCRIPTION
        Description of the version.

     --framework=FRAMEWORK
        ML framework used to train this version of the model. If not specified,
        defaults to 'tensorflow'. FRAMEWORK must be one of: scikit-learn,
        tensorflow, xgboost.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --machine-type=MACHINE_TYPE
        Type of machine on which to serve the model. Currently only applies to
        online prediction. For available machine types, see
        https://cloud.google.com/ai-platform/prediction/docs/machine-types-online-prediction#available_machine_types.

     --origin=ORIGIN
        Location of model/ "directory" (see
        https://cloud.google.com/ai-platform/prediction/docs/deploying-models#upload-model).

        This overrides deploymentUri in the --config file. If this flag is not
        passed, deploymentUri must be specified in the file from --config.

        Can be a Cloud Storage (gs://) path or local file path (no prefix). In
        the latter case the files will be uploaded to Cloud Storage and a
        --staging-bucket argument is required.

     --python-version=PYTHON_VERSION
        Version of Python used when creating the version. Choices are 3.7, 3.5,
        and 2.7. However, this value must be compatible with the chosen runtime
        version for the job.

        Must be used with a compatible runtime version:

        * 3.7 is compatible with runtime versions 1.15 and later.
        * 3.5 is compatible with runtime versions 1.4 through 1.14.
        * 2.7 is compatible with runtime versions 1.15 and earlier.

     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

     --runtime-version=RUNTIME_VERSION
        AI Platform runtime version for this job. Must be specified unless
        --master-image-uri is specified instead. It is defined in documentation
        along with the list of supported versions:
        https://cloud.google.com/ai-platform/prediction/docs/runtime-version-list

     --staging-bucket=STAGING_BUCKET
        Bucket in which to stage training archives.

        Required only if a file upload is necessary (that is, other flags
        include local paths) and no other flags implicitly specify an upload
        path.

     Configure the autoscaling settings to be deployed.

     --max-nodes=MAX_NODES
        The maximum number of nodes to scale this model under load.

     --metric-targets=[METRIC-NAME=TARGET,...]
        List of key-value pairs to set as metrics' target for autoscaling.
        Autoscaling could be based on CPU usage or GPU duty cycle, valid key
        could be cpu-usage or gpu-duty-cycle.

     --min-nodes=MIN_NODES
        The minimum number of nodes to scale this model under load.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions create

        $ gcloud beta ai-platform versions create
```

### gcloud ai-platform versions delete

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions delete - delete an existing AI Platform version

SYNOPSIS
    gcloud ai-platform versions delete VERSION --model=MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an existing AI Platform version.

POSITIONAL ARGUMENTS
     VERSION
        Name of the model version.

REQUIRED FLAGS
     --model=MODEL
        Name of the model.

OPTIONAL FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions delete

        $ gcloud beta ai-platform versions delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform versions delete VERSION_ID \
    --model=MODEL
```

### gcloud ai-platform versions describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions describe - describe an existing AI Platform
        version

SYNOPSIS
    gcloud ai-platform versions describe VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an existing AI Platform version.

POSITIONAL ARGUMENTS
     VERSION
        Name of the model version.

REQUIRED FLAGS
     --model=MODEL
        Name of the model.

OPTIONAL FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions describe

        $ gcloud beta ai-platform versions describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform versions describe VERSION_ID \
    --model=MODEL
```

### gcloud ai-platform versions list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions list - list existing AI Platform versions

SYNOPSIS
    gcloud ai-platform versions list --model=MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing AI Platform versions.

REQUIRED FLAGS
     --model=MODEL
        Name of the model.

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions list

        $ gcloud beta ai-platform versions list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform versions list \
    --model=MODEL
```

### gcloud ai-platform versions set-default

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions set-default - sets an existing AI Platform
        version as the default for its model

SYNOPSIS
    gcloud ai-platform versions set-default VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets an existing AI Platform version as the default for its model.

    gcloud ai-platform versions set-default sets an existing AI Platform
    version as the default for its model. Only one version may be the default
    for a given version.

POSITIONAL ARGUMENTS
     VERSION
        Name of the model version.

REQUIRED FLAGS
     --model=MODEL
        Name of the model.

OPTIONAL FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions set-default

        $ gcloud beta ai-platform versions set-default
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform versions set-default VERSION_ID \
    --model=MODEL
```

### gcloud ai-platform versions update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`VERSION_ID --model=MODEL --project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform versions update - update an AI Platform version

SYNOPSIS
    gcloud ai-platform versions update (VERSION : --model=MODEL)
        [--config=YAML_FILE] [--description=DESCRIPTION] [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an AI Platform version.

POSITIONAL ARGUMENTS
     Version resource - The AI Platform model to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --model=MODEL
          Model for the version.

          To set the model attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --model on the command line.

FLAGS
     --config=YAML_FILE
        Path to a YAML configuration file containing configuration parameters
        for the version
        (https://cloud.google.com/ml/reference/rest/v1/projects.models.versions)
        to create.

        The file is in YAML format. Note that not all attributes of a version
        are configurable; available attributes (with example values) are:

            description: A free-form description of the version.
            manualScaling:
              nodes: 10  # The number of nodes to allocate for this model.
            autoScaling:
              minNodes: 0  # The minimum number of nodes to allocate for this model.
              maxNodes: 1  # The maxinum number of nodes to allocate for this model.
            requestLoggingconfig:
              bigqueryTableName: someTable  # Fully qualified BigQuery table name.
              samplingPercentage: 0.5  # Percentage of requests to be logged.

        The name of the version must always be specified via the required
        VERSION argument.

        Only one of manualScaling or autoScaling can be specified. If both are
        specified in same yaml file, an error will be returned.

        Labels cannot currently be set in the config.yaml; please use the
        command-line flags to alter them.

        If an option is specified both in the configuration file and via
        command-line arguments, the command-line arguments override the
        configuration file.

     --description=DESCRIPTION
        Description of the version.

     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud ai-platform versions update VERSION_ID --model=MODEL --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai-platform versions update VERSION_ID --model=MODEL --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform versions update

        $ gcloud beta ai-platform versions update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--config=YAML_FILE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform versions update VERSION_ID \
    --model=MODEL \
    --config=YAML_FILE
```

### gcloud beta ai-platform versions create

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions create - create a new AI Platform version

SYNOPSIS
    gcloud beta ai-platform versions create VERSION --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]] [--async] [--config=CONFIG]
        [--description=DESCRIPTION] [--explanation-method=EXPLANATION_METHOD]
        [--framework=FRAMEWORK] [--labels=[KEY=VALUE,...]]
        [--machine-type=MACHINE_TYPE]
        [--num-integral-steps=NUM_INTEGRAL_STEPS; default=50]
        [--num-paths=NUM_PATHS; default=50] [--origin=ORIGIN]
        [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET]
        [--args=[ARG,...] --command=[COMMAND,...]
          --env-vars=[KEY=VALUE,...] --image=IMAGE --ports=[ARG,...]]
        [--health-route=HEALTH_ROUTE --predict-route=PREDICT_ROUTE]
        [--max-nodes=MAX_NODES
          --metric-targets=[METRIC-NAME=TARGET,...] --min-nodes=MIN_NODES]
        [--package-uris=[PACKAGE_URI,...] --prediction-class=PREDICTION_CLASS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform versions delete

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions delete - delete an existing AI Platform
        version

SYNOPSIS
    gcloud beta ai-platform versions delete VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform versions describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions describe - describe an existing AI
        Platform version

SYNOPSIS
    gcloud beta ai-platform versions describe VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform versions list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions list - list existing AI Platform versions

SYNOPSIS
    gcloud beta ai-platform versions list --model=MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform versions set-default

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions set-default - sets an existing AI Platform
        version as the default for its model

SYNOPSIS
    gcloud beta ai-platform versions set-default VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform versions update

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform versions update - update an AI Platform version

SYNOPSIS
    gcloud beta ai-platform versions update (VERSION : --model=MODEL)
        [--config=YAML_FILE] [--description=DESCRIPTION] [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--bigquery-table-name=BIGQUERY_TABLE_NAME
          --sampling-percentage=SAMPLING_PERCENTAGE]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions create

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions create - create a new AI Platform version

SYNOPSIS
    gcloud alpha ai-platform versions create VERSION --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]] [--async] [--config=CONFIG]
        [--description=DESCRIPTION] [--explanation-method=EXPLANATION_METHOD]
        [--framework=FRAMEWORK] [--labels=[KEY=VALUE,...]]
        [--machine-type=MACHINE_TYPE]
        [--num-integral-steps=NUM_INTEGRAL_STEPS; default=50]
        [--num-paths=NUM_PATHS; default=50] [--origin=ORIGIN]
        [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET]
        [--args=[ARG,...] --command=[COMMAND,...]
          --env-vars=[KEY=VALUE,...] --image=IMAGE --ports=[ARG,...]]
        [--health-route=HEALTH_ROUTE --predict-route=PREDICT_ROUTE]
        [--max-nodes=MAX_NODES
          --metric-targets=[METRIC-NAME=TARGET,...] --min-nodes=MIN_NODES]
        [--package-uris=[PACKAGE_URI,...] --prediction-class=PREDICTION_CLASS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions delete

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions delete - delete an existing AI Platform
        version

SYNOPSIS
    gcloud alpha ai-platform versions delete VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions describe - describe an existing AI
        Platform version

SYNOPSIS
    gcloud alpha ai-platform versions describe VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions list - list existing AI Platform versions

SYNOPSIS
    gcloud alpha ai-platform versions list --model=MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions set-default

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions set-default - sets an existing AI
        Platform version as the default for its model

SYNOPSIS
    gcloud alpha ai-platform versions set-default VERSION --model=MODEL
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform versions update

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform versions update - update an AI Platform version

SYNOPSIS
    gcloud alpha ai-platform versions update (VERSION : --model=MODEL)
        [--config=YAML_FILE] [--description=DESCRIPTION] [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--bigquery-table-name=BIGQUERY_TABLE_NAME
          --sampling-percentage=SAMPLING_PERCENTAGE]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai-platform versions create` | `VERSION` | POSITIONAL ARGUMENTS | Name of the model version. |
| `gcloud ai-platform versions create` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud ai-platform versions create` | `--accelerator=[count=COUNT],[type=TYPE]` | OPTIONAL FLAGS | Manage the accelerator config for GPU serving. |
| `gcloud ai-platform versions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai-platform versions create` | `--config=CONFIG` | OPTIONAL FLAGS | Path to a YAML configuration file containing configuration parameters for the Version (https://cloud.google.com/ai-platform/prediction/docs/reference/rest/v1/projects.models.versions) to create. |
| `gcloud ai-platform versions create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the version. |
| `gcloud ai-platform versions create` | `--framework=FRAMEWORK` | OPTIONAL FLAGS | ML framework used to train this version of the model. |
| `gcloud ai-platform versions create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai-platform versions create` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | Type of machine on which to serve the model. |
| `gcloud ai-platform versions create` | `--origin=ORIGIN` | OPTIONAL FLAGS | Location of model/ "directory" (see https://cloud.google.com/ai-platform/prediction/docs/deploying-models#upload-model). |
| `gcloud ai-platform versions create` | `--python-version=PYTHON_VERSION` | OPTIONAL FLAGS | Version of Python used when creating the version. |
| `gcloud ai-platform versions create` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions create` | `--runtime-version=RUNTIME_VERSION` | OPTIONAL FLAGS | AI Platform runtime version for this job. |
| `gcloud ai-platform versions create` | `--staging-bucket=STAGING_BUCKET` | OPTIONAL FLAGS | Bucket in which to stage training archives. |
| `gcloud ai-platform versions create` | `--max-nodes=MAX_NODES` | OPTIONAL FLAGS | The maximum number of nodes to scale this model under load. |
| `gcloud ai-platform versions create` | `--metric-targets=[METRIC-NAME=TARGET,...]` | OPTIONAL FLAGS | List of key-value pairs to set as metrics' target for autoscaling. |
| `gcloud ai-platform versions create` | `--min-nodes=MIN_NODES` | OPTIONAL FLAGS | The minimum number of nodes to scale this model under load. |
| `gcloud ai-platform versions delete` | `VERSION` | POSITIONAL ARGUMENTS | Name of the model version. |
| `gcloud ai-platform versions delete` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud ai-platform versions delete` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions describe` | `VERSION` | POSITIONAL ARGUMENTS | Name of the model version. |
| `gcloud ai-platform versions describe` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud ai-platform versions describe` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions list` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud ai-platform versions list` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai-platform versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai-platform versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai-platform versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai-platform versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai-platform versions set-default` | `VERSION` | POSITIONAL ARGUMENTS | Name of the model version. |
| `gcloud ai-platform versions set-default` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud ai-platform versions set-default` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions update` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud ai-platform versions update` | `--model=MODEL` | POSITIONAL ARGUMENTS | Model for the version. |
| `gcloud ai-platform versions update` | `--config=YAML_FILE` | FLAGS | Path to a YAML configuration file containing configuration parameters for the version (https://cloud.google.com/ml/reference/rest/v1/projects.models.versions) to create. |
| `gcloud ai-platform versions update` | `--description=DESCRIPTION` | FLAGS | Description of the version. |
| `gcloud ai-platform versions update` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform versions update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai-platform versions update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai-platform versions update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud ai-platform versions delete` / `gcloud ai-platform versions describe` / `gcloud ai-platform versions list` / `gcloud ai-platform versions set-default` / `gcloud ai-platform versions update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill). The minimal example of `gcloud ai-platform versions update` also passes `--config=YAML_FILE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. On this page the examples are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill). Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`model-name`) are written as placeholders (`MODEL`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai-platform versions update` (added: `VERSION_ID --model=MODEL --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the YAML example of the `--config` description of `gcloud ai-platform versions create` (`deploymentUri`; the bucket there is named `path`) name Cloud Storage buckets with fixed names (`gs://path/to/source`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Corrected from the official docs (the help text above is verbatim): the `--runtime-version` description of `gcloud ai-platform versions create` says "Must be specified unless --master-image-uri is specified instead.", the text that `RUNTIME_VERSION` in `command_lib/ml_engine/flags.py` of Google Cloud CLI 593.0.0 shares with `gcloud ai-platform jobs submit training`. `versions create` has no `--master-image-uri` flag (593.0.0: "unrecognized arguments: --master-image-uri=..."); the beta and alpha commands take a custom container with `--image` (their SYNOPSIS is on this page).
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
