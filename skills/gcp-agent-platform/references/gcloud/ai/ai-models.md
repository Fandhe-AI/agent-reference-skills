---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/models
---

# gcloud ai models

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai models copy

Adapted (not in the official docs): in this help text, the `copy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai models copy - copy a model

SYNOPSIS
    gcloud ai models copy --source-model=SOURCE_MODEL
        [--kms-key-name=KMS_KEY_NAME] [--region=REGION]
        [--destination-model-id=DESTINATION_MODEL_ID
          | --destination-parent-model=DESTINATION_PARENT_MODEL]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To copy a model MODEL_ID of project PROJECT_ID from region us-central1 to region
    europe-west4, run:

        $ gcloud ai models copy \
            --source-model=projects/PROJECT_ID/locations/us-central1/models/MODEL_ID --region=projects/PROJECT_ID/locations/europe-west4

REQUIRED FLAGS
     --source-model=SOURCE_MODEL
        The resource name of the Model to copy. That Model must be in the same
        Project. Format:
        projects/{project}/locations/{location}/models/{model}.

OPTIONAL FLAGS
     --kms-key-name=KMS_KEY_NAME
        The Cloud KMS resource identifier of the customer managed encryption
        key used to protect the resource. Has the form:
        projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key.
        The key needs to be in the same region as the destination region of the
        model to be copied.

     Region resource - Cloud region to copy the model into. This represents a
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

     At most one of these can be specified:

       --destination-model-id=DESTINATION_MODEL_ID
          Copy source_model into a new Model with this ID. The ID will become
          the final component of the model resource name. This value may be up
          to 63 characters, and valid characters are [a-z0-9-]. The first
          character cannot be a number or hyphen.

       --destination-parent-model=DESTINATION_PARENT_MODEL
          Specify this field to copy source_model into this existing Model as a
          new version. Format:
          projects/{project}/locations/{location}/models/{model}.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai models copy

        $ gcloud beta ai models copy
```

### gcloud ai models delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai models delete - delete an existing Vertex AI model

SYNOPSIS
    gcloud ai models delete (MODEL : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a model MODEL_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai models delete MODEL_ID --project=PROJECT_ID --region=us-central1

POSITIONAL ARGUMENTS
     Model resource - Model to delete. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the model.

          To set the region attribute:
          + provide the argument model on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai models delete

        $ gcloud beta ai models delete
```

### gcloud ai models delete-version

Adapted (not in the official docs): in this help text, the `delete-version` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai models delete-version - delete an existing Vertex AI model
        version

SYNOPSIS
    gcloud ai models delete-version (MODEL_VERSION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a model MODEL_ID version VERSION_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai models delete-version MODEL_ID@VERSION_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Model resource - Model version to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model_version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL_VERSION
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the model.

          To set the region attribute:
          + provide the argument model_version on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai models delete-version

        $ gcloud beta ai models delete-version
```

### gcloud ai models describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL_ID`, `VERSION_ID`), also in its description (which keeps the project name `example` of the help), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai models describe - get detailed model information about the given
        model id

SYNOPSIS
    gcloud ai models describe (MODEL : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Describe a model MODEL_ID of project example in region us-central1, run:

        $ gcloud ai models describe MODEL_ID --project=PROJECT_ID \
            --region=us-central1

    Describe a model MODEL_ID of version VERSION_ID of project example in region us-central1,
    run:

        $ gcloud ai models describe MODEL_ID@VERSION_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Model resource - Model to describe. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the model.

          To set the region attribute:
          + provide the argument model on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai models describe

        $ gcloud beta ai models describe
```

### gcloud ai models list

```text
NAME
    gcloud ai models list - list the models of the given project and region

SYNOPSIS
    gcloud ai models list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List the models of project example in region us-central1, run:

        $ gcloud ai models list --project=example --region=us-central1

FLAGS
     Region resource - Cloud region to list models. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

        $ gcloud alpha ai models list

        $ gcloud beta ai models list
```

### gcloud ai models list-version

```text
NAME
    gcloud ai models list-version - list the model versions of the given region
        and model

SYNOPSIS
    gcloud ai models list-version (MODEL : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List the model version of a model 123 of project example in region
    us-central1, run:

        $ gcloud ai models list-version 123 --project=example \
            --region=us-central1

POSITIONAL ARGUMENTS
     Model resource - Model to list versions. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the model.

          To set the region attribute:
          + provide the argument model on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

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

        $ gcloud alpha ai models list-version

        $ gcloud beta ai models list-version
```

### gcloud ai models upload

Adapted (not in the official docs): in this help text, the `upload` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `--container-args` description names the `--container-command` flag instead of `--command`, which is not a flag of this command (Notes); the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions give their example as the comma-separated list `cat,/tmp/healthy` that the flags take (Notes); the `upload` example passes the placeholders `CONTAINER_IMAGE_URI` and `ARTIFACT_URI` of the SYNOPSIS (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai models upload - upload a new model

SYNOPSIS
    gcloud ai models upload --container-image-uri=CONTAINER_IMAGE_URI
        --display-name=DISPLAY_NAME [--artifact-uri=ARTIFACT_URI]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--description=DESCRIPTION]
        [--explanation-metadata-file=EXPLANATION_METADATA_FILE]
        [--explanation-method=EXPLANATION_METHOD]
        [--explanation-path-count=EXPLANATION_PATH_COUNT]
        [--explanation-step-count=EXPLANATION_STEP_COUNT]
        [--labels=[KEY=VALUE,...]] [--model-id=MODEL_ID]
        [--parent-model=PARENT_MODEL] [--region=REGION]
        [--smooth-grad-noise-sigma=SMOOTH_GRAD_NOISE_SIGMA]
        [--smooth-grad-noise-sigma-by-feature=[KEY=VALUE,...]]
        [--smooth-grad-noisy-sample-count=SMOOTH_GRAD_NOISY_SAMPLE_COUNT]
        [--version-aliases=[VERSION_ALIASES,...]]
        [--version-description=VERSION_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To upload a model under project PROJECT_ID in region us-central1, run:

        $ gcloud ai models upload \
            --container-image-uri=CONTAINER_IMAGE_URI \
            --description=example-model --display-name=my-model \
            --artifact-uri=ARTIFACT_URI --project=PROJECT_ID \
            --region=us-central1

REQUIRED FLAGS
     --container-image-uri=CONTAINER_IMAGE_URI
        URI of the Model serving container file in the Container Registry (e.g.
        gcr.io/myproject/server:latest).

     --display-name=DISPLAY_NAME
        Display name of the model.

OPTIONAL FLAGS
     --artifact-uri=ARTIFACT_URI
        Path to the directory containing the Model artifact and any of its
        supporting files.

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

     --description=DESCRIPTION
        Description of the model.

     --explanation-metadata-file=EXPLANATION_METADATA_FILE
        Path to a local JSON file that contains the metadata describing the
        Model's input and output for explanation.

     --explanation-method=EXPLANATION_METHOD
        Method used for explanation. Accepted values are integrated-gradients,
        xrai and sampled-shapley.

     --explanation-path-count=EXPLANATION_PATH_COUNT
        Number of feature permutations to consider when approximating the
        Shapley values for explanation.

     --explanation-step-count=EXPLANATION_STEP_COUNT
        Number of steps to approximate the path integral for explanation.

     --labels=[KEY=VALUE,...]
        Labels with user-defined metadata to organize your Models.

        Label keys and values can be no longer than 64 characters (Unicode
        codepoints), can only contain lowercase letters, numeric characters,
        underscores and dashes. International characters are allowed.

        See https://goo.gl/xmQnxf for more information and examples of labels.

     --model-id=MODEL_ID
        ID to use for the uploaded Model, which will become the final component
        of the model resource name.

     --parent-model=PARENT_MODEL
        Resource name of the model into which to upload the version. Only
        specify this field when uploading a new version.

        Value should be provided in format:
        projects/PROJECT_ID/locations/REGION/models/PARENT_MODEL_ID

     Region resource - Cloud region to upload model. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

     --smooth-grad-noise-sigma=SMOOTH_GRAD_NOISE_SIGMA
        Single float value used to add noise to all the features for
        explanation. Only applicable to explanation method integrated-gradients
        or xrai.

     --smooth-grad-noise-sigma-by-feature=[KEY=VALUE,...]
        Noise sigma by features for explanation. Noise sigma represents the
        standard deviation of the gaussian kernel that will be used to add
        noise to interpolated inputs prior to computing gradients. Only
        applicable to explanation method integrated-gradients or xrai.

     --smooth-grad-noisy-sample-count=SMOOTH_GRAD_NOISY_SAMPLE_COUNT
        Number of gradient samples used for approximation at explanation. Only
        applicable to explanation method integrated-gradients or xrai.

     --version-aliases=[VERSION_ALIASES,...]
        Aliases used to reference a model version instead of auto-generated
        version ID. The aliases mentioned in the flag will replace the aliases
        set in the model.

     --version-description=VERSION_DESCRIPTION
        Description of the model version.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai models upload

        $ gcloud beta ai models upload
```

### gcloud beta ai models copy

```text
NAME
    gcloud beta ai models copy - copy a model

SYNOPSIS
    gcloud beta ai models copy --source-model=SOURCE_MODEL
        [--kms-key-name=KMS_KEY_NAME] [--region=REGION]
        [--destination-model-id=DESTINATION_MODEL_ID
          | --destination-parent-model=DESTINATION_PARENT_MODEL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models delete

```text
NAME
    gcloud beta ai models delete - delete an existing Vertex AI model

SYNOPSIS
    gcloud beta ai models delete (MODEL : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models delete-version

```text
NAME
    gcloud beta ai models delete-version - delete an existing Vertex AI model
        version

SYNOPSIS
    gcloud beta ai models delete-version (MODEL_VERSION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models describe

```text
NAME
    gcloud beta ai models describe - get detailed model information about the
        given model id

SYNOPSIS
    gcloud beta ai models describe (MODEL : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models list

```text
NAME
    gcloud beta ai models list - list the models of the given project and
        region

SYNOPSIS
    gcloud beta ai models list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models list-version

```text
NAME
    gcloud beta ai models list-version - list the model versions of the given
        region and model

SYNOPSIS
    gcloud beta ai models list-version (MODEL : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai models upload

```text
NAME
    gcloud beta ai models upload - upload a new model

SYNOPSIS
    gcloud beta ai models upload --container-image-uri=CONTAINER_IMAGE_URI
        --display-name=DISPLAY_NAME [--artifact-uri=ARTIFACT_URI]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--description=DESCRIPTION]
        [--explanation-metadata-file=EXPLANATION_METADATA_FILE]
        [--explanation-method=EXPLANATION_METHOD]
        [--explanation-modality=EXPLANATION_MODALITY;
          default="MODALITY_UNSPECIFIED"]
        [--explanation-nearest-neighbor-search-config-file=EXPLANATION_NEAREST_NEIGHBOR_SEARCH_CONFIG_FILE]
        [--explanation-neighbor-count=EXPLANATION_NEIGHBOR_COUNT]
        [--explanation-path-count=EXPLANATION_PATH_COUNT]
        [--explanation-query=EXPLANATION_QUERY; default="PRECISE"]
        [--explanation-step-count=EXPLANATION_STEP_COUNT]
        [--labels=[KEY=VALUE,...]] [--model-id=MODEL_ID]
        [--parent-model=PARENT_MODEL] [--region=REGION]
        [--smooth-grad-noise-sigma=SMOOTH_GRAD_NOISE_SIGMA]
        [--smooth-grad-noise-sigma-by-feature=[KEY=VALUE,...]]
        [--smooth-grad-noisy-sample-count=SMOOTH_GRAD_NOISY_SAMPLE_COUNT]
        [--uris=[URIS,...]] [--version-aliases=[VERSION_ALIASES,...]]
        [--version-description=VERSION_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models copy

```text
NAME
    gcloud alpha ai models copy - copy a model

SYNOPSIS
    gcloud alpha ai models copy --source-model=SOURCE_MODEL
        [--kms-key-name=KMS_KEY_NAME] [--region=REGION]
        [--destination-model-id=DESTINATION_MODEL_ID
          | --destination-parent-model=DESTINATION_PARENT_MODEL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models delete

```text
NAME
    gcloud alpha ai models delete - delete an existing Vertex AI model

SYNOPSIS
    gcloud alpha ai models delete (MODEL : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models delete-version

```text
NAME
    gcloud alpha ai models delete-version - delete an existing Vertex AI model
        version

SYNOPSIS
    gcloud alpha ai models delete-version (MODEL_VERSION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models describe

```text
NAME
    gcloud alpha ai models describe - get detailed model information about the
        given model id

SYNOPSIS
    gcloud alpha ai models describe (MODEL : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models list

```text
NAME
    gcloud alpha ai models list - list the models of the given project and
        region

SYNOPSIS
    gcloud alpha ai models list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models list-version

```text
NAME
    gcloud alpha ai models list-version - list the model versions of the given
        region and model

SYNOPSIS
    gcloud alpha ai models list-version (MODEL : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai models upload

```text
NAME
    gcloud alpha ai models upload - upload a new model

SYNOPSIS
    gcloud alpha ai models upload --container-image-uri=CONTAINER_IMAGE_URI
        --display-name=DISPLAY_NAME [--artifact-uri=ARTIFACT_URI]
        [--container-args=[ARG,...]] [--container-command=[COMMAND,...]]
        [--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS]
        [--container-env-vars=[KEY=VALUE,...]]
        [--container-grpc-ports=[PORT,...]]
        [--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]]
        [--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS]
        [--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS]
        [--container-health-route=CONTAINER_HEALTH_ROUTE]
        [--container-ports=[PORT,...]]
        [--container-predict-route=CONTAINER_PREDICT_ROUTE]
        [--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB]
        [--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]]
        [--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS]
        [--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS]
        [--description=DESCRIPTION]
        [--explanation-metadata-file=EXPLANATION_METADATA_FILE]
        [--explanation-method=EXPLANATION_METHOD]
        [--explanation-modality=EXPLANATION_MODALITY;
          default="MODALITY_UNSPECIFIED"]
        [--explanation-nearest-neighbor-search-config-file=EXPLANATION_NEAREST_NEIGHBOR_SEARCH_CONFIG_FILE]
        [--explanation-neighbor-count=EXPLANATION_NEIGHBOR_COUNT]
        [--explanation-path-count=EXPLANATION_PATH_COUNT]
        [--explanation-query=EXPLANATION_QUERY; default="PRECISE"]
        [--explanation-step-count=EXPLANATION_STEP_COUNT]
        [--labels=[KEY=VALUE,...]] [--model-id=MODEL_ID]
        [--parent-model=PARENT_MODEL] [--region=REGION]
        [--smooth-grad-noise-sigma=SMOOTH_GRAD_NOISE_SIGMA]
        [--smooth-grad-noise-sigma-by-feature=[KEY=VALUE,...]]
        [--smooth-grad-noisy-sample-count=SMOOTH_GRAD_NOISY_SAMPLE_COUNT]
        [--uris=[URIS,...]] [--version-aliases=[VERSION_ALIASES,...]]
        [--version-description=VERSION_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai models copy` | `--source-model=SOURCE_MODEL` | REQUIRED FLAGS | The resource name of the Model to copy. |
| `gcloud ai models copy` | `--kms-key-name=KMS_KEY_NAME` | OPTIONAL FLAGS | The Cloud KMS resource identifier of the customer managed encryption key used to protect the resource. |
| `gcloud ai models copy` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai models copy` | `--destination-model-id=DESTINATION_MODEL_ID` | OPTIONAL FLAGS | Copy source\_model into a new Model with this ID. |
| `gcloud ai models copy` | `--destination-parent-model=DESTINATION_PARENT_MODEL` | OPTIONAL FLAGS | Specify this field to copy source\_model into this existing Model as a new version. |
| `gcloud ai models delete` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai models delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the model. |
| `gcloud ai models delete-version` | `MODEL_VERSION` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai models delete-version` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the model. |
| `gcloud ai models describe` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai models describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the model. |
| `gcloud ai models list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai models list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai models list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai models list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai models list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai models list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai models list-version` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai models list-version` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the model. |
| `gcloud ai models list-version` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai models list-version` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai models list-version` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai models list-version` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai models list-version` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai models upload` | `--container-image-uri=CONTAINER_IMAGE_URI` | REQUIRED FLAGS | URI of the Model serving container file in the Container Registry (e.g. gcr.io/myproject/server:latest). |
| `gcloud ai models upload` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the model. |
| `gcloud ai models upload` | `--artifact-uri=ARTIFACT_URI` | OPTIONAL FLAGS | Path to the directory containing the Model artifact and any of its supporting files. |
| `gcloud ai models upload` | `--container-args=[ARG,...]` | OPTIONAL FLAGS | Comma-separated arguments passed to the command run by the container image. |
| `gcloud ai models upload` | `--container-command=[COMMAND,...]` | OPTIONAL FLAGS | Entrypoint for the container image. |
| `gcloud ai models upload` | `--container-deployment-timeout-seconds=CONTAINER_DEPLOYMENT_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Deployment timeout in seconds. |
| `gcloud ai models upload` | `--container-env-vars=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of key-value pairs to set as environment variables. |
| `gcloud ai models upload` | `--container-grpc-ports=[PORT,...]` | OPTIONAL FLAGS | Container ports to receive grpc requests at. |
| `gcloud ai models upload` | `--container-health-probe-exec=[HEALTH_PROBE_EXEC,...]` | OPTIONAL FLAGS | Exec specifies the action to take. |
| `gcloud ai models upload` | `--container-health-probe-period-seconds=CONTAINER_HEALTH_PROBE_PERIOD_SECONDS` | OPTIONAL FLAGS | How often (in seconds) to perform the health probe. |
| `gcloud ai models upload` | `--container-health-probe-timeout-seconds=CONTAINER_HEALTH_PROBE_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Number of seconds after which the health probe times out. |
| `gcloud ai models upload` | `--container-health-route=CONTAINER_HEALTH_ROUTE` | OPTIONAL FLAGS | HTTP path to send health checks to inside the container. |
| `gcloud ai models upload` | `--container-ports=[PORT,...]` | OPTIONAL FLAGS | Container ports to receive http requests at. |
| `gcloud ai models upload` | `--container-predict-route=CONTAINER_PREDICT_ROUTE` | OPTIONAL FLAGS | HTTP path to send prediction requests to inside the container. |
| `gcloud ai models upload` | `--container-shared-memory-size-mb=CONTAINER_SHARED_MEMORY_SIZE_MB` | OPTIONAL FLAGS | The amount of the VM memory to reserve as the shared memory for the model in megabytes. |
| `gcloud ai models upload` | `--container-startup-probe-exec=[STARTUP_PROBE_EXEC,...]` | OPTIONAL FLAGS | Exec specifies the action to take. |
| `gcloud ai models upload` | `--container-startup-probe-period-seconds=CONTAINER_STARTUP_PROBE_PERIOD_SECONDS` | OPTIONAL FLAGS | How often (in seconds) to perform the startup probe. |
| `gcloud ai models upload` | `--container-startup-probe-timeout-seconds=CONTAINER_STARTUP_PROBE_TIMEOUT_SECONDS` | OPTIONAL FLAGS | Number of seconds after which the startup probe times out. |
| `gcloud ai models upload` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the model. |
| `gcloud ai models upload` | `--explanation-metadata-file=EXPLANATION_METADATA_FILE` | OPTIONAL FLAGS | Path to a local JSON file that contains the metadata describing the Model's input and output for explanation. |
| `gcloud ai models upload` | `--explanation-method=EXPLANATION_METHOD` | OPTIONAL FLAGS | Method used for explanation. |
| `gcloud ai models upload` | `--explanation-path-count=EXPLANATION_PATH_COUNT` | OPTIONAL FLAGS | Number of feature permutations to consider when approximating the Shapley values for explanation. |
| `gcloud ai models upload` | `--explanation-step-count=EXPLANATION_STEP_COUNT` | OPTIONAL FLAGS | Number of steps to approximate the path integral for explanation. |
| `gcloud ai models upload` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Labels with user-defined metadata to organize your Models. |
| `gcloud ai models upload` | `--model-id=MODEL_ID` | OPTIONAL FLAGS | ID to use for the uploaded Model, which will become the final component of the model resource name. |
| `gcloud ai models upload` | `--parent-model=PARENT_MODEL` | OPTIONAL FLAGS | Resource name of the model into which to upload the version. |
| `gcloud ai models upload` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai models upload` | `--smooth-grad-noise-sigma=SMOOTH_GRAD_NOISE_SIGMA` | OPTIONAL FLAGS | Single float value used to add noise to all the features for explanation. |
| `gcloud ai models upload` | `--smooth-grad-noise-sigma-by-feature=[KEY=VALUE,...]` | OPTIONAL FLAGS | Noise sigma by features for explanation. |
| `gcloud ai models upload` | `--smooth-grad-noisy-sample-count=SMOOTH_GRAD_NOISY_SAMPLE_COUNT` | OPTIONAL FLAGS | Number of gradient samples used for approximation at explanation. |
| `gcloud ai models upload` | `--version-aliases=[VERSION_ALIASES,...]` | OPTIONAL FLAGS | Aliases used to reference a model version instead of auto-generated version ID. |
| `gcloud ai models upload` | `--version-description=VERSION_DESCRIPTION` | OPTIONAL FLAGS | Description of the model version. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `copy` / `delete` / `delete-version` / `upload` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `copy` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`MODEL_ID`, `VERSION_ID`), also in their descriptions.
- Corrected from the official docs: the `--container-args` description says "If not specified and no --command is provided", but the command has no `--command` flag; the flag that sets the entrypoint is `--container-command` (SYNOPSIS; Google Cloud CLI 593.0.0: "unrecognized arguments: --command=... (did you mean '--container-command'?)"), so this page writes `--container-command` there (Adapted).
- Corrected from the official docs: the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions say "An example of this argument would be ["cat", "/tmp/healthy"].", but both flags are comma-separated lists (`[HEALTH_PROBE_EXEC,...]` / `[STARTUP_PROBE_EXEC,...]` in the SYNOPSIS; `type=arg_parsers.ArgList()` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0): `ArgList()` turns `cat,/tmp/healthy` into the two-element list `cat`, `/tmp/healthy`, while it turns the JSON-style value into the elements `["cat"` and ` "/tmp/healthy"]`. This page writes `cat,/tmp/healthy` there (Adapted).
- Corrected from the official docs: the `upload` example passes a fixed container image (`--container-image-uri="gcr.io/example/my-image"`) and a fixed Cloud Storage path (`--artifact-uri='gs://bucket/path'`, in a bucket named `bucket`); this page writes the placeholders of the SYNOPSIS, `CONTAINER_IMAGE_URI` and `ARTIFACT_URI`, there (Adapted). Specify an image and a path that you have checked.
- Caution (the help text above is verbatim): the `--container-image-uri` description of `gcloud ai models upload` says "URI of the Model serving container file in the Container Registry (e.g. gcr.io/myproject/server:latest).". Container Registry has been shut down: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable. `gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown. Artifact Registry is the recommended service for container image storage and management and provides the same container management features plus more." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19; also in `artifact-registry-docker-gcr-transition/transition-from-gcr.md` of the gcp-devops skill). Use an image stored in Artifact Registry; a `gcr.io` URL keeps working only when that `gcr.io` repository is hosted on Artifact Registry.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/models (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
