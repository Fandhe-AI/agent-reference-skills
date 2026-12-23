---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute
---

# Configure compute resources for inference: GPUs and coscheduling

Optional GPU accelerators for inference nodes, and coscheduling (Preview) of multiple replicas of the same model on one multi-GPU VM, optionally with NVIDIA multi-instance GPU (MIG) partitions. Machine types and where to set them are in [configure-compute-machine-types.md](./configure-compute-machine-types.md).

## Signature / Usage

### Coschedule replicas: gcloud

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --machine-type=MACHINE_TYPE \
  --accelerator=type=ACC_TYPE,count=ACC_COUNT \
  --traffic-split=0=100
```

### Coschedule replicas: REST (`v1beta1`)

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```

Adapted (not in the official docs): removed a stray extra quote after `"ACC_COUNT"` (invalid JSON); the body stays `text` because of its unquoted number placeholders.

```text
{
  "deployedModel": {
    "model": "projects/PROJECT_NUMBER/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACC_TYPE",
        "gpuPartitionSize": "GPU_PARTITION_SIZE",
        "acceleratorCount": "ACC_COUNT"
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "autoscalingMetricSpecs": [
        {
          "metricName": "aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle",
          "target": 70
        }
      ]
    }
  }
}
```

Save the request body in a file named `request.json`, and execute the following command.

Adapted (not in the official docs): added the `Authorization` header with an access token, which the source's command omits (the aiplatform Discovery document requires OAuth 2.0 scopes; the header form is the one the other REST examples of this category use).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

The response is a long-running operation (`GoogleLongrunningOperation`), not an empty body, and a 2xx status does not mean that the model is deployed. Get the operation by its `name` with `endpoints.operations.get` (`GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/OPERATION_NAME`, where `OPERATION_NAME` is the returned `name`) until `done` is `true`; then `error` is set if the deployment failed, and `response` holds the result if it succeeded.

### Coschedule replicas: Python

Adapted (not in the official docs): replaced the leftover `<var>MODEL</var>` markup with `MODEL`.

```python
endpoint.deploy(
    model=MODEL,
    machine_type=MACHINE_TYPE,
    min_replica_count=MIN_REPLICA_COUNT,
    max_replica_count=MAX_REPLICA_COUNT,
    accelerator_type=ACC_TYPE,
    gpu_partition_size=GPU_PARTITION_SIZE,
    accelerator_count=ACC_COUNT
)
```

`MODEL` is the model object returned by:

```python
model = aiplatform.Model(model_name=model_name)
```

## Options / Props

### Valid numbers of optional GPUs per N1 machine type

| Machine type | NVIDIA Tesla V100 | NVIDIA Tesla P4 | NVIDIA Tesla T4 |
|---|---|---|---|
| `n1-standard-2` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-4` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-8` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-16` | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-32` | 4, 8 | 2, 4 | 2, 4 |
| `n1-highmem-2` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-4` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-8` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-16` | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-32` | 4, 8 | 2, 4 | 2, 4 |
| `n1-highcpu-2` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-4` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-8` | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-16` | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-32` | 4, 8 | 2, 4 | 2, 4 |

### Coscheduling support by machine type (Preview)

| Machine type | Coschedule | Coschedule + MIG |
|---|---|---|
| `a2-highgpu-1g` | N/A | Yes |
| `a2-highgpu-2g` | Yes | Yes |
| `a2-highgpu-4g` | Yes | Yes |
| `a2-highgpu-8g` | Yes | Yes |
| `a2-ultragpu-1g` | N/A | Yes |
| `a2-ultragpu-2g` | Yes | Yes |
| `a2-ultragpu-4g` | Yes | Yes |
| `a2-ultragpu-8g` | Yes | Yes |
| `a3-edgegpu-8g` | Yes | Yes |
| `a3-highgpu-1g` | N/A | Yes |
| `a3-highgpu-2g` | Yes | Yes |
| `a3-highgpu-4g` | Yes | Yes |
| `a3-highgpu-8g` | Yes | Yes |
| `a3-megagpu-8g` | Yes | Yes |
| `a3-ultragpu-8g` | Yes | Yes |
| `a4-highgpu-8g` | Yes | Yes |
| `g4-standard-48` | N/A | Yes |
| `g4-standard-96` | Yes | Yes |
| `g4-standard-192` | Yes | Yes |
| `g4-standard-384` | Yes | Yes |

## Notes

