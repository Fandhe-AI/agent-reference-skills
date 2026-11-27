---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-garden
---

# gcloud ai model-garden

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai model-garden models deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder, also in its description; the Custom Weights example in the `--model` description uses the placeholder `gs://BUCKET_NAME/PATH_TO_WEIGHTS` instead of an invalid bucket name (Notes); the description of the first `deploy` example names the model as the command passes it (`google/gemma2@gemma-2-9b`) (Notes); the `--container-args` description names the `--container-command` flag instead of `--command`, which is not a flag of this command (Notes); the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions give their example as the comma-separated list `cat,/tmp/healthy` that the flags take (Notes); the Hugging Face `deploy` example passes the token from a flags file (`--flags-file=FLAGS_FILE`) instead of the command line: FLAGS_FILE is a YAML file with the single line `--hugging-face-access-token: HF_TOKEN`: create it outside the repository with `mktemp` (FLAGS_FILE is the path it prints), write the token with an editor (not in the shell), and delete it after use (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): for a gated Hugging Face model, the Hugging Face account of the token must have been granted access to the model, and pass `--accept-eula` only after you have read the license of the model and agree to it (see Notes).

```text
NAME
    gcloud ai model-garden models deploy - deploy a model in Model Garden to a
        Vertex AI endpoint

SYNOPSIS
    gcloud ai model-garden models deploy --model=MODEL
        [--accelerator-count=ACCELERATOR_COUNT]
        [--accelerator-type=ACCELERATOR_TYPE] [--accept-eula] [--asynchronous]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-image-uri=CONTAINER_IMAGE_URI]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--disable-dedicated-endpoint] [--enable-fast-tryout]
        [--endpoint-display-name=ENDPOINT_DISPLAY_NAME]
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--machine-type=MACHINE_TYPE] [--region=REGION]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--spot] [--system-labels=[KEY=VALUE,...]]
        [--use-dedicated-endpoint] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To deploy a Model Garden model google/gemma2@gemma-2-9b under project
    PROJECT_ID in region us-central1, run:

        $ gcloud ai model-garden models deploy \
            --model=google/gemma2@gemma-2-9b --project=PROJECT_ID \
            --region=us-central1

    To deploy a Hugging Face model meta-llama/Meta-Llama-3-8B under project
    PROJECT_ID in region us-central1, run:

        $ gcloud ai model-garden models deploy \
            --model=meta-llama/Meta-Llama-3-8B \
            --flags-file=FLAGS_FILE --project=PROJECT_ID \
            --region=us-central1

REQUIRED FLAGS
     --model=MODEL
        The model to be deployed. If it is a Model Garden model, it should be
        in the format of {publisher_name}/{model_name}@{model_version_name},
        e.g. google/gemma2@gemma-2-2b. If it is a Hugging Face model, it should
        be in the convention of Hugging Face models, e.g.
        meta-llama/Meta-Llama-3-8B. If it is a Custom Weights model, it should
        be in the format of gs://{gcs_bucket_uri}, e.g.
        gs://BUCKET_NAME/PATH_TO_WEIGHTS.

OPTIONAL FLAGS
     --accelerator-count=ACCELERATOR_COUNT
        The accelerator count to serve the model. Accelerator count should be
        non-negative.

     --accelerator-type=ACCELERATOR_TYPE
        The accelerator type to serve the model. It should be a supported
        accelerator type from the verified deployment configurations of the
        model. Use gcloud ai model-garden models list-deployment-config to
        check the supported accelerator types.

     --accept-eula
        When set, the user accepts the End User License Agreement (EULA) of the
        model.

     --asynchronous
        If set to true, the command will terminate immediately and not keep
        polling the operation status.

     --container-args=[ARG,...]
        Comma-separated arguments passed to the command run by the container
        image. If not specified and no --container-command is provided, the container
        image's default command is used.

     --container-command=[COMMAND,...]
        Entrypoint for the container image. If not specified, the container
        image's default entrypoint is run.

     --container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS
        Deployment timeout in seconds.

     --container-env-vars=[KEY=VALUE,...]
        List of key-value pairs to set as environment variables.

     --container-grpc-ports=[PORT,...]
        Container ports to receive grpc requests at. Must be a number between 1
        and 65535, inclusive.

     --container-health-probe-exec=[HEALTH_PROBE_EXEC,...]
        Exec specifies the action to take. Used by health probe. An example of
        this argument would be cat,/tmp/healthy.

     --container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS
        How often (in seconds) to perform the health probe. Default to 10
        seconds. Minimum value is 1.

     --container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS
        Number of seconds after which the health probe times out. Defaults to 1
        second. Minimum value is 1.

     --container-health-route=CONTAINER_HEALTH_ROUTE
        HTTP path to send health checks to inside the container.

     --container-image-uri=CONTAINER_IMAGE_URI
        URI of the Model serving container file in the Container Registry (e.g.
        gcr.io/myproject/server:latest).

     --container-ports=[PORT,...]
        Container ports to receive http requests at. Must be a number between 1
        and 65535, inclusive.

     --container-predict-route=CONTAINER_PREDICT_ROUTE
        HTTP path to send prediction requests to inside the container.

     --container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB
        The amount of the VM memory to reserve as the shared memory for the
        model in megabytes.

     --container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]
        Exec specifies the action to take. Used by startup probe. An example of
        this argument would be cat,/tmp/healthy.

     --container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS
        How often (in seconds) to perform the startup probe. Default to 10
        seconds. Minimum value is 1.

     --container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS
        Number of seconds after which the startup probe times out. Defaults to
        1 second. Minimum value is 1.

     --disable-dedicated-endpoint
        If true, the dedicated endpoint will be disabled and the deployed model
        will be exposed through the shared DNS.

     --enable-fast-tryout
        If True, model will be deployed using faster deployment path. Useful
        for quick experiments. Not for production workloads. Only available for
        most popular models with certain machine types.

     --endpoint-display-name=ENDPOINT_DISPLAY_NAME
        Display name of the endpoint with the deployed model.

     --hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN
        The access token from Hugging Face needed to read the model artifacts
        of gated models. It is only needed when the Hugging Face model to
        deploy is gated.

     --machine-type=MACHINE_TYPE
        The machine type to deploy the model to. It should be a supported
        machine type from the deployment configurations of the model. Use
        gcloud ai model-garden models list-deployment-config to check the
        supported machine types.

     Region resource - Cloud region to deploy the model. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

     --reservation-affinity=[key=KEY],[reservation-affinity-type=RESERVATION-AFFINITY-TYPE],[values=VALUES]
        A ReservationAffinity can be used to configure a Vertex AI resource
        (e.g., a DeployedModel) to draw its Compute Engine resources from a
        Shared Reservation, or exclusively from on-demand capacity.

     --spot
        If true, schedule the deployment workload on Spot VM.

     --system-labels=[KEY=VALUE,...]
        System labels for Model Garden deployments.

     --use-dedicated-endpoint
        If true, the endpoint will be exposed through a dedicated DNS. Your
        request to the dedicated DNS will be isolated from other users' traffic
        and will have better performance and reliability.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai model-garden models deploy

        $ gcloud beta ai model-garden models deploy
```

