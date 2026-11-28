---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling
---

# Scale inference nodes (autoscaling)

When you deploy a model for online inference as a `DeployedModel`, set `dedicatedResources.maxReplicaCount` greater than `dedicatedResources.minReplicaCount` to let inference nodes scale automatically. `minReplicaCount` must be at least 1 unless you use the Scale To Zero feature (Preview), described in [autoscaling-scale-to-zero.md](./autoscaling-scale-to-zero.md). The inference nodes for batch inference don't automatically scale.

## Signature / Usage

### Configure autoscaling during deployment: gcloud

Use `gcloud ai endpoints deploy-model`. For the gcloud CLI the metric keyword is slightly different: `cpu-usage`, `gpu-duty-cycle`, `dcgm-fi-dev-gpu-util`, `vllm-gpu-cache-usage-perc`, `vllm-num-requests-waiting`, `request-counts-per-minute`.

Adapted (not in the official docs): `--accelerator-type=` and `--accelerator-count=` do not exist in gcloud 593.0.0 `gcloud ai endpoints deploy-model`; the accelerator is set with `--accelerator=type=TYPE,count=COUNT`.

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=MODEL_ID \
    --display-name=DEPLOYED_MODEL_DISPLAY_NAME \
    --machine-type=MACHINE_TYPE \
    --accelerator=type=ACCELERATOR_TYPE,count=ACCELERATOR_COUNT \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --autoscaling-metric-specs=METRIC_NAME=TARGET_THRESHOLD
```

### Configure autoscaling during deployment: REST

Method `projects.locations.endpoints.deployModel`.

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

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
      "autoscalingMetricSpecs": [
        {
          "metricName": "METRIC_NAME",
          "target": TARGET_THRESHOLD
        }
      ]
    }
  }
}
```

Pub/Sub Queue Size autoscaling (Preview) needs the `v1beta1` method, because `monitoredResourceLabels` is supported only in `v1beta1`:

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

In the request body, configure `autoscalingMetricSpecs` as follows:

```text
      "autoscalingMetricSpecs": [
        {
          "metricName": "pubsub.googleapis.com/subscription/num_undelivered_messages",
          "target": TARGET_THRESHOLD,
          "monitoredResourceLabels": {
            "project_id": "PUBSUB_SUBSCRIPTION_PROJECT_ID",
            "subscription_id": "PUBSUB_SUBSCRIPTION_ID"
          }
        }
      ]
```

### Configure autoscaling during deployment: Python

The Python SDK configures autoscaling through parameter names in the `deploy()` call: `autoscaling_target_cpu_utilization`, `autoscaling_target_accelerator_duty_cycle`, `autoscaling_target_dcgm_fi_dev_gpu_util`, `autoscaling_target_vllm_gpu_cache_usage_perc`, `autoscaling_target_vllm_num_requests_waiting`, `autoscaling_target_request_count_per_minute`. The sample uses concurrency-based autoscaling.

```python
from google.cloud import aiplatform

# Initialize Agent Platform
aiplatform.init(project="PROJECT_ID", location="LOCATION")

# Get the model from Model Registry
model = aiplatform.Model("MODEL_ID")

# Get the endpoint
endpoint = aiplatform.Endpoint("ENDPOINT_ID")

# Deploy the model to the endpoint
model.deploy(
  endpoint=endpoint,
  machine_type="MACHINE_TYPE",
  accelerator_type="ACCELERATOR_TYPE",
  accelerator_count=ACCELERATOR_COUNT,
  min_replica_count=MIN_REPLICA_COUNT,
  max_replica_count=MAX_REPLICA_COUNT,
  autoscaling_target_request_count_per_minute=TARGET_THRESHOLD,
)
```

### Update the autoscaling configuration: REST

Method `projects.locations.endpoints.mutateDeployedModel`.

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:mutateDeployedModel
```

Adapted (not in the official docs): `updateMask` is a string (`format: google-fieldmask`) in the aiplatform v1 Discovery document, not an object with `paths`; the same three paths are written in lowerCamelCase and joined with commas, as the FieldMask JSON encoding requires (the body stays `text` because of its unquoted number placeholders).

```text
{
  "deployedModel": {
    "id": "DEPLOYED_MODEL_ID",
    "dedicatedResources": {
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "autoscalingMetricSpecs": [
        {
          "metricName": "METRIC_NAME",
          "target": TARGET_THRESHOLD
        }
      ]
    }
  },
  "updateMask": "dedicatedResources.minReplicaCount,dedicatedResources.maxReplicaCount,dedicatedResources.autoscalingMetricSpecs"
}
```

For Pub/Sub Queue Size (Preview) use the `v1beta1` `mutateDeployedModel` method:

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:mutateDeployedModel
```

## Notes

