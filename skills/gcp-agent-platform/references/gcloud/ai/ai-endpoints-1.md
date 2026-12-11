---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints
---

# gcloud ai endpoints (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints create - create a new Vertex AI endpoint

SYNOPSIS
    gcloud ai endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--endpoint-id=ENDPOINT_ID] [--labels=[KEY=VALUE,...]]
        [--network=NETWORK] [--region=REGION]
        [--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an endpoint under project PROJECT_ID in region us-central1, run:

        $ gcloud ai endpoints create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_endpoint

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the endpoint.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the endpoint.

     --encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME
        The Cloud KMS resource identifier of the customer managed encryption
        key used to protect a resource. Has the form:
        projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key.

        The key needs to be in the same region as where the compute resource is
        created.

     --endpoint-id=ENDPOINT_ID
        User-specified ID of the endpoint.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --network=NETWORK
        The full name of the Google Compute Engine network to which the
        endpoint should be peered.

     Region resource - Cloud region to create endpoint. This represents a Cloud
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

     --request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
        Prediction request & response sampling rate for logging to BigQuery
        table.

     --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE
        BigQuery table uri for prediction request & response logging.

        You can provide table uri that does not exist, it will be created for
        you.

        Value should be provided in format: bq://PROJECT_ID/DATASET/TABLE

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints create

        $ gcloud beta ai endpoints create
```

### gcloud ai endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints delete - delete an existing Vertex AI endpoint

SYNOPSIS
    gcloud ai endpoints delete (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an endpoint ENDPOINT_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai endpoints delete ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to delete. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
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

        $ gcloud alpha ai endpoints delete

        $ gcloud beta ai endpoints delete
```

### gcloud ai endpoints deploy-model

Adapted (not in the official docs): in this help text, the `deploy-model` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`, `MODEL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints deploy-model - deploy a model to an existing Vertex AI
        endpoint

SYNOPSIS
    gcloud ai endpoints deploy-model (ENDPOINT : --region=REGION)
        --display-name=DISPLAY_NAME --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]]
        [--autoscaling-metric-specs=[METRIC-NAME=TARGET,...]]
        [--deployed-model-id=DEPLOYED_MODEL_ID] [--disable-container-logging]
        [--enable-access-logging] [--gpu-partition-size=GPU_PARTITION_SIZE]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--required-replica-count=REQUIRED_REPLICA_COUNT]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--service-account=SERVICE_ACCOUNT] [--spot]
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To deploy a model MODEL_ID to an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai endpoints deploy-model ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --model=MODEL_ID \
            --display-name=my_deployed_model

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to deploy a model to. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the deployed model.

     --model=MODEL
        ID of the uploaded model.

