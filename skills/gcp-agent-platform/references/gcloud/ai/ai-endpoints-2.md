---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints
---

# gcloud ai endpoints (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ai endpoints deploy-model

Adapted (not in the official docs): in this help text, the `deploy-model` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints deploy-model - deploy a model to an existing
        Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints deploy-model (ENDPOINT : --region=REGION)
        --display-name=DISPLAY_NAME --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]]
        [--autoscaling-metric-specs=[METRIC-NAME=TARGET,...]]
        [--deployed-model-id=DEPLOYED_MODEL_ID] [--enable-access-logging]
        [--enable-container-logging] [--gpu-partition-size=GPU_PARTITION_SIZE]
        [--idle-scaledown-period=IDLE_SCALEDOWN_PERIOD]
        [--initial-replica-count=INITIAL_REPLICA_COUNT]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--min-scaleup-period=MIN_SCALEUP_PERIOD]
        [--multihost-gpu-node-count=MULTIHOST_GPU_NODE_COUNT]
        [--required-replica-count=REQUIRED_REPLICA_COUNT]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--service-account=SERVICE_ACCOUNT] [--spot]
        [--tpu-topology=TPU_TOPOLOGY]
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]]
        [--shared-resources=SHARED_RESOURCES
          : --shared-resources-region=SHARED_RESOURCES_REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To deploy a model 456 to an endpoint 123 under project example in region
    us-central1, run:

        $ gcloud beta ai endpoints deploy-model 123 --project=PROJECT_ID \
            --region=us-central1 --model=456 \
            --display-name=my_deployed_model
```

### gcloud beta ai endpoints describe

```text
NAME
    gcloud beta ai endpoints describe - describe an existing Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints describe (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an endpoint 123 under project example in region us-central1,
    run:

        $ gcloud beta ai endpoints describe 123 --project=example \
            --region=us-central1
```

### gcloud beta ai endpoints direct-predict

Adapted (not in the official docs): in this help text, the `direct-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints direct-predict - run Vertex AI online direct
        prediction

SYNOPSIS
    gcloud beta ai endpoints direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta ai endpoints direct-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json
```

### gcloud beta ai endpoints direct-raw-predict

Adapted (not in the official docs): in this help text, the `direct-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints direct-raw-predict - run Vertex AI online direct
        raw prediction

SYNOPSIS
    gcloud beta ai endpoints direct-raw-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To direct raw predict against an endpoint ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud beta ai endpoints direct-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --json-request=input.json
```

### gcloud beta ai endpoints explain

Adapted (not in the official docs): in this help text, the `explain` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints explain - request an online explanation from an
        Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints explain (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [--deployed-model-id=DEPLOYED_MODEL_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To send an explanation request to the endpoint for the json file,
    input.json, run:

        $ gcloud beta ai endpoints explain ENDPOINT_ID \
            --region=us-central1 --json-request=input.json \
            --project=PROJECT_ID
```

### gcloud beta ai endpoints list

```text
NAME
    gcloud beta ai endpoints list - list existing Vertex AI endpoints

SYNOPSIS
    gcloud beta ai endpoints list [--gdc-zone=GDC_ZONE]
        [--list-model-garden-endpoints-only] [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the endpoints under project example in region us-central1, run:

        $ gcloud beta ai endpoints list --project=example \
            --region=us-central1

    To list the endpoints under project example in region us-central1 that are
    created from Model Garden, run:

        $ gcloud beta ai endpoints list --project=example \
            --region=us-central1 --list-model-garden-endpoints-only
```

### gcloud beta ai endpoints predict

Adapted (not in the official docs): in this help text, the `predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints predict - run Vertex AI online prediction

SYNOPSIS
    gcloud beta ai endpoints predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud beta ai endpoints predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --json-request=input.json
```

### gcloud beta ai endpoints raw-predict

Adapted (not in the official docs): in this help text, the `raw-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints raw-predict - run Vertex AI online raw prediction

SYNOPSIS
    gcloud beta ai endpoints raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, reading the request from the command line, run:

        $ gcloud beta ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request='{
            "instances": [
              { "values": [1, 2, 3, 4], "key": 1 },
              { "values": [5, 6, 7, 8], "key": 2 }
            ]
          }'

    If the request body was in the file input.json, run:

        $ gcloud beta ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --request=@input.json

    To send the image file image.jpeg and set the content type, run:

        $ gcloud beta ai endpoints raw-predict ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --http-headers=Content-Type=image/jpeg \
            --request=@image.jpeg
```

### gcloud beta ai endpoints stream-direct-predict

Adapted (not in the official docs): in this help text, the `stream-direct-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints stream-direct-predict - run Vertex AI online
        stream direct prediction

SYNOPSIS
    gcloud beta ai endpoints stream-direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stream direct predict against an endpoint ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud beta ai endpoints stream-direct-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --json-request=input.json
```

### gcloud beta ai endpoints stream-direct-raw-predict

Adapted (not in the official docs): in this help text, the `stream-direct-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints stream-direct-raw-predict - run Vertex AI online
        stream direct raw prediction

SYNOPSIS
    gcloud beta ai endpoints stream-direct-raw-predict
        (ENDPOINT : --region=REGION) --json-request=JSON_REQUEST
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stream direct raw predict against an endpoint ENDPOINT_ID under project PROJECT_ID
    in region us-central1, run:

        $ gcloud beta ai endpoints stream-direct-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --json-request=input.json
```

### gcloud beta ai endpoints stream-raw-predict

Adapted (not in the official docs): in this help text, the `stream-raw-predict` example names the target project with the `PROJECT_ID` placeholder and the endpoint with the `ENDPOINT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints stream-raw-predict - run Vertex AI online stream
        raw prediction

SYNOPSIS
    gcloud beta ai endpoints stream-raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To predict against an endpoint ENDPOINT_ID under project PROJECT_ID in region
    us-central1, reading the request from the command line, run:

        $ gcloud beta ai endpoints stream-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --request='{
            "instances": [
              { "values": [1, 2, 3, 4], "key": 1 },
              { "values": [5, 6, 7, 8], "key": 2 }
            ]
          }'

    If the request body was in the file input.json, run:

        $ gcloud beta ai endpoints stream-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 --request=@input.json

    To send the image file image.jpeg and set the content type, run:

        $ gcloud beta ai endpoints stream-raw-predict ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 \
            --http-headers=Content-Type=image/jpeg --request=@image.jpeg
```

### gcloud beta ai endpoints undeploy-model

Adapted (not in the official docs): in this help text, the `undeploy-model` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints undeploy-model - undeploy a model from an existing
        Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints undeploy-model (ENDPOINT : --region=REGION)
        --deployed-model-id=DEPLOYED_MODEL_ID
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To undeploy a model 456 from an endpoint 123 under project example in
    region us-central1, run:

        $ gcloud beta ai endpoints undeploy-model 123 --project=PROJECT_ID \
            --region=us-central1 --deployed-model-id=456
```

### gcloud beta ai endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai endpoints update - update an existing Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints update (ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-traffic-split | --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]]
        [--disable-request-response-logging
          | --request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an endpoint 123 under project example in region us-central1, run:

        $ gcloud beta ai endpoints update 123 --project=PROJECT_ID \
            --region=us-central1 --display-name=new_name
```

### gcloud alpha ai endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ai endpoints create - create a new Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--endpoint-id=ENDPOINT_ID] [--gdc-zone=GDC_ZONE]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK] [--region=REGION]
        [--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an endpoint under project example in region us-central1, run:

        $ gcloud alpha ai endpoints create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_endpoint
```

### gcloud alpha ai endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ai endpoints delete - delete an existing Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints delete (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an endpoint 123 under project example in region us-central1, run:

        $ gcloud alpha ai endpoints delete 123 --project=PROJECT_ID \
            --region=us-central1
```

### gcloud alpha ai endpoints deploy-model

```text
NAME
    gcloud alpha ai endpoints deploy-model - deploy a model to an existing
        Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints deploy-model (ENDPOINT : --region=REGION)
        --display-name=DISPLAY_NAME --model=MODEL
        [--accelerator=[count=COUNT],[type=TYPE]]
        [--autoscaling-metric-specs=[METRIC-NAME=TARGET,...]]
        [--deployed-model-id=DEPLOYED_MODEL_ID] [--enable-access-logging]
        [--enable-container-logging] [--gpu-partition-size=GPU_PARTITION_SIZE]
        [--idle-scaledown-period=IDLE_SCALEDOWN_PERIOD]
        [--initial-replica-count=INITIAL_REPLICA_COUNT]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--min-scaleup-period=MIN_SCALEUP_PERIOD]
        [--multihost-gpu-node-count=MULTIHOST_GPU_NODE_COUNT]
        [--required-replica-count=REQUIRED_REPLICA_COUNT]
        [--reservation-affinity=[key=KEY],
          [reservation-affinity-type=RESERVATION-AFFINITY-TYPE],
          [values=VALUES]] [--service-account=SERVICE_ACCOUNT] [--spot]
        [--tpu-topology=TPU_TOPOLOGY]
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]]
        [--shared-resources=SHARED_RESOURCES
          : --shared-resources-region=SHARED_RESOURCES_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints describe

```text
NAME
    gcloud alpha ai endpoints describe - describe an existing Vertex AI
        endpoint

SYNOPSIS
    gcloud alpha ai endpoints describe (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints direct-predict

```text
NAME
    gcloud alpha ai endpoints direct-predict - run Vertex AI online direct
        prediction

SYNOPSIS
    gcloud alpha ai endpoints direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints direct-raw-predict

```text
NAME
    gcloud alpha ai endpoints direct-raw-predict - run Vertex AI online direct
        raw prediction

SYNOPSIS
    gcloud alpha ai endpoints direct-raw-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints explain

```text
NAME
    gcloud alpha ai endpoints explain - request an online explanation from an
        Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints explain (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [--deployed-model-id=DEPLOYED_MODEL_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints list

```text
NAME
    gcloud alpha ai endpoints list - list existing Vertex AI endpoints

SYNOPSIS
    gcloud alpha ai endpoints list [--gdc-zone=GDC_ZONE]
        [--list-model-garden-endpoints-only] [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints predict

```text
NAME
    gcloud alpha ai endpoints predict - run Vertex AI online prediction

SYNOPSIS
    gcloud alpha ai endpoints predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints raw-predict

```text
NAME
    gcloud alpha ai endpoints raw-predict - run Vertex AI online raw prediction

SYNOPSIS
    gcloud alpha ai endpoints raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints stream-direct-predict

```text
NAME
    gcloud alpha ai endpoints stream-direct-predict - run Vertex AI online
        stream direct prediction

SYNOPSIS
    gcloud alpha ai endpoints stream-direct-predict
        (ENDPOINT : --region=REGION) --json-request=JSON_REQUEST
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints stream-direct-raw-predict

```text
NAME
    gcloud alpha ai endpoints stream-direct-raw-predict - run Vertex AI online
        stream direct raw prediction

SYNOPSIS
    gcloud alpha ai endpoints stream-direct-raw-predict
        (ENDPOINT : --region=REGION) --json-request=JSON_REQUEST
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints stream-raw-predict

```text
NAME
    gcloud alpha ai endpoints stream-raw-predict - run Vertex AI online stream
        raw prediction

SYNOPSIS
    gcloud alpha ai endpoints stream-raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints undeploy-model

```text
NAME
    gcloud alpha ai endpoints undeploy-model - undeploy a model from an
        existing Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints undeploy-model (ENDPOINT : --region=REGION)
        --deployed-model-id=DEPLOYED_MODEL_ID
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai endpoints update

```text
NAME
    gcloud alpha ai endpoints update - update an existing Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints update (ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-traffic-split | --traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]]
        [--disable-request-response-logging
          | --request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE
          --request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ai endpoints deploy-model` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints deploy-model` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints deploy-model` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the deployed model. |
| `gcloud beta ai endpoints deploy-model` | `--model=MODEL` | REQUIRED FLAGS | ID of the uploaded model. |
| `gcloud beta ai endpoints deploy-model` | `--accelerator=[count=COUNT],[type=TYPE]` | OPTIONAL FLAGS | Manage the accelerator config for GPU serving. |
| `gcloud beta ai endpoints deploy-model` | `--autoscaling-metric-specs=[METRIC-NAME=TARGET,...]` | OPTIONAL FLAGS | Metric specifications that control autoscaling behavior. |
| `gcloud beta ai endpoints deploy-model` | `--deployed-model-id=DEPLOYED_MODEL_ID` | OPTIONAL FLAGS | User-specified ID of the deployed-model. |
| `gcloud beta ai endpoints deploy-model` | `--enable-access-logging` | OPTIONAL FLAGS | If true, online prediction access logs are sent to Cloud Logging. |
| `gcloud beta ai endpoints deploy-model` | `--enable-container-logging` | OPTIONAL FLAGS | If true, the container of the deployed model instances will send stderr and stdout streams to Cloud Logging. |
| `gcloud beta ai endpoints deploy-model` | `--gpu-partition-size=GPU_PARTITION_SIZE` | OPTIONAL FLAGS | The partition size of the GPU accelerator. |
| `gcloud beta ai endpoints deploy-model` | `--idle-scaledown-period=IDLE_SCALEDOWN_PERIOD` | OPTIONAL FLAGS | Duration (in seconds) without traffic before a deployment is scaled down to zero replicas. |
| `gcloud beta ai endpoints deploy-model` | `--initial-replica-count=INITIAL_REPLICA_COUNT` | OPTIONAL FLAGS | Initial number of replicas for the deployment resources the model will be scaled up to. |
| `gcloud beta ai endpoints deploy-model` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine resources to be used for each node of this deployment. |
| `gcloud beta ai endpoints deploy-model` | `--max-replica-count=MAX_REPLICA_COUNT` | OPTIONAL FLAGS | Maximum number of machine replicas for the deployment resources the model will be deployed on. |
| `gcloud beta ai endpoints deploy-model` | `--min-replica-count=MIN_REPLICA_COUNT` | OPTIONAL FLAGS | Minimum number of machine replicas for the deployment resources the model will be deployed on. |
| `gcloud beta ai endpoints deploy-model` | `--min-scaleup-period=MIN_SCALEUP_PERIOD` | OPTIONAL FLAGS | Minimum duration (in seconds) that a deployment will be scaled up before traffic is evaluated for potential scale-down. |
| `gcloud beta ai endpoints deploy-model` | `--multihost-gpu-node-count=MULTIHOST_GPU_NODE_COUNT` | OPTIONAL FLAGS | The number of nodes per replica for multihost GPU deployments. |
| `gcloud beta ai endpoints deploy-model` | `--required-replica-count=REQUIRED_REPLICA_COUNT` | OPTIONAL FLAGS | Required number of machine replicas for the deployment resources the model will be considered successfully deployed. |
| `gcloud beta ai endpoints deploy-model` | `--reservation-affinity=[key=KEY],[reservation-affinity-type=RESERVATION-AFFINITY-TYPE],[values=VALUES]` | OPTIONAL FLAGS | A ReservationAffinity can be used to configure a Vertex AI resource (e.g., a DeployedModel) to draw its Compute Engine resources from a Shared Reservation, or exclusively from on-demand capacity. |
| `gcloud beta ai endpoints deploy-model` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account that the deployed model's container runs as. |
| `gcloud beta ai endpoints deploy-model` | `--spot` | OPTIONAL FLAGS | If true, schedule the deployment workload on Spot VMs. |
| `gcloud beta ai endpoints deploy-model` | `--tpu-topology=TPU_TOPOLOGY` | OPTIONAL FLAGS | CloudTPU topology to use for this deployment. |
| `gcloud beta ai endpoints deploy-model` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | OPTIONAL FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud beta ai endpoints deploy-model` | `--shared-resources=SHARED_RESOURCES` | OPTIONAL FLAGS | ID of the deployment\_resource\_pool or fully qualified identifier for the deployment\_resource\_pool. |
| `gcloud beta ai endpoints deploy-model` | `--shared-resources-region=SHARED_RESOURCES_REGION` | OPTIONAL FLAGS | Cloud region for the deployment\_resource\_pool. |
| `gcloud beta ai endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints direct-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints direct-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints direct-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints direct-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints direct-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints direct-raw-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints explain` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints explain` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints explain` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints explain` | `--deployed-model-id=DEPLOYED_MODEL_ID` | OPTIONAL FLAGS | Id of the deployed model. |
| `gcloud beta ai endpoints list` | `--gdc-zone=GDC_ZONE` | FLAGS | The name of the GDC zone. |
| `gcloud beta ai endpoints list` | `--list-model-garden-endpoints-only` | FLAGS | Whether to only list endpoints related to Model Garden. |
| `gcloud beta ai endpoints list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud beta ai endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ai endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ai endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ai endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ai endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta ai endpoints predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints raw-predict` | `--request=REQUEST` | REQUIRED FLAGS | The request to send to the endpoint. |
| `gcloud beta ai endpoints raw-predict` | `--http-headers=[HEADER=VALUE,...]` | OPTIONAL FLAGS | List of header and value pairs to send as part of the request. |
| `gcloud beta ai endpoints stream-direct-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints stream-direct-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints stream-direct-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints stream-direct-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints stream-direct-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints stream-direct-raw-predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of a JSON request. |
| `gcloud beta ai endpoints stream-raw-predict` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints stream-raw-predict` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints stream-raw-predict` | `--request=REQUEST` | REQUIRED FLAGS | The request to send to the endpoint. |
| `gcloud beta ai endpoints stream-raw-predict` | `--http-headers=[HEADER=VALUE,...]` | OPTIONAL FLAGS | List of header and value pairs to send as part of the request. |
| `gcloud beta ai endpoints undeploy-model` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints undeploy-model` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints undeploy-model` | `--deployed-model-id=DEPLOYED_MODEL_ID` | REQUIRED FLAGS | Id of the deployed model. |
| `gcloud beta ai endpoints undeploy-model` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | OPTIONAL FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud beta ai endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta ai endpoints update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |
| `gcloud beta ai endpoints update` | `--description=DESCRIPTION` | FLAGS | Description of the endpoint. |
| `gcloud beta ai endpoints update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the endpoint. |
| `gcloud beta ai endpoints update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta ai endpoints update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta ai endpoints update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud beta ai endpoints update` | `--clear-traffic-split` | FLAGS | Clears the traffic split map. |
| `gcloud beta ai endpoints update` | `--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]` | FLAGS | List of pairs of deployed model id and value to set as traffic split. |
| `gcloud beta ai endpoints update` | `--disable-request-response-logging` | FLAGS | Disable prediction request & response logging. |
| `gcloud beta ai endpoints update` | `--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE` | FLAGS | Prediction request & response sampling rate for logging to BigQuery table. |
| `gcloud beta ai endpoints update` | `--request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE` | FLAGS | BigQuery table uri for prediction request & response logging. |
| `gcloud alpha ai endpoints create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the endpoint. |
| `gcloud alpha ai endpoints create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the endpoint. |
| `gcloud alpha ai endpoints create` | `--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME` | OPTIONAL FLAGS | The Cloud KMS resource identifier of the customer managed encryption key used to protect a resource. |
| `gcloud alpha ai endpoints create` | `--endpoint-id=ENDPOINT_ID` | OPTIONAL FLAGS | User-specified ID of the endpoint. |
| `gcloud alpha ai endpoints create` | `--gdc-zone=GDC_ZONE` | OPTIONAL FLAGS | The name of the GDC zone. |
| `gcloud alpha ai endpoints create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha ai endpoints create` | `--network=NETWORK` | OPTIONAL FLAGS | The full name of the Google Compute Engine network to which the endpoint should be peered. |
| `gcloud alpha ai endpoints create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud alpha ai endpoints create` | `--request-response-logging-rate=REQUEST_RESPONSE_LOGGING_RATE` | OPTIONAL FLAGS | Prediction request & response sampling rate for logging to BigQuery table. |
| `gcloud alpha ai endpoints create` | `--request-response-logging-table=REQUEST_RESPONSE_LOGGING_TABLE` | OPTIONAL FLAGS | BigQuery table uri for prediction request & response logging. |
| `gcloud alpha ai endpoints delete` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud alpha ai endpoints delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the endpoint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `deploy-model` / `direct-predict` / `direct-raw-predict` / `explain` / `predict` / `raw-predict` / `stream-direct-predict` / `stream-direct-raw-predict` / `stream-raw-predict` / `undeploy-model` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists. The `direct-predict` / `direct-raw-predict` / `explain` / `predict` / `raw-predict` / `stream-direct-predict` / `stream-direct-raw-predict` / `stream-raw-predict` examples are included because they send a request (from a local file or the command line) to the endpoint they name; where one of them names the endpoint with the fixed ID `123`, it is written as `ENDPOINT_ID`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
