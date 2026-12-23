---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints
---

# gcloud ai endpoints (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus the EXAMPLES of one read-only command on a split page that has no GA command (see Notes; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ai endpoints deploy-model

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints deploy-model ENDPOINT_ID \
    --region=REGION \
    --display-name=DISPLAY_NAME \
    --model=MODEL
```

### gcloud beta ai endpoints describe

```text
NAME
    gcloud beta ai endpoints describe - describe an existing Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints describe (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta ai endpoints describe ENDPOINT_ID \
    --region=REGION
```

### gcloud beta ai endpoints direct-predict

```text
NAME
    gcloud beta ai endpoints direct-predict - run Vertex AI online direct
        prediction

SYNOPSIS
    gcloud beta ai endpoints direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints direct-predict ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
```

### gcloud beta ai endpoints direct-raw-predict

```text
NAME
    gcloud beta ai endpoints direct-raw-predict - run Vertex AI online direct
        raw prediction

SYNOPSIS
    gcloud beta ai endpoints direct-raw-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints direct-raw-predict ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
```

### gcloud beta ai endpoints explain

```text
NAME
    gcloud beta ai endpoints explain - request an online explanation from an
        Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints explain (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [--deployed-model-id=DEPLOYED_MODEL_ID]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints explain ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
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

```text
NAME
    gcloud beta ai endpoints predict - run Vertex AI online prediction

SYNOPSIS
    gcloud beta ai endpoints predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints predict ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
```

### gcloud beta ai endpoints raw-predict

```text
NAME
    gcloud beta ai endpoints raw-predict - run Vertex AI online raw prediction

SYNOPSIS
    gcloud beta ai endpoints raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints raw-predict ENDPOINT_ID \
    --region=REGION \
    --request=REQUEST
```

### gcloud beta ai endpoints stream-direct-predict

```text
NAME
    gcloud beta ai endpoints stream-direct-predict - run Vertex AI online
        stream direct prediction

SYNOPSIS
    gcloud beta ai endpoints stream-direct-predict (ENDPOINT : --region=REGION)
        --json-request=JSON_REQUEST [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints stream-direct-predict ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
```

### gcloud beta ai endpoints stream-direct-raw-predict

```text
NAME
    gcloud beta ai endpoints stream-direct-raw-predict - run Vertex AI online
        stream direct raw prediction

SYNOPSIS
    gcloud beta ai endpoints stream-direct-raw-predict
        (ENDPOINT : --region=REGION) --json-request=JSON_REQUEST
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints stream-direct-raw-predict ENDPOINT_ID \
    --region=REGION \
    --json-request=JSON_REQUEST
```

### gcloud beta ai endpoints stream-raw-predict

```text
NAME
    gcloud beta ai endpoints stream-raw-predict - run Vertex AI online stream
        raw prediction

SYNOPSIS
    gcloud beta ai endpoints stream-raw-predict (ENDPOINT : --region=REGION)
        --request=REQUEST [--http-headers=[HEADER=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints stream-raw-predict ENDPOINT_ID \
    --region=REGION \
    --request=REQUEST
```

### gcloud beta ai endpoints undeploy-model

```text
NAME
    gcloud beta ai endpoints undeploy-model - undeploy a model from an existing
        Vertex AI endpoint

SYNOPSIS
    gcloud beta ai endpoints undeploy-model (ENDPOINT : --region=REGION)
        --deployed-model-id=DEPLOYED_MODEL_ID
        [--traffic-split=[DEPLOYED_MODEL_ID=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints undeploy-model ENDPOINT_ID \
    --region=REGION \
    --deployed-model-id=DEPLOYED_MODEL_ID
```

### gcloud beta ai endpoints update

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta ai endpoints update ENDPOINT_ID \
    --region=REGION \
    --description=DESCRIPTION
```

### gcloud alpha ai endpoints create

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ai endpoints create \
    --display-name=DISPLAY_NAME
```

### gcloud alpha ai endpoints delete

```text
NAME
    gcloud alpha ai endpoints delete - delete an existing Vertex AI endpoint

SYNOPSIS
    gcloud alpha ai endpoints delete (ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ai endpoints delete ENDPOINT_ID \
    --region=REGION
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

## Notes

- Adapted from the official docs: the help of `gcloud alpha ai endpoints create` / `gcloud alpha ai endpoints delete` / `gcloud beta ai endpoints deploy-model` / `gcloud beta ai endpoints describe` / `gcloud beta ai endpoints direct-predict` / `gcloud beta ai endpoints direct-raw-predict` / `gcloud beta ai endpoints explain` / `gcloud beta ai endpoints predict` / `gcloud beta ai endpoints raw-predict` / `gcloud beta ai endpoints stream-direct-predict` / `gcloud beta ai endpoints stream-direct-raw-predict` / `gcloud beta ai endpoints stream-raw-predict` / `gcloud beta ai endpoints undeploy-model` / `gcloud beta ai endpoints update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud alpha ai endpoints create` / `gcloud alpha ai endpoints delete` / `gcloud beta ai endpoints deploy-model` / `gcloud beta ai endpoints direct-predict` / `gcloud beta ai endpoints direct-raw-predict` / `gcloud beta ai endpoints explain` / `gcloud beta ai endpoints predict` / `gcloud beta ai endpoints raw-predict` / `gcloud beta ai endpoints stream-direct-predict` / `gcloud beta ai endpoints stream-direct-raw-predict` / `gcloud beta ai endpoints stream-raw-predict` / `gcloud beta ai endpoints undeploy-model` / `gcloud beta ai endpoints update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud beta ai endpoints update` also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable forms) are on [ai-endpoints-1.md](./ai-endpoints-1.md).
- So that this split page has a code example, the EXAMPLES of `gcloud beta ai endpoints list` (a read-only command) are verbatim from `gcloud beta ai endpoints list --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23); the other alpha / beta commands on this page show NAME and SYNOPSIS only.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command on this page; the EXAMPLES of `gcloud beta ai endpoints list` come from its `--help` (see the line on the split page above). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