OPTIONAL FLAGS
     --accelerator=[count=COUNT],[type=TYPE]
        Manage the accelerator config for GPU serving. When deploying a model
        with Compute Engine Machine Types, a GPU accelerator may also be
        selected.

         type
            The type of the accelerator. Choices are 'nvidia-a100-80gb',
            'nvidia-b200', 'nvidia-gb200', 'nvidia-h100-80gb',
            'nvidia-h100-mega-80gb', 'nvidia-h200-141gb', 'nvidia-l4',
            'nvidia-rtx-pro-6000', 'nvidia-tesla-a100', 'nvidia-tesla-k80',
            'nvidia-tesla-p100', 'nvidia-tesla-p4', 'nvidia-tesla-t4',
            'nvidia-tesla-v100'.

         count
            The number of accelerators to attach to each machine running the
            job. This is usually 1. If not specified, the default value is 1.

            For example: --accelerator=type=nvidia-tesla-k80,count=1

     --autoscaling-metric-specs=[METRIC-NAME=TARGET,...]
        Metric specifications that control autoscaling behavior. At most one
        entry is allowed per metric.

         METRIC-NAME
            Resource metric name. Choices are 'cpu-usage',
            'dcgm-fi-dev-gpu-util', 'gpu-duty-cycle',
            'request-counts-per-minute', 'vllm-gpu-cache-usage-perc',
            'vllm-num-requests-waiting'.

         TARGET
            Target value for the given metric. For cpu-usage, gpu-duty-cycle,
            dcgm-fi-dev-gpu-util, and vllm-gpu-cache-usage-perc, the target is
            the target resource utilization in percentage (1% - 100%). For
            request-counts-per-minute, the target is the number of requests per
            minute per replica. For vllm-num-requests-waiting, the target is
            the number of pending requests allowed on the replica.

            For example, to set target CPU usage to 70% and target requests to
            600 per minute per replica:
            --autoscaling-metric-specs=cpu-usage=70,request-counts-per-minute=600

     --deployed-model-id=DEPLOYED_MODEL_ID
        User-specified ID of the deployed-model.

     --disable-container-logging
        For custom-trained Models and AutoML Tabular Models, the container of
        the deployed model instances will send stderr and stdout streams to
        Cloud Logging by default. Please note that the logs incur cost, which
        are subject to Cloud Logging pricing
        (https://cloud.google.com/stackdriver/pricing).

        User can disable container logging by setting this flag to true.

     --enable-access-logging
        If true, online prediction access logs are sent to Cloud Logging.

        These logs are standard server access logs, containing information like
        timestamp and latency for each prediction request.

     --gpu-partition-size=GPU_PARTITION_SIZE
        The partition size of the GPU accelerator. This can be used to
        partition a single GPU into multiple smaller GPU instances. See
        https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions
        for more details.

     --machine-type=MACHINE_TYPE
        The machine resources to be used for each node of this deployment. For
        available machine types, see
        https://cloud.google.com/ai-platform-unified/docs/predictions/machine-types.

     --max-replica-count=MAX_REPLICA_COUNT
        Maximum number of machine replicas for the deployment resources the
        model will be deployed on.

     --min-replica-count=MIN_REPLICA_COUNT
        Minimum number of machine replicas for the deployment resources the
        model will be deployed on. For normal deployments, the value must be
        equal to or larger than 1. If the value is 0, the deployment will be
        enrolled in the scale-to-zero feature. If not specified and the
        uploaded models use dedicated resources, the default value is 1.

        NOTE: DeploymentResourcePools (model-cohosting) is currently not
        supported for scale-to-zero deployments.

     --required-replica-count=REQUIRED_REPLICA_COUNT
        Required number of machine replicas for the deployment resources the
        model will be considered successfully deployed. This value must be
        greater than or equal to 1 and less than or equal to min-replica-count.

     --reservation-affinity=[key=KEY],[reservation-affinity-type=RESERVATION-AFFINITY-TYPE],[values=VALUES]
        A ReservationAffinity can be used to configure a Vertex AI resource
        (e.g., a DeployedModel) to draw its Compute Engine resources from a
        Shared Reservation, or exclusively from on-demand capacity.

     --service-account=SERVICE_ACCOUNT
        Service account that the deployed model's container runs as. Specify
        the email address of the service account. If this service account is
        not specified, the container runs as a service account that doesn't
        have access to the resource project.

     --spot
        If true, schedule the deployment workload on Spot VMs.

     --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]
        List of pairs of deployed model id and value to set as traffic split.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints deploy-model

        $ gcloud beta ai endpoints deploy-model
```

### gcloud ai endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints describe - describe an existing Vertex AI endpoint

SYNOPSIS
    gcloud ai endpoints describe (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an endpoint ENDPOINT_ID under project PROJECT_ID in region us-central1,
    run:

        $ gcloud ai endpoints describe ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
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

        $ gcloud alpha ai endpoints describe

        $ gcloud beta ai endpoints describe
```

### gcloud ai endpoints direct-predict

Adapted (not in the official docs): in this help text, the `direct-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints direct-predict - run Vertex AI online direct prediction

SYNOPSIS
    gcloud ai endpoints direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints direct-predict sends a direct prediction request to
    Vertex AI endpoint for the given instances. The request limit is 10MB.

EXAMPLES
    To direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai endpoints direct-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online direct prediction. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "inputs": [
                {"dtype": "STRING", shape: [1], "string_val": ["hello world"]},
                {"dtype": "INT32", shape: [1], "int_val": [42]}
              ]
            }

        This flag accepts "-" for stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints direct-predict

        $ gcloud beta ai endpoints direct-predict
```

### gcloud ai endpoints direct-raw-predict

Adapted (not in the official docs): in this help text, the `direct-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints direct-raw-predict - run Vertex AI online direct raw
        prediction

SYNOPSIS
    gcloud ai endpoints direct-raw-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints direct-raw-predict sends a direct raw prediction
    request to Vertex AI endpoint for the given input. The request limit is
    10MB.

EXAMPLES
    To direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai endpoints direct-raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online direct raw prediction. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "method_name": "my.method.Predict",
              "input": "my request bytes"
            }

        This flag accepts "-" for stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints direct-raw-predict

        $ gcloud beta ai endpoints direct-raw-predict
```

### gcloud ai endpoints explain

Adapted (not in the official docs): in this help text, the `explain` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints explain - request an online explanation from an Vertex
        AI endpoint

SYNOPSIS
    gcloud ai endpoints explain (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [--deployed-model-id=DEPLOYED_MODEL_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints explain sends an explanation request to the Vertex AI
    endpoint for the given instances. This command reads up to 100 instances,
    though the service itself accepts instances up to the payload limit size
    (currently, 1.5MB).

EXAMPLES
    To send an explanation request to the endpoint for the json file,
    input.json, run:

        $ gcloud ai endpoints explain ENDPOINT_ID --region=us-central1 \
            --json-request=input.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to request an online explanation. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "instances": [
                {"x": [1, 2], "y": [3, 4]},
                {"x": [-1, -2], "y": [-3, -4]}
              ]
            }

        This flag accepts "-" for stdin.

OPTIONAL FLAGS
     --deployed-model-id=DEPLOYED_MODEL_ID
        Id of the deployed model.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints explain

        $ gcloud beta ai endpoints explain
```

### gcloud ai endpoints list

```text
NAME
    gcloud ai endpoints list - list existing Vertex AI endpoints

SYNOPSIS
    gcloud ai endpoints list [--list-model-garden-endpoints-only]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the endpoints under project example in region us-central1, run:

        $ gcloud ai endpoints list --project=example --region=us-central1

    To list the endpoints under project example in region us-central1 that are
    created from Model Garden, run:

        $ gcloud ai endpoints list --project=example --region=us-central1 \
            --list-model-garden-endpoints-only

FLAGS
     --list-model-garden-endpoints-only
        Whether to only list endpoints related to Model Garden.

     Region resource - Cloud region to list endpoints. This represents a Cloud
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

        $ gcloud alpha ai endpoints list

        $ gcloud beta ai endpoints list
```

### gcloud ai endpoints predict

Adapted (not in the official docs): in this help text, the `predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints predict - run Vertex AI online prediction

SYNOPSIS
    gcloud ai endpoints predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints predict sends a prediction request to Vertex AI
    endpoint for the given instances. This command will read up to 100
    instances, though the service itself will accept instances up to the
    payload limit size (currently, 1.5MB).

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai endpoints predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online prediction. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "instances": [
                {"x": [1, 2], "y": [3, 4]},
                {"x": [-1, -2], "y": [-3, -4]}
              ]
            }

        This flag accepts "-" for stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints predict

        $ gcloud beta ai endpoints predict
```

### gcloud ai endpoints raw-predict

Adapted (not in the official docs): in this help text, the `raw-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints raw-predict - run Vertex AI online raw prediction

SYNOPSIS
    gcloud ai endpoints raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints raw-predict sends a raw prediction request to a Vertex
    AI endpoint. The request can be given on the command line or read from a
    file or stdin.

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, reading the request from the command line, run:

        $ gcloud ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request='{
            "instances": [
              { "values": [1, 2, 3, 4], "key": 1 },
              { "values": [5, 6, 7, 8], "key": 2 }
            ]
          }'

    If the request body was in the file input.json, run:

        $ gcloud ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request=@input.json

    To send the image file image.jpeg and set the content type, run:

        $ gcloud ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --http-headers=Content-Type=image/jpeg \
            --request=@image.jpeg

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online raw prediction. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --request=REQUEST
        The request to send to the endpoint.

        If the request starts with the letter '@', the rest should be a file
        name to read the request from, or '@-' to read from stdin. If the
        request body actually starts with '@', it must be placed in a file.

        If required, the Content-Type header should also be set appropriately,
        particularly for binary data.

OPTIONAL FLAGS
     --http-headers=[HEADER=VALUE,...]
        List of header and value pairs to send as part of the request. For
        example, to set the Content-Type and X-Header:

            --http-headers=Content-Type="application/json",X-Header=Value

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints raw-predict

        $ gcloud beta ai endpoints raw-predict
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud ai endpoints raw-predict ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=us-central1 \
    --request='{ "instances": [ { "values": [1, 2, 3, 4], "key": 1 }, { "values": [5, 6, 7, 8], "key": 2 } ] }'
```

### gcloud ai endpoints stream-direct-predict

Adapted (not in the official docs): in this help text, the `stream-direct-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints stream-direct-predict - run Vertex AI online stream
        direct prediction

SYNOPSIS
    gcloud ai endpoints stream-direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints stream-direct-predict sends a stream direct prediction
    request to Vertex AI endpoint for the given inputs. The request limit is
    10MB.

EXAMPLES
    To stream direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai endpoints stream-direct-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online stream direct prediction.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "inputs": [
                {"dtype": "STRING", shape: [1], "string_val": ["hello world"]},
                {"dtype": "INT32", shape: [1], "int_val": [42]}
              ]
            }

        This flag accepts "-" for stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints stream-direct-predict

        $ gcloud beta ai endpoints stream-direct-predict
```

### gcloud ai endpoints stream-direct-raw-predict

Adapted (not in the official docs): in this help text, the `stream-direct-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints stream-direct-raw-predict - run Vertex AI online stream
        direct raw prediction

SYNOPSIS
    gcloud ai endpoints stream-direct-raw-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints stream-direct-raw-predict sends a stream direct raw
    prediction request to Vertex AI endpoint for the given input. The request
    limit is 10MB.

EXAMPLES
    To stream direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai endpoints stream-direct-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --json-request=input.json

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online stream direct raw
     prediction. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --json-request=JSON_REQUEST
        Path to a local file containing the body of a JSON request.

        An example of a JSON request:

            {
              "method_name": "my.method.Predict",
              "input": "my request bytes"
            }

        This flag accepts "-" for stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints stream-direct-raw-predict

        $ gcloud beta ai endpoints stream-direct-raw-predict
```

### gcloud ai endpoints stream-raw-predict

Adapted (not in the official docs): in this help text, the `stream-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints stream-raw-predict - run Vertex AI online stream raw
        prediction

SYNOPSIS
    gcloud ai endpoints stream-raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai endpoints stream-raw-predict sends a stream raw prediction
    request to a Vertex AI endpoint. The request can be given on the command
    line or read from a file or stdin.

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, reading the request from the command line, run:

        $ gcloud ai endpoints stream-raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request='{
            "instances": [
              { "values": [1, 2, 3, 4], "key": 1 },
              { "values": [5, 6, 7, 8], "key": 2 }
            ]
          }'

    If the request body was in the file input.json, run:

        $ gcloud ai endpoints stream-raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request=@input.json

    To send the image file image.jpeg and set the content type, run:

        $ gcloud ai endpoints stream-raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --http-headers=Content-Type=image/jpeg \
            --request=@image.jpeg

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to do online stream raw prediction. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --request=REQUEST
        The request to send to the endpoint.

        If the request starts with the letter '@', the rest should be a file
        name to read the request from, or '@-' to read from stdin. If the
        request body actually starts with '@', it must be placed in a file.

        If required, the Content-Type header should also be set appropriately,
        particularly for binary data.

OPTIONAL FLAGS
     --http-headers=[HEADER=VALUE,...]
        List of header and value pairs to send as part of the request. For
        example, to set the Content-Type and X-Header:

            --http-headers=Content-Type="application/json",X-Header=Value

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints stream-raw-predict

        $ gcloud beta ai endpoints stream-raw-predict
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud ai endpoints stream-raw-predict ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=us-central1 \
    --request='{ "instances": [ { "values": [1, 2, 3, 4], "key": 1 }, { "values": [5, 6, 7, 8], "key": 2 } ] }'
```

### gcloud ai endpoints undeploy-model

Adapted (not in the official docs): in this help text, the `undeploy-model` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYED_MODEL_ID`, `ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints undeploy-model - undeploy a model from an existing
        Vertex AI endpoint

SYNOPSIS
    gcloud ai endpoints undeploy-model (ENDPOINT : --region=REGION)
        --deployed-model-id=DEPLOYED_MODEL_ID
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To undeploy a model DEPLOYED_MODEL_ID from an endpoint ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai endpoints undeploy-model ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --deployed-model-id=DEPLOYED_MODEL_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to undeploy a model from. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --deployed-model-id=DEPLOYED_MODEL_ID
        Id of the deployed model.

OPTIONAL FLAGS
     --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]
        List of pairs of deployed model id and value to set as traffic split.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints undeploy-model

        $ gcloud beta ai endpoints undeploy-model
```

### gcloud ai endpoints update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`ENDPOINT_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai endpoints update - update an existing Vertex AI endpoint

