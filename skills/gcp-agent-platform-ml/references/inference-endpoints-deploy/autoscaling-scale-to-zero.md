---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling
---

# Scale To Zero (Preview)

The Scale To Zero feature (Preview) automatically scales model server deployments to zero replicas when there is no traffic, resulting in no billing during this time. Enable it with `min_replica_count=0` in the `DedicatedResources` of a deploy-model request that targets the `v1beta1` API. Autoscaling in general is in [autoscaling.md](./autoscaling.md).

## Signature / Usage

### Deploy with Scale To Zero: gcloud

Use `gcloud beta ai endpoints deploy-model`; set `--min-replica-count=0` to enroll the deployment.

Adapted (not in the official docs): `--accelerator-type=` and `--accelerator-count=` do not exist in gcloud 593.0.0 (`beta`); the accelerator is set with `--accelerator=type=TYPE,count=COUNT`.

```bash
gcloud beta ai endpoints deploy-model ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=MODEL_ID \
    --display-name=DEPLOYED_MODEL_DISPLAY_NAME \
    --machine-type=MACHINE_TYPE \
    --accelerator=type=ACCELERATOR_TYPE,count=ACCELERATOR_COUNT \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --min-scaleup-period=300s \
    --idle-scaledown-period=300s
```

### Deploy with Scale To Zero: REST (`v1beta1`)

Adapted (not in the official docs): the source posts to `/v1/`; `scaleToZeroSpec` exists in `DedicatedResources` only in the aiplatform `v1beta1` Discovery document (not in `v1`), and the source says to target the v1beta1 version of the API, so the version is `v1beta1`.

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

Adapted (not in the official docs): the two trailing commas after `"idle_scaledown_period": "300s"` and after the closing brace of `scale_to_zero_spec` are removed (invalid JSON); the body stays `text` because of its unquoted number placeholders.

```text
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_DISPLAY_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "scale_to_zero_spec": {
          "min_scaleup_period": "300s",
          "idle_scaledown_period": "300s"
      }
    }
  }
}
```

## Notes

- When traffic reaches a scaled-down endpoint, a `429 - Model is not yet ready for inference. Please wait while model completes scale-up from zero, then try your request again` response is received, the request is dropped, and a scale-up signal is sent. The model server then scales up to `DedicatedResources.initial_replica_count` (default 1). The source's "Expected behaviors" section words the message as `Model is not yet ready for inference. Please wait and then try your request again`.
- Designed for deployments with long periods of no traffic on a regular basis, and endpoints that typically receive traffic during business hours and idle at other times.
- Optional parameters: `initial_replica_count` between 1 and `max_replica_count` (inclusive). `ScaleToZeroSpec.min_scaleup_period` is the duration (in seconds) before a model server is enrolled in Scale to Zero evaluation (it won't scale down to zero before this, even without traffic); `ScaleToZeroSpec.idle_scaledown_period` is the duration (in seconds) of no traffic before scaling down to zero replicas. For both: default 1 hour (3600s), minimum 5 minutes (300s), maximum 8 hours (28800s).
- Limitations: only single model deployments and one model per endpoint; no multi-host GPU or multi-host TPU deployments (single-host GPU or TPU deployments are compatible); cannot be enabled on shared public endpoints (all other endpoint types are compatible); without reservations, stockouts are possible when scaling back up (depending on machine type); DeployedModels scaled to zero for longer than 30 days (no traffic) are automatically undeployed.
- The gcloud 593.0.0 help for `gcloud beta ai endpoints deploy-model` says `--min-replica-count` 0 enrolls the deployment in the scale-to-zero feature, that DeploymentResourcePools (model-cohosting) are not supported for scale-to-zero deployments, and lists `--initial-replica-count`, `--min-scaleup-period` and `--idle-scaledown-period` (beta track).
- Corrected from the official docs: the gcloud example wrote `--accelerator-type=ACCELERATOR_TYPE` and `--accelerator-count=ACCELERATOR_COUNT`; the gcloud 593.0.0 help for `gcloud beta ai endpoints deploy-model` has only `--accelerator=[count=COUNT],[type=TYPE]`.
- Corrected from the official docs: the REST sample posts to `POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel` and its body ends `"idle_scaledown_period": "300s",` followed by `},`.
- Omitted: the source's Python Scale To Zero sample, which has a syntax error (no comma after `accelerator_count=ACCELERATOR_COUNT`) and runs into an unrelated script fragment.
- The body mixes the proto field names `scale_to_zero_spec`, `min_scaleup_period` and `idle_scaledown_period` with camelCase keys; they are kept as written. The ProtoJSON format says "Parsers accept both the lowerCamelCase name (or the one specified by the json_name option) and the original proto field name." (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-28), and the body parses offline into the `aiplatform_v1beta1` `DeployModelRequest` with protobuf 6.33.6 `json_format.Parse`. The `v1beta1` Discovery document names them `scaleToZeroSpec`, `minScaleupPeriod` and `idleScaledownPeriod`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [autoscaling.md](./autoscaling.md)
- [configure-compute.md](./configure-compute.md)
- [undeploy-model.md](./undeploy-model.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/endpoints/deploy-model
