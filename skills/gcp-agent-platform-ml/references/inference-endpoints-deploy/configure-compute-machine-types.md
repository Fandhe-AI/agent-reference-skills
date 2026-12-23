---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute
---

# Configure compute resources for inference: machine types

Agent Platform allocates nodes to handle online and batch inferences. When you deploy a custom-trained model or an AutoML tabular model to an `Endpoint`, or request batch inferences, you choose the machine type of these nodes; machine types differ in vCPUs per node, memory per node and pricing. GPUs and coscheduling are in [configure-compute.md](./configure-compute.md).

## Signature / Usage

### Where to specify compute resources

Online inference: for a custom-trained model or an AutoML tabular model, specify the machine type (and, optionally, GPU configuration) in the `dedicatedResources.machineSpec` field of the `DeployedModel` when you deploy the `Model` to an `Endpoint`; for other types of AutoML models, Agent Platform configures the machine types automatically. Batch inference: specify it in the `dedicatedResources.machineSpec` field of the `BatchPredictionJob`.

A `deployModel` request body with `dedicatedResources.machineSpec` (from the autoscaling page; a template with unquoted number placeholders, so shown as `text`):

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

## Options / Props

### Machine types: CPU, E2

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `e2-standard-2` | 2 | 8 |
| `e2-standard-4` | 4 | 16 |
| `e2-standard-8` | 8 | 32 |
| `e2-standard-16` | 16 | 64 |
| `e2-standard-32` | 32 | 128 |
| `e2-highmem-2` | 2 | 16 |
| `e2-highmem-4` | 4 | 32 |
| `e2-highmem-8` | 8 | 64 |
| `e2-highmem-16` | 16 | 128 |
| `e2-highcpu-2` | 2 | 2 |
| `e2-highcpu-4` | 4 | 4 |
| `e2-highcpu-8` | 8 | 8 |
| `e2-highcpu-16` | 16 | 16 |
| `e2-highcpu-32` | 32 | 32 |

### Machine types: CPU, N1

Using a CPU-only N1 machine type in `me-west1` isn't supported.

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `n1-standard-2` | 2 | 7.5 |
| `n1-standard-4` | 4 | 15 |
| `n1-standard-8` | 8 | 30 |
| `n1-standard-16` | 16 | 60 |
| `n1-standard-32` | 32 | 120 |
| `n1-highmem-2` | 2 | 13 |
| `n1-highmem-4` | 4 | 26 |
| `n1-highmem-8` | 8 | 52 |
| `n1-highmem-16` | 16 | 104 |
| `n1-highmem-32` | 32 | 208 |
| `n1-highcpu-4` | 4 | 3.6 |
| `n1-highcpu-8` | 8 | 7.2 |
| `n1-highcpu-16` | 16 | 14.4 |
| `n1-highcpu-32` | 32 | 28.8 |

### Machine types: CPU, N2

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `n2-standard-2` | 2 | 8 |
| `n2-standard-4` | 4 | 16 |
| `n2-standard-8` | 8 | 32 |
| `n2-standard-16` | 16 | 64 |
| `n2-standard-32` | 32 | 128 |
| `n2-standard-48` | 48 | 192 |
| `n2-standard-64` | 64 | 256 |
| `n2-standard-80` | 80 | 320 |
| `n2-standard-96` | 96 | 384 |
| `n2-standard-128` | 128 | 512 |
| `n2-highmem-2` | 2 | 16 |
| `n2-highmem-4` | 4 | 32 |
| `n2-highmem-8` | 8 | 64 |
| `n2-highmem-16` | 16 | 128 |
| `n2-highmem-32` | 32 | 256 |
| `n2-highmem-48` | 48 | 384 |
| `n2-highmem-64` | 64 | 512 |
| `n2-highmem-80` | 80 | 640 |
| `n2-highmem-96` | 96 | 768 |
| `n2-highmem-128` | 128 | 864 |
| `n2-highcpu-2` | 2 | 2 |
| `n2-highcpu-4` | 4 | 4 |
| `n2-highcpu-8` | 8 | 8 |
| `n2-highcpu-16` | 16 | 16 |
| `n2-highcpu-32` | 32 | 32 |
| `n2-highcpu-48` | 48 | 48 |
| `n2-highcpu-64` | 64 | 64 |
| `n2-highcpu-80` | 80 | 80 |
| `n2-highcpu-96` | 96 | 96 |