- Optional GPUs: some configurations, such as the A2 and G2 series, have a fixed number of GPUs built in; others, such as the N1 series, let you add GPUs. You can only use GPUs when the `Model` is based on a TensorFlow SavedModel or uses a custom container designed to take advantage of GPUs (not for scikit-learn or XGBoost models). GPU availability varies by region. You can use only one type of GPU for a `DeployedModel` or `BatchPredictionJob`, with the per-machine-type limits in the table above. Optional GPUs incur additional costs.
- GPUs are not recommended for AutoML tabular models (no worthwhile performance benefit), and specifying GPUs during AutoML model deployment isn't supported in the Google Cloud console.
- `me-west1`: N1 series machine types are supported only when combined with an NVIDIA Tesla T4 GPU accelerator; a CPU-only N1 machine type isn't supported there.
- A4X (`a4x-highgpu-4g`): the Gemini Enterprise Agent Platform SLA doesn't apply to the A4X machine series; it requires a minimum replica count of 18 (purchased per rack, minimum 18 VMs).
- Coscheduling (Preview): deploy multiple replicas of the same model onto one VM with multiple GPUs (for example `a3-highgpu-8g`, which has eight NVIDIA H100 GPUs); each replica can be assigned to one or more GPUs, or with MIG to a partition of one GPU. For machine types that have only one GPU, no coscheduling is needed. Limitations: all coscheduled replicas must be the same model version; deployment resource pools (model co-hosting) aren't supported.
- In the preview, NVIDIA MIG is supported for the Agent Platform API and REST API, but not for the Google Cloud CLI (the gcloud 593.0.0 help for `gcloud ai endpoints deploy-model` nevertheless lists `--gpu-partition-size`). When MIG is enabled you can't use GPU sharing, so `accelerator_count` must be 1 when `gpu_partition_size` is specified.
- Placeholders: `MIN_REPLICA_COUNT` / `MAX_REPLICA_COUNT` are the minimum and maximum number of nodes; the node count never goes below the minimum or above the maximum, and the gcloud description of the maximum adds "One VM is required for every 2 replicas to be deployed." `MACHINE_TYPE` must be from the accelerator-optimized family; the Python description says "In the preview, only `a3-highgpu-8g` is supported", and the REST description gives the default `n1-standard-2`. `ACC_TYPE` should correspond to `MACHINE_TYPE` (for `a3-highgpu-8g`, `nvidia-h100-80gb`) or, in the REST and Python descriptions, to `GPU_PARTITION_SIZE`. `GPU_PARTITION_SIZE` is for example `"1g.10gb"` (see the GKE Multi-instance GPU partitions list). `ACC_COUNT` is the number of GPUs each replica can use: at least 1 and no more than the GPUs in the machine (1 to 8 for `a3-highgpu-8g`).
- Billing is based on the number of VMs used, not the number of GPUs; monitor it in Metrics Explorer (Agent Platform Endpoint > Prediction > Machine count). Because replicas share a VM, the deployment can't spread across multiple VMs and zones until the replica count exceeds a single VM; for high availability, Google recommends deploying on at least two nodes (VMs).
- Corrected from the official docs: the source's coscheduling table also has the rows `| a2-highgpu-16g | Yes | Yes |` and `| a4x-highgpu-8g | Yes | Yes |`. Neither name is listed as a Compute Engine machine type: the accelerator-optimized machine family page (https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines, retrieved 2026-11-28) lists the A2 Standard machine types `a2-highgpu-1g`, `a2-highgpu-2g`, `a2-highgpu-4g`, `a2-highgpu-8g` and `a2-megagpu-16g` (16 GPUs), and under "A4X machine type (NVIDIA GB200)" the single type `a4x-highgpu-4g` (A4X Max is `a4x-maxgpu-4g-metal`); the machine-type tables in [configure-compute-machine-types.md](./configure-compute-machine-types.md) also use `a2-megagpu-16g` and `a4x-highgpu-4g`. The source doesn't say whether `a2-megagpu-16g` or `a4x-highgpu-4g` supports coscheduling, so both rows are removed rather than renamed.
- The REST URL uses `PROJECT_ID`, while the source's replacement list names only `PROJECT_NUMBER` (used in the model path); both are kept as the source writes them.
- Corrected from the official docs: the request body has `"acceleratorCount": "ACC_COUNT""` (a stray quote).
- Adapted from the official docs: the source's curl command is `curl -X POST -H "Content-Type: application/json; charset=utf-8" -d @request.json ...` without an `Authorization` header (its PowerShell variant has an empty `$headers = @{  }`).
- Corrected from the official docs: the Python sample has `model=<var>MODEL</var>,` (leftover HTML markup); it is `model=MODEL,`.
- Corrected from the official docs: after the `deployModel` request the source says "You should receive a successful status code (2xx) and an empty response." In the `aiplatform.v1beta1` Discovery document `aiplatform.projects.locations.endpoints.deployModel` returns `GoogleLongrunningOperation`, whose `done` is "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available."; the operation is read with `aiplatform.projects.locations.endpoints.operations.get` (`GET v1beta1/{+name}`).
- Omitted: the PowerShell variant and the Console steps. The source's links to Compute Engine reservations, Spot VMs and autoscaling for managing cost and availability are separate pages.
- Compute Engine VMs, GPUs and reservations in general are in `gcp-compute`.
- NVIDIA P100 GPUs reached end of support on September 15, 2026, and the source's N1 table no longer lists them.
- Source: https://docs.cloud.google.com/compute/docs/eol/p100-eos (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-compute-machine-types.md](./configure-compute-machine-types.md)
- [autoscaling.md](./autoscaling.md)
- [rolling-deployment.md](./rolling-deployment.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model