### gcloud ai model-garden models list

Adapted (not in the official docs): in this help text, the first `models list` example adds `--limit=unlimited`, as the Note in the same EXAMPLES says ("To list all models in Model Garden, use --limit=unlimited.") (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-garden models list - list the publisher models in Model
        Garden

SYNOPSIS
    gcloud ai model-garden models list [--can-deploy-hugging-face-models]
        [--full-resource-name] [--model-filter=MODEL_FILTER]
        [--filter=EXPRESSION] [--limit=LIMIT; default=1000]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists either all models in Model Garden or all Hugging Face
    models supported by Model Garden.

EXAMPLES
    To list all models in Model Garden, run:

        $ gcloud ai model-garden models list --limit=unlimited

    To list Hugging Face models that can be deployed in Model Garden, run:

        $ gcloud ai model-garden models list --can-deploy-hugging-face-models

    To list models with gemma in their names, run:

        $ gcloud ai model-garden models list --model-filter=gemma

    Note: Since the number of Hugging Face models is large, the default limit
    is set to 500 with a page size of 100 when listing supported Hugging Face
    models. To override the limit or page size, specify the --limit or
    --page-size flags, respectively. To list all models in Model Garden, use
    --limit=unlimited.

FLAGS
     --can-deploy-hugging-face-models
        Whether to only list Hugging Face models that can be deployed.

     --full-resource-name
        Whether to return the full resource name of the model.

     --model-filter=MODEL_FILTER
        Filter to apply to the model names or the display names of the list of
        models.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT; default=1000
        Maximum number of resources to list. The default is 1000. This flag
        interacts with other flags that are applied in this order: --flatten,
        --sort-by, --filter, --limit.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai model-garden models list

        $ gcloud beta ai model-garden models list
```

### gcloud ai model-garden models list-deployment-config

Adapted (not in the official docs): in this help text, the `--hugging-face-access-token` description names `gcloud alpha ai model-garden models list --can-deploy-hugging-face-models` and `gcloud beta ai model-garden models list --can-deploy-hugging-face-models`, with the release track right after `gcloud` (Notes); the `--model` description names the model whose supported machine specifications are listed, not a model to deploy (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-garden models list-deployment-config - list the machine
        specifications supported by and verified for a model in Model Garden

SYNOPSIS
    gcloud ai model-garden models list-deployment-config --model=MODEL
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--filter=EXPRESSION] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the supported machine specifications for google/gemma2@gemma-2-9b,
    run:

        $ gcloud ai model-garden models list-deployment-config \
            --model=google/gemma2@gemma-2-9b

    To list the supported machine specifications for a Hugging Face model
    meta-llama/Meta-Llama-3-8B, run:

        $ gcloud ai model-garden models list-deployment-config \
            --model=meta-llama/Meta-Llama-3-8B

REQUIRED FLAGS
     --model=MODEL
        The model whose supported machine specifications are listed. If it is a
        Model Garden model, it should be in the format of
        {publisher_name}/{model_name}@{model_version_name}, e.g.
        google/gemma2@gemma-2-2b. If it is a Hugging Face model, it should be in
        the convention of Hugging Face models, e.g. meta-llama/Meta-Llama-3-8B.

FLAGS
     --hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN
        The access token from Hugging Face needed to read the model artifacts
        of gated models in order to generate the deployment configs. It is only
        needed when the Hugging Face model to deploy is gated and not verified
        by Model Garden. You can use the gcloud alpha ai model-garden
        models list --can-deploy-hugging-face-models or gcloud beta ai
        model-garden models list --can-deploy-hugging-face-models command to
        find out which ones are verified by Model Garden.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai model-garden models list-deployment-config

        $ gcloud beta ai model-garden models list-deployment-config
```

### gcloud beta ai model-garden models deploy

```text
NAME
    gcloud beta ai model-garden models deploy - deploy a model in Model Garden
        to a Vertex AI endpoint

SYNOPSIS
    gcloud beta ai model-garden models deploy --model=MODEL
        [--accelerator-count=ACCELERATOR_COUNT]
        [--accelerator-type=ACCELERATOR_TYPE] [--accept-eula] [--asynchronous]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-image-uri=CONTAINER_IMAGE_URI]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--disable-dedicated-endpoint] [--enable-fast-tryout]
        [--endpoint-display-name=ENDPOINT_DISPLAY_NAME]
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--machine-type=MACHINE_TYPE] [--region=REGION]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--spot] [--system-labels=[KEY=VALUE,...]]
        [--use-dedicated-endpoint] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-garden models list

```text
NAME
    gcloud beta ai model-garden models list - list the publisher models in
        Model Garden

SYNOPSIS
    gcloud beta ai model-garden models list [--can-deploy-hugging-face-models]
        [--full-resource-name] [--model-filter=MODEL_FILTER]
        [--filter=EXPRESSION] [--limit=LIMIT; default=1000]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-garden models list-deployment-config

```text
NAME
    gcloud beta ai model-garden models list-deployment-config - list the
        machine specifications supported by and verified for a model in Model
        Garden

SYNOPSIS
    gcloud beta ai model-garden models list-deployment-config --model=MODEL
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--filter=EXPRESSION] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-garden models deploy

```text
NAME
    gcloud alpha ai model-garden models deploy - deploy a model in Model Garden
        to a Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai model-garden models deploy --model=MODEL
        [--accelerator-count=ACCELERATOR_COUNT]
        [--accelerator-type=ACCELERATOR_TYPE] [--accept-eula] [--asynchronous]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-image-uri=CONTAINER_IMAGE_URI]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--disable-dedicated-endpoint] [--enable-fast-tryout]
        [--endpoint-display-name=ENDPOINT_DISPLAY_NAME]
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--machine-type=MACHINE_TYPE] [--region=REGION]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--spot] [--system-labels=[KEY=VALUE,...]]
        [--use-dedicated-endpoint] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-garden models list