### Machine types: CPU, N2D

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `n2d-standard-2` | 2 | 8 |
| `n2d-standard-4` | 4 | 16 |
| `n2d-standard-8` | 8 | 32 |
| `n2d-standard-16` | 16 | 64 |
| `n2d-standard-32` | 32 | 128 |
| `n2d-standard-48` | 48 | 192 |
| `n2d-standard-64` | 64 | 256 |
| `n2d-standard-80` | 80 | 320 |
| `n2d-standard-96` | 96 | 384 |
| `n2d-standard-128` | 128 | 512 |
| `n2d-standard-224` | 224 | 896 |
| `n2d-highmem-2` | 2 | 16 |
| `n2d-highmem-4` | 4 | 32 |
| `n2d-highmem-8` | 8 | 64 |
| `n2d-highmem-16` | 16 | 128 |
| `n2d-highmem-32` | 32 | 256 |
| `n2d-highmem-48` | 48 | 384 |
| `n2d-highmem-64` | 64 | 512 |
| `n2d-highmem-80` | 80 | 640 |
| `n2d-highmem-96` | 96 | 768 |
| `n2d-highcpu-2` | 2 | 2 |
| `n2d-highcpu-4` | 4 | 4 |
| `n2d-highcpu-8` | 8 | 8 |
| `n2d-highcpu-16` | 16 | 16 |
| `n2d-highcpu-32` | 32 | 32 |
| `n2d-highcpu-48` | 48 | 48 |
| `n2d-highcpu-64` | 64 | 64 |
| `n2d-highcpu-80` | 80 | 80 |
| `n2d-highcpu-96` | 96 | 96 |
| `n2d-highcpu-128` | 128 | 128 |
| `n2d-highcpu-224` | 224 | 224 |

### Machine types: CPU, N4

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `n4-standard-8` | 8 | 32 |
| `n4-standard-16` | 16 | 64 |
| `n4-standard-32` | 32 | 128 |
| `n4-standard-48` | 48 | 192 |
| `n4-standard-64` | 64 | 256 |
| `n4-standard-80` | 80 | 320 |
| `n4-highcpu-8` | 8 | 16 |
| `n4-highcpu-16` | 16 | 32 |
| `n4-highcpu-32` | 32 | 64 |
| `n4-highcpu-48` | 48 | 96 |
| `n4-highcpu-64` | 64 | 128 |
| `n4-highcpu-80` | 80 | 160 |
| `n4-highmem-8` | 8 | 64 |
| `n4-highmem-16` | 16 | 128 |
| `n4-highmem-32` | 32 | 256 |
| `n4-highmem-48` | 48 | 384 |
| `n4-highmem-64` | 64 | 512 |
| `n4-highmem-80` | 80 | 640 |

### Machine types: CPU, C2

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `c2-standard-4` | 4 | 16 |
| `c2-standard-8` | 8 | 32 |
| `c2-standard-16` | 16 | 64 |
| `c2-standard-30` | 30 | 120 |
| `c2-standard-60` | 60 | 240 |

### Machine types: CPU, C2D

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `c2d-standard-2` | 2 | 8 |
| `c2d-standard-4` | 4 | 16 |
| `c2d-standard-8` | 8 | 32 |
| `c2d-standard-16` | 16 | 64 |
| `c2d-standard-32` | 32 | 128 |
| `c2d-standard-56` | 56 | 224 |
| `c2d-standard-112` | 112 | 448 |
| `c2d-highcpu-2` | 2 | 4 |
| `c2d-highcpu-4` | 4 | 8 |
| `c2d-highcpu-8` | 8 | 16 |
| `c2d-highcpu-16` | 16 | 32 |
| `c2d-highcpu-32` | 32 | 64 |
| `c2d-highcpu-56` | 56 | 112 |
| `c2d-highcpu-112` | 112 | 224 |
| `c2d-highmem-2` | 2 | 16 |
| `c2d-highmem-4` | 4 | 32 |
| `c2d-highmem-8` | 8 | 64 |
| `c2d-highmem-16` | 16 | 128 |
| `c2d-highmem-32` | 32 | 256 |
| `c2d-highmem-56` | 56 | 448 |
| `c2d-highmem-112` | 112 | 896 |

### Machine types: CPU, C3

| Name | vCPUs | Memory (GB) |
|---|---|---|
| `c3-highcpu-4` | 4 | 8 |
| `c3-highcpu-8` | 8 | 16 |
| `c3-highcpu-22` | 22 | 44 |
| `c3-highcpu-44` | 44 | 88 |
| `c3-highcpu-88` | 88 | 176 |
| `c3-highcpu-176` | 176 | 352 |

### Machine types: GPU

| Series | Name | vCPUs | Memory (GB) | GPUs |
|---|---|---|---|---|
| A2 | `a2-highgpu-1g` | 12 | 85 | 1 (A100 40GB) |
| A2 | `a2-highgpu-2g` | 24 | 170 | 2 (A100 40GB) |
| A2 | `a2-highgpu-4g` | 48 | 340 | 4 (A100 40GB) |
| A2 | `a2-highgpu-8g` | 96 | 680 | 8 (A100 40GB) |
| A2 | `a2-megagpu-16g` | 96 | 1360 | 16 (A100 40GB) |
| A2 | `a2-ultragpu-1g` | 12 | 170 | 1 (A100 80GB) |
| A2 | `a2-ultragpu-2g` | 24 | 340 | 2 (A100 80GB) |
| A2 | `a2-ultragpu-4g` | 48 | 680 | 4 (A100 80GB) |
| A2 | `a2-ultragpu-8g` | 96 | 1360 | 8 (A100 80GB) |
| A3 | `a3-highgpu-1g` | 26 | 234 | 1 (H100 80GB) |
| A3 | `a3-highgpu-2g` | 52 | 468 | 2 (H100 80GB) |
| A3 | `a3-highgpu-4g` | 104 | 936 | 4 (H100 80GB) |
| A3 | `a3-highgpu-8g` | 208 | 1872 | 8 (H100 80GB) |
| A3 | `a3-edgegpu-8g` | 208 | 1872 | 8 (H100 80GB) |
| A3 | `a3-ultragpu-8g` | 224 | 2952 | 8 (H200 141GB) |
| A4 | `a4-highgpu-8g` | 224 | 3,968 | 8 (NVIDIA B200) |
| A4X | `a4x-highgpu-4g` | 140 | 884 | 4 (NVIDIA GB200) |
| G2 | `g2-standard-4` | 4 | 16 | 1 (NVIDIA L4) |
| G2 | `g2-standard-8` | 8 | 32 | 1 (NVIDIA L4) |
| G2 | `g2-standard-12` | 12 | 48 | 1 (NVIDIA L4) |
| G2 | `g2-standard-16` | 16 | 64 | 1 (NVIDIA L4) |
| G2 | `g2-standard-24` | 24 | 96 | 2 (NVIDIA L4) |
| G2 | `g2-standard-32` | 32 | 128 | 1 (NVIDIA L4) |
| G2 | `g2-standard-48` | 48 | 192 | 4 (NVIDIA L4) |
| G2 | `g2-standard-96` | 96 | 384 | 8 (NVIDIA L4) |
| G4 | `g4-standard-48` | 48 | 180 | 1 (NVIDIA RTX PRO 6000) |
| G4 | `g4-standard-96` | 96 | 360 | 2 (NVIDIA RTX PRO 6000) |
| G4 | `g4-standard-192` | 192 | 720 | 4 (NVIDIA RTX PRO 6000) |
| G4 | `g4-standard-384` | 384 | 1440 | 8 (NVIDIA RTX PRO 6000) |

## Notes

- The tables compare the available machine types for serving inferences from custom-trained models and AutoML tabular models. The GPU table merges the source's per-series tables (A2, A3, A4, A4X, G2, G4); the GPU model from each source table header is written next to the GPU count. For TPU accelerator types the source links to the Cloud TPU VMs deployment page.
- Gemini Enterprise Agent Platform reserves approximately 1 vCPU on each replica for running system processes, so running the source's machine-type notebook on a single-core machine type is comparable to using a 2-core machine type for serving inferences.
- To find the ideal machine type, the source recommends loading the model on multiple machine types and measuring latency, cost, concurrency and throughput. Although larger machines cost more, they can lower overall cost because fewer replicas are required; this is particularly evident for GPUs. Prices are not copied; see https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing.
- Managing cost and availability: the source points to autoscaling (see [autoscaling.md](./autoscaling.md)), Compute Engine reservations and Spot VMs (Spot VMs have significant discounts, but Compute Engine might preemptively stop or delete them at any time).
- Compute Engine machine types in general are in `gcp-compute`; endpoint-type choice and online prediction basics are in `gcp-agent-platform`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-compute.md](./configure-compute.md)
- [autoscaling.md](./autoscaling.md)
- [deploy-model-console.md](./deploy-model-console.md)
- Compute Engine machine types: https://docs.cloud.google.com/compute/docs/machine-resource