SYNOPSIS
    gcloud ai endpoints update (ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-traffic-split | --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]]
        [--disable-request-response-logging
          | --request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an endpoint ENDPOINT_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai endpoints update ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --display-name=new_name

POSITIONAL ARGUMENTS
     Endpoint resource - The endpoint to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the name attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the endpoint.

          To set the region attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --description=DESCRIPTION
        Description of the endpoint.

     --display-name=DISPLAY_NAME
        Display name of the endpoint.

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

              $ gcloud ai endpoints update ENDPOINT_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai endpoints update ENDPOINT_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --clear-traffic-split
          Clears the traffic split map. If the map is empty, the endpoint is to
          not accept any traffic at the moment.

       --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]
          List of pairs of deployed model id and value to set as traffic split.

     At most one of these can be specified:

       --disable-request-response-logging
          Disable prediction request & response logging.

       Or at least one of these can be specified:

         --request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
            Prediction request & response sampling rate for logging to BigQuery
            table.

         --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE
            BigQuery table uri for prediction request & response logging.

            You can provide table uri that does not exist, it will be created
            for you.

            Value should be provided in format: bq://PROJECT_ID/DATASET/TABLE

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai endpoints update

        $ gcloud beta ai endpoints update
```

### gcloud beta ai endpoints create

```text
NAME
    gcloud beta ai endpoints create - create a new Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--endpoint-id=ENDPOINT_ID] [--gdc-zone=GDC_ZONE]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK] [--region=REGION]
        [--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai endpoints delete

```text
NAME
    gcloud beta ai endpoints delete - delete an existing Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints delete (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai endpoints create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the endpoint. |
| `gcloud ai endpoints create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the endpoint. |
| `gcloud ai endpoints create` | `--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME` | OPTIONAL FLAGS | The Cloud KMS resource identifier of the customer managed encryption key used to protect a resource. |
| `gcloud ai endpoints create` | `--endpoint-id=ENDPOINT_ID` | OPTIONAL FLAGS | User-specified ID of the endpoint. |
| `gcloud ai endpoints create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai endpoints create` | `--network=NETWORK` | OPTIONAL FLAGS | The full name of the Google Compute Engine network to which the endpoint should be peered. |
| `gcloud ai endpoints create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai endpoints create` | `--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE` | OPTIONAL FLAGS | Prediction request & response sampling rate for logging to BigQuery table. |
| `gcloud ai endpoints create` | `--request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE` | OPTIONAL FLAGS | BigQuery table uri for prediction request & response logging. |
| `gcloud ai endpoints delete` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints deploy-model` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints deploy-model` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints deploy-model` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the deployed model. |
| `gcloud ai endpoints deploy-model` | `--model=MODEL` | REQUIRED FLAGS | ID of the uploaded model. |
| `gcloud ai endpoints deploy-model` | `--accelerator=[count=COUNT],[type=TYPE]` | OPTIONAL FLAGS | Manage the accelerator config for GPU serving. |
| `gcloud ai endpoints deploy-model` | `--autoscaling-metric-specs=[METRIC-NAME=TARGET,...]` | OPTIONAL FLAGS | Metric specifications that control autoscaling behavior. |
| `gcloud ai endpoints deploy-model` | `--deployed-model-id=DEPLOYED_MODEL_ID` | OPTIONAL FLAGS | User-specified ID of the deployed-model. |
| `gcloud ai endpoints deploy-model` | `--disable-container-logging` | OPTIONAL FLAGS | For custom-trained Models and AutoML Tabular Models, the container of the deployed model instances will send stderr and stdout streams to Cloud Logging by default. |
| `gcloud ai endpoints deploy-model` | `--enable-access-logging` | OPTIONAL FLAGS | If true, online prediction access logs are sent to Cloud Logging. |
| `gcloud ai endpoints deploy-model` | `--gpu-partition-size=GPU_PARTITION_SIZE` | OPTIONAL FLAGS | The partition size of the GPU accelerator. |
| `gcloud ai endpoints deploy-model` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine resources to be used for each node of this deployment. |
| `gcloud ai endpoints deploy-model` | `--max-replica-count=MAX_REPLICA_COUNT` | OPTIONAL FLAGS | Maximum number of machine replicas for the deployment resources the model will be deployed on. |
| `gcloud ai endpoints deploy-model` | `--min-replica-count=MIN_REPLICA_COUNT` | OPTIONAL FLAGS | Minimum number of machine replicas for the deployment resources the model will be deployed on. |
| `gcloud ai endpoints deploy-model` | `--required-replica-count=REQUIRED_REPLICA_COUNT` | OPTIONAL FLAGS | Required number of machine replicas for the deployment resources the model will be considered successfully deployed. |
| `gcloud ai endpoints deploy-model` | `--reservation-affinity=[key=KEY],[reservation-affinity-type=RESERVATION-AFFINITY-TYPE],[values=VALUES]` | OPTIONAL FLAGS | A ReservationAffinity can be used to configure a Vertex AI resource (e.g., a DeployedModel) to draw its Compute Engine resources from a Shared Reservation, or exclusively from on-demand capacity. |
| `gcloud ai endpoints deploy-model` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account that the deployed model's container runs as. |
| `gcloud ai endpoints deploy-model` | `--spot` | OPTIONAL FLAGS | If true, schedule the deployment workload on Spot VMs. |
| `gcloud ai endpoints deploy-model` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | OPTIONAL FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud ai endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints direct-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints direct-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints direct-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints direct-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints direct-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints direct-raw-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints explain` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints explain` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints explain` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints explain` | `--deployed-model-id=DEPLOYED_MODEL_ID` | OPTIONAL FLAGS | Id of the deployed model. |
| `gcloud ai endpoints list` | `--list-model-garden-endpoints-only` | FLAGS | Whether to only list endpoints related to Model Garden. |
| `gcloud ai endpoints list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai endpoints predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints raw-predict` | `--request=REQUEST` | REQUIRED FLAGS | The request to send to the endpoint. |
| `gcloud ai endpoints raw-predict` | `--http-headers=[HEADER=VALUE,...]` | OPTIONAL FLAGS | List of header and value pairs to send as part of the request. |
| `gcloud ai endpoints stream-direct-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints stream-direct-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints stream-direct-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints stream-direct-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints stream-direct-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints stream-direct-raw-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud ai endpoints stream-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints stream-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints stream-raw-predict` | `--request=REQUEST` | REQUIRED FLAGS | The request to send to the endpoint. |
| `gcloud ai endpoints stream-raw-predict` | `--http-headers=[HEADER=VALUE,...]` | OPTIONAL FLAGS | List of header and value pairs to send as part of the request. |
| `gcloud ai endpoints undeploy-model` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints undeploy-model` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints undeploy-model` | `--deployed-model-id=DEPLOYED_MODEL_ID` | REQUIRED FLAGS | Id of the deployed model. |
| `gcloud ai endpoints undeploy-model` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | OPTIONAL FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud ai endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ai endpoints update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud ai endpoints update` | `--description=DESCRIPTION` | FLAGS | Description of the endpoint. |
| `gcloud ai endpoints update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the endpoint. |
| `gcloud ai endpoints update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai endpoints update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai endpoints update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud ai endpoints update` | `--clear-traffic-split` | FLAGS | Clears the traffic split map. |
| `gcloud ai endpoints update` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud ai endpoints update` | `--disable-request-response-logging` | FLAGS | Disable prediction request & response logging. |
| `gcloud ai endpoints update` | `--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE` | FLAGS | Prediction request & response sampling rate for logging to BigQuery table. |
| `gcloud ai endpoints update` | `--request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE` | FLAGS | BigQuery table uri for prediction request & response logging. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `deploy-model` / `direct-predict` / `direct-raw-predict` / `explain` / `predict` / `raw-predict` / `stream-direct-predict` / `stream-direct-raw-predict` / `stream-raw-predict` / `undeploy-model` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `direct-predict` / `direct-raw-predict` / `explain` / `predict` / `raw-predict` / `stream-direct-predict` / `stream-direct-raw-predict` / `stream-raw-predict` examples are included because they send a request (from a local file or the command line) to the endpoint they name. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`DEPLOYED_MODEL_ID`, `ENDPOINT_ID`, `MODEL_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai endpoints update` (added: `ENDPOINT_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `undeploy-model` example passes `--deployed-model-id=456`, the value that the `deploy-model` example uses as the Model Registry model ID (`--model=456`), while the flag takes the ID of the deployed model on the endpoint; this page writes the placeholder `DEPLOYED_MODEL_ID` in the example and its description (Adapted). The value is the `deployedModels[].id` in the output of `gcloud ai endpoints describe` (`GoogleCloudAiplatformV1Endpoint.deployedModels` and `GoogleCloudAiplatformV1DeployedModel.id` in the Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