```text
NAME
    gcloud alpha ai model-garden models list - list the publisher models in
        Model Garden

SYNOPSIS
    gcloud alpha ai model-garden models list [--can-deploy-hugging-face-models]
        [--full-resource-name] [--model-filter=MODEL_FILTER]
        [--filter=EXPRESSION] [--limit=LIMIT; default=1000]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-garden models list-deployment-config

```text
NAME
    gcloud alpha ai model-garden models list-deployment-config - list the
        machine specifications supported by and verified for a model in Model
        Garden

SYNOPSIS
    gcloud alpha ai model-garden models list-deployment-config --model=MODEL
        [--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN]
        [--filter=EXPRESSION] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai model-garden models deploy` | `--model=MODEL` | REQUIRED FLAGS | The model to be deployed. |
| `gcloud ai model-garden models deploy` | `--accelerator-count=ACCELERATOR_COUNT` | OPTIONAL FLAGS | The accelerator count to serve the model. |
| `gcloud ai model-garden models deploy` | `--accelerator-type=ACCELERATOR_TYPE` | OPTIONAL FLAGS | The accelerator type to serve the model. |
| `gcloud ai model-garden models deploy` | `--accept-eula` | OPTIONAL FLAGS | When set, the user accepts the End User License Agreement (EULA) of the model. |
| `gcloud ai model-garden models deploy` | `--asynchronous` | OPTIONAL FLAGS | If set to true, the command will terminate immediately and not keep polling the operation status. |
| `gcloud ai model-garden models deploy` | `--container-args=[ARG,...]` | OPTIONAL FLAGS | Comma-separated arguments passed to the command run by the container image. |
| `gcloud ai model-garden models deploy` | `--container-command=[COMMAND,...]` | OPTIONAL FLAGS | Entrypoint for the container image. |
| `gcloud ai model-garden models deploy` | `--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Deployment timeout in seconds. |
| `gcloud ai model-garden models deploy` | `--container-env-vars=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of key-value pairs to set as environment variables. |
| `gcloud ai model-garden models deploy` | `--container-grpc-ports=[PORT,...]` | OPTIONAL FLAGS | Container ports to receive grpc requests at. |
| `gcloud ai model-garden models deploy` | `--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]` | OPTIONAL FLAGS | Exec specifies the action to take. |
| `gcloud ai model-garden models deploy` | `--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS` | OPTIONAL FLAGS | How often (in seconds) to perform the health probe. |
| `gcloud ai model-garden models deploy` | `--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Number of seconds after which the health probe times out. |
| `gcloud ai model-garden models deploy` | `--container-health-route=CONTAINER_HEALTH_ROUTE` | OPTIONAL FLAGS | HTTP path to send health checks to inside the container. |
| `gcloud ai model-garden models deploy` | `--container-image-uri=CONTAINER_IMAGE_URI` | OPTIONAL FLAGS | URI of the Model serving container file in the Container Registry (e.g. gcr.io/myproject/server:latest). |
| `gcloud ai model-garden models deploy` | `--container-ports=[PORT,...]` | OPTIONAL FLAGS | Container ports to receive http requests at. |
| `gcloud ai model-garden models deploy` | `--container-predict-route=CONTAINER_PREDICT_ROUTE` | OPTIONAL FLAGS | HTTP path to send prediction requests to inside the container. |
| `gcloud ai model-garden models deploy` | `--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB` | OPTIONAL FLAGS | The amount of the VM memory to reserve as the shared memory for the model in megabytes. |
| `gcloud ai model-garden models deploy` | `--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]` | OPTIONAL FLAGS | Exec specifies the action to take. |
| `gcloud ai model-garden models deploy` | `--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS` | OPTIONAL FLAGS | How often (in seconds) to perform the startup probe. |
| `gcloud ai model-garden models deploy` | `--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Number of seconds after which the startup probe times out. |
| `gcloud ai model-garden models deploy` | `--disable-dedicated-endpoint` | OPTIONAL FLAGS | If true, the dedicated endpoint will be disabled and the deployed model will be exposed through the shared DNS. |
| `gcloud ai model-garden models deploy` | `--enable-fast-tryout` | OPTIONAL FLAGS | If True, model will be deployed using faster deployment path. |
| `gcloud ai model-garden models deploy` | `--endpoint-display-name=ENDPOINT_DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the endpoint with the deployed model. |
| `gcloud ai model-garden models deploy` | `--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN` | OPTIONAL FLAGS | The access token from Hugging Face needed to read the model artifacts of gated models. |
| `gcloud ai model-garden models deploy` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine type to deploy the model to. |
| `gcloud ai model-garden models deploy` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai model-garden models deploy` | `--reservation-affinity=[key=KEY],[reservation-affinity-type=RESERVATION-AFFINITY-TYPE],[values=VALUES]` | OPTIONAL FLAGS | A ReservationAffinity can be used to configure a Vertex AI resource (e.g., a DeployedModel) to draw its Compute Engine resources from a Shared Reservation, or exclusively from on-demand capacity. |
| `gcloud ai model-garden models deploy` | `--spot` | OPTIONAL FLAGS | If true, schedule the deployment workload on Spot VM. |
| `gcloud ai model-garden models deploy` | `--system-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | System labels for Model Garden deployments. |
| `gcloud ai model-garden models deploy` | `--use-dedicated-endpoint` | OPTIONAL FLAGS | If true, the endpoint will be exposed through a dedicated DNS. |
| `gcloud ai model-garden models list` | `--can-deploy-hugging-face-models` | FLAGS | Whether to only list Hugging Face models that can be deployed. |
| `gcloud ai model-garden models list` | `--full-resource-name` | FLAGS | Whether to return the full resource name of the model. |
| `gcloud ai model-garden models list` | `--model-filter=MODEL_FILTER` | FLAGS | Filter to apply to the model names or the display names of the list of models. |
| `gcloud ai model-garden models list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai model-garden models list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 1000. (Note in the EXAMPLES above: the default limit is set to 500 with a page size of 100 when listing supported Hugging Face models.) |
| `gcloud ai model-garden models list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai model-garden models list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai model-garden models list-deployment-config` | `--model=MODEL` | REQUIRED FLAGS | The model whose supported machine specifications are listed. |
| `gcloud ai model-garden models list-deployment-config` | `--hugging-face-access-token=HUGGING_FACE_ACCESS_TOKEN` | FLAGS | The access token from Hugging Face needed to read the model artifacts of gated models in order to generate the deployment configs. |
| `gcloud ai model-garden models list-deployment-config` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai model-garden models list-deployment-config` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `deploy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `--model` description of `gcloud ai model-garden models deploy` gives the Custom Weights example `gs://-model-garden-public-us/llama3.1/Meta-Llama-3.1-8B-Instruct`, but a Cloud Storage bucket name must start and end with a number or letter (bucket naming requirements, https://docs.cloud.google.com/storage/docs/buckets; also in `cloud-storage-basics/buckets.md` of the gcp-storage skill), so `-model-garden-public-us` is not a valid bucket name; this page writes `gs://BUCKET_NAME/PATH_TO_WEIGHTS` there (Adapted); and the description of the first `deploy` example names the model `google/gemma2/gemma2-9b`, while its command passes `--model=google/gemma2@gemma-2-9b`, the `{publisher_name}/{model_name}@{model_version_name}` format that the `--model` description gives, so this page writes `google/gemma2@gemma-2-9b` in that description (Adapted).
- Corrected from the official docs: the `--container-args` description says "If not specified and no --command is provided", but the command has no `--command` flag; the flag that sets the entrypoint is `--container-command` (SYNOPSIS; Google Cloud CLI 593.0.0: "unrecognized arguments: --command=... (did you mean '--container-command'?)"), so this page writes `--container-command` there (Adapted).
- Corrected from the official docs: the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions say "An example of this argument would be ["cat", "/tmp/healthy"].", but both flags are comma-separated lists (`[HEALTH_PROBE_EXEC,...]` / `[STARTUP_PROBE_EXEC,...]` in the SYNOPSIS; `type=arg_parsers.ArgList()` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0): `ArgList()` turns `cat,/tmp/healthy` into the two-element list `cat`, `/tmp/healthy`, while it turns the JSON-style value into the elements `["cat"` and ` "/tmp/healthy"]`. This page writes `cat,/tmp/healthy` there (Adapted).
- Corrected from the official docs: the Hugging Face `deploy` example passes the token on the command line (`--hugging-face-access-token={hf_token}`); a token written directly on the command line can remain in the shell history and in the process arguments, so this page passes it with `--flags-file=FLAGS_FILE` (Adapted). `gcloud topic flags-file` of Google Cloud CLI 593.0.0 says "The --flags-file=YAML-FILE flag solves this problem by allowing command line flags to be specified in a YAML/JSON file." and "Flag specification uses dictionary notation.", and its example writes each key with the leading `--` (`--string: A string value.`), so FLAGS_FILE is a YAML file with the single line `--hugging-face-access-token: HF_TOKEN`; create it outside the repository with `mktemp` (macOS mktemp(1): "If mktemp can successfully generate a unique file name, the file is created with mode 0600 (unless the -u flag is given) and the filename is printed to standard output."), use the path that it prints as FLAGS_FILE, write the token with an editor, and delete it after use. With a dummy token, gcloud 593.0.0 accepts that file as `--hugging-face-access-token` (the same key without the leading `--` is rejected as "unrecognized arguments"), and when the file is missing or unreadable it stops with an error ("--flags-file [...] not found." / "Unable to read file [...]") before running the command.
- Corrected from the official docs: the first `gcloud ai model-garden models list` example says "To list all models in Model Garden, run:" with `gcloud ai model-garden models list` and no flags, but `--limit` has "The default is 1000." and the Note in the same EXAMPLES says "Since the number of Hugging Face models is large, the default limit is set to 500 with a page size of 100 when listing supported Hugging Face models." and "To list all models in Model Garden, use --limit=unlimited." Run without flags, the command returns at most 1000 models (500 when listing Hugging Face models), so this page adds `--limit=unlimited` to that example, as the Note says (Adapted).
- Corrected from the official docs: the `--hugging-face-access-token` description of `gcloud ai model-garden models list-deployment-config` says "You can use the gcloud ai alpha/beta model-garden models list command", but the release track comes right after `gcloud`: `gcloud ai alpha ...` is rejected (Google Cloud CLI 593.0.0: "(gcloud.ai) Invalid choice: 'alpha'."), while `gcloud alpha ai model-garden models list` and `gcloud beta ai model-garden models list` exist (both on this page). This page writes those two commands there with `--can-deploy-hugging-face-models` (in the SYNOPSIS of both): the `models list` DESCRIPTION says that it "lists either all models in Model Garden or all Hugging Face models supported by Model Garden", and its EXAMPLES give "To list Hugging Face models that can be deployed in Model Garden, run:" with `gcloud ai model-garden models list --can-deploy-hugging-face-models` (Adapted).
- Corrected from the official docs: the `--model` description of `gcloud ai model-garden models list-deployment-config` begins with "The model to be deployed.", the text of `gcloud ai model-garden models deploy`. This command does not deploy the model: its help has no DESCRIPTION section, and its NAME line says that it lists "the machine specifications supported by and verified for a model in Model Garden" (`surface/ai/model_garden/models/list_deployment_config.py` of Google Cloud CLI 593.0.0: "The command lists the deployment configurations of a given model supported by Model Garden."). This page writes "The model whose supported machine specifications are listed." there, and the rest of that description as it is, rewrapped (Adapted).
- Caution (the help text above is verbatim): the `--container-image-uri` description of `gcloud ai model-garden models deploy` says "URI of the Model serving container file in the Container Registry (e.g. gcr.io/myproject/server:latest).". Container Registry has been shut down: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable. `gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown. Artifact Registry is the recommended service for container image storage and management and provides the same container management features plus more." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19; also in `artifact-registry-docker-gcr-transition/transition-from-gcr.md` of the gcp-devops skill). Use an image stored in Artifact Registry; a `gcr.io` URL keeps working only when that `gcr.io` repository is hosted on Artifact Registry.
- Caution (gated Hugging Face models and the EULA; the examples above are left as they are): the `--hugging-face-access-token` description of `deploy` says "The access token from Hugging Face needed to read the model artifacts of gated models. It is only needed when the Hugging Face model to deploy is gated.", and the Hugging Face documentation says "As a user, if you want to use a gated model, you will need to request access to it." and "To download files from a gated model you'll need to be authenticated." (https://huggingface.co/docs/hub/models-gated; `docs/hub/models-gated.md` of huggingface/hub-docs at commit b21c081349e2025cd0b117e24d272dc3747021dd). The Model Garden guide says "If the model is gated, provide an access token" and its REST and SDK deploy examples set `accept_eula` to true (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/use-models, retrieved 2026-11-27). The `--accept-eula` description says "When set, the user accepts the End User License Agreement (EULA) of the model.", so the examples here do not add it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-garden (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