- Supported autoscaling metrics (`METRIC_NAME`, with the target value `TARGET_THRESHOLD`): CPU utilization `aiplatform.googleapis.com/prediction/online/cpu/utilization` (percentage 0-100, default target 60%); GPU utilization `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` (percentage 0-100, default target 60%); DCGM GPU utilization (Preview) `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` (percentage 0-100, disabled by default); vLLM GPU KV cache usage percentage (Preview) `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` (percentage 0-100, disabled by default); vLLM number of requests waiting (Preview) `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` (integer, requests waiting per replica, disabled by default); Request count `aiplatform.googleapis.com/prediction/online/request_count` (integer, requests per minute per replica, disabled by default); Pub/Sub Queue Size (Preview, `v1beta1` API only, no Google Cloud CLI support) `pubsub.googleapis.com/subscription/num_undelivered_messages` (integer, undelivered messages per replica, disabled by default).
- Specify the exact metric identifier from that list; other metrics exported to Cloud Monitoring aren't supported as autoscaling targets. For `prometheus.googleapis.com/*` metrics, omit the `/gauge` suffix that appears in Monitoring.
- Default behaviour: without dedicated GPU resources, replicas scale so CPU usage matches the default 60% target. With `machineSpec.accelerator_count` greater than 0, replicas scale so CPU or GPU usage, whichever is higher, matches the 60% target. A deployment configured to scale based only on CPU usage won't scale up even if GPU usage is high.
- Pub/Sub Queue Size: `monitoredResourceLabels` is supported only in the `v1beta1` API; `PUBSUB_SUBSCRIPTION_ID` has a maximum length of 63 characters. In Python only `aiplatform_v1beta1` is supported.
- The REST request bodies are templates with unquoted number placeholders (`ACCELERATOR_COUNT`, `MIN_REPLICA_COUNT`, `MAX_REPLICA_COUNT`, `TARGET_THRESHOLD`), so they are shown as `text`; they are valid JSON once the placeholders are replaced with numbers. The Pub/Sub block is a fragment of the request body.
- Corrected from the official docs: the gcloud example wrote `--accelerator-type=ACCELERATOR_TYPE` and `--accelerator-count=ACCELERATOR_COUNT`; the gcloud 593.0.0 help for `gcloud ai endpoints deploy-model` has only `--accelerator=[count=COUNT],[type=TYPE]` (type choices are lowercase, for example `nvidia-l4`, while the source's REST example value is `NVIDIA_L4`).
- Adapted from the official docs: the mutate body's `"updateMask": {"paths": [...]}` object became a comma-joined string, because the aiplatform v1 Discovery document types `MutateDeployedModelRequest.updateMask` as a string (`format: google-fieldmask`). The source's paths `dedicated_resources.min_replica_count`, `dedicated_resources.max_replica_count` and `dedicated_resources.autoscaling_metric_specs` are written as `dedicatedResources.minReplicaCount`, `dedicatedResources.maxReplicaCount` and `dedicatedResources.autoscalingMetricSpecs`: `field_mask.proto` says "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions." (https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto, retrieved 2026-11-28). The ProtoJSON format page says the same for JSON: "When representing a FieldMask in JSON, the original field names are converted from snake_case to lowerCamelCase." (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-28). Parsing the source's snake_case string offline into `MutateDeployedModelRequest` with protobuf 6.33.6 `json_format.Parse` fails with "Path name dedicated_resources.min_replica_count must not contain "_"s"; the lowerCamelCase string parses to the three snake_case proto paths. Each path exists in the Discovery document (`DeployedModel.dedicatedResources` with `minReplicaCount`, `maxReplicaCount` and `autoscalingMetricSpecs`).
- Mutable fields: you can't change the machine type or switch between `DedicatedResources` and `AutomaticResources`; the only scaling fields you can change are `min_replica`, `max_replica`, `required_replica` and `AutoscalingMetricSpec` (`DedicatedResources` only). List every field to update in `updateMask`; unlisted fields are ignored. The `DeployedModel` must be in a `DEPLOYED` state, with at most one active mutate operation per deployed model. `mutateDeployedModel` also lets you enable or disable container logging.
- Partial deployment: by default a deployment succeeds only when the number of inference nodes reaches `minReplicaCount` before the deployment request timeout; otherwise it is marked as failed and the resources are released. Setting `dedicatedResources.requiredReplicaCount` below `minReplicaCount` marks the operation successful once that count is reached; deployment continues until `minReplicaCount`, and if it isn't reached in time an error for the failed replicas is returned in `DeployedModel.status.message`.
- Quota for Custom model serving is reserved from `maxReplicaCount` of each deployed model in the project and region (not active replicas); billing is based on the active replicas. Example: `a2-highgpu-2g` (24 vCPUs and 2 GPUs per replica) with `maxReplicaCount` 5 reserves 120 CPUs and 10 GPUs. If the sum exceeds the serving quota, a new deployment or a `maxReplicaCount` increase fails with a quota error; lower `maxReplicaCount` with `mutateDeployedModel` to release quota. Batch inference uses `BatchDedicatedResources.startingReplicaCount` and ignores `BatchDedicatedResources.maxReplicaCount`.
- Scaling lag: replicas are adjusted every 15 seconds using data from the previous 5-minute window; `target # of replicas = Ceil(current # of replicas * (current utilization / target utilization))`; the highest target of the window is chosen, so scale-up happens within 15 seconds but a sudden increase during the window prevents scale-down. Start-up also takes VM provisioning, container download and model loading time; run a load test, and provision enough `min_replicas` for the expected baseline traffic.
- Each replica runs only a single container: single-threaded code on a multi-core machine, or a model that calls another service, may keep nodes from scaling up. The source recommends starting with one worker or thread per core and adjusting.
- Omitted: the source's Pub/Sub Python sample and its second mutate example (deployed model `2464520679043629056`, also with an `update_mask` object). The source shows no gcloud command for updating the autoscaling configuration.
- Name mapping: Vertex AI Online Inference is Gemini Enterprise Agent Platform Online Inference.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [autoscaling-scale-to-zero.md](./autoscaling-scale-to-zero.md)
- [configure-compute.md](./configure-compute.md)
- [rolling-deployment.md](./rolling-deployment.md)
- [undeploy-model.md](./undeploy-model.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model
- REST: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel
