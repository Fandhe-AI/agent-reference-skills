---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute
---

# Configure TPUs for serverless training

TPU part of the serverless training compute page: a worker pool can use a TPU VM (TPU v2, v3, v5e, v6e or 7x). A TPU VM worker pool must be the only worker pool of the job and must use one replica. Machine types, GPUs, GPUDirect networking and boot disks are on the companion page.

## Signature / Usage

### TPU VM worker pool (config.yaml)

A TPU VM worker pool must be the only worker pool and must have one replica. TPU v2 / v3:

Adapted (not in the official docs): wrote `workerPoolSpecs` as a list (`- machineSpec:`); `CustomJobSpec.workerPoolSpecs` is an array of `WorkerPoolSpec` in the `aiplatform.v1` Discovery document.

```yaml
workerPoolSpecs:
  - machineSpec:
      machineType: cloud-tpu
      acceleratorType: TPU_V2
      acceleratorCount: 8
    replicaCount: 1
    containerSpec:
      imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

TPU v5e:

Adapted (not in the official docs): wrote `workerPoolSpecs` as a list (`- machineSpec:`); `CustomJobSpec.workerPoolSpecs` is an array of `WorkerPoolSpec` in the `aiplatform.v1` Discovery document.

```yaml
workerPoolSpecs:
  - machineSpec:
      machineType: ct5lp-hightpu-4t
      tpuTopology: 4x4
    replicaCount: 1
    containerSpec:
      imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

Pass the file with `--config`:

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

Vertex AI SDK for Python:

Adapted (not in the official docs): changed the import `from google.cloud.aiplatform import aiplatform` to `from google.cloud import aiplatform`, the import that the other Python samples on the same page use.

```python
from google.cloud import aiplatform

job = aiplatform.CustomContainerTrainingJob(
    display_name='DISPLAY_NAME',
    location='us-west1',
    project='PROJECT_ID',
    staging_bucket="gs://CLOUD_STORAGE_URI",
    container_uri='CONTAINER_URI')

job.run(machine_type='ct5lp-hightpu-4t', tpu_topology='2x2')
```

## Options / Props

### TPU worker pool settings (`machineSpec`, `replicaCount`)

TPU v5e topologies:

| Machine type | Topology | TPU chips | VMs | Recommended use |
|--------------|----------|-----------|-----|-----------------|
| `ct5lp-hightpu-1t` | 1x1 | 1 | 1 | Small to medium scale training |
| `ct5lp-hightpu-4t` | 2x2 | 4 | 1 | Small to medium scale training |
| `ct5lp-hightpu-8t` | 2x4 | 8 | 1 | Small to medium scale training |
| `ct5lp-hightpu-4t` | 2x4 | 8 | 2 | Small to medium scale training |
| `ct5lp-hightpu-4t` | 4x4 | 16 | 4 | Large-scale training |
| `ct5lp-hightpu-4t` | 4x8 | 32 | 8 | Large-scale training |
| `ct5lp-hightpu-4t` | 8x8 | 64 | 16 | Large-scale training |
| `ct5lp-hightpu-4t` | 8x16 | 128 | 32 | Large-scale training |
| `ct5lp-hightpu-4t` | 16x16 | 256 | 64 | Large-scale training |

TPU v5e machine types:

| | `ct5lp-hightpu-1t` | `ct5lp-hightpu-4t` | `ct5lp-hightpu-8t` |
|---|---|---|---|
| v5e chips | 1 | 4 | 8 |
| vCPUs | 24 | 112 | 224 |
| RAM (GB) | 48 | 192 | 384 |
| NUMA nodes | 1 | 1 | 2 |
| Likelihood of preemption | High | Medium | Low |

TPU v6e topologies:

| Machine type | Topology | TPU chips | VMs | Recommended use |
|--------------|----------|-----------|-----|-----------------|
| `ct6e-standard-1t` | 1x1 | 1 | 1 | Small to medium scale training |
| `ct6e-standard-8t` | 2x4 | 8 | 1 | Small to medium scale training |
| `ct6e-standard-4t` | 2x2 | 4 | 1 | Small to medium scale training |
| `ct6e-standard-4t` | 2x4 | 8 | 2 | Small to medium scale training |
| `ct6e-standard-4t` | 4x4 | 16 | 4 | Large-scale training |
| `ct6e-standard-4t` | 4x8 | 32 | 8 | Large-scale training |
| `ct6e-standard-4t` | 8x8 | 64 | 16 | Large-scale training |
| `ct6e-standard-4t` | 8x16 | 128 | 32 | Large-scale training |
| `ct6e-standard-4t` | 16x16 | 256 | 64 | Large-scale training |

TPU v6e machine types:

| | `ct6e-standard-1t` | `ct6e-standard-4t` | `ct6e-standard-8t` |
|---|---|---|---|
| v6e chips | 1 | 4 | 8 |
| vCPUs | 44 | 180 | 180 |
| RAM (GB) | 48 | 720 | 1440 |
| NUMA nodes | 2 | 1 | 2 |
| Likelihood of preemption | High | Medium | Low |

TPU 7x topologies (all use `tpu7x-standard-4t`):

| Topology | TPU chips | VMs | Scope |
|----------|-----------|-----|-------|
| 2x2x1 | 4 | 1 | Single-host |
| 2x2x2 | 8 | 2 | Multi-host |
| 2x2x4 | 16 | 4 | Multi-host |
| 2x4x4 | 32 | 8 | Multi-host |
| 4x4x4 | 64 | 16 | Multi-host |
| 4x4x8 | 128 | 32 | Multi-host |
| 4x8x8 | 256 | 64 | Multi-host |
| 8x8x8 | 512 | 128 | Multi-host |
| 8x8x16 | 1024 | 256 | Multi-host |

## Notes

- TPU worker pool settings (`machineSpec`, `replicaCount`):
  - v2: `machineType: cloud-tpu`, `acceleratorType: TPU_V2`, `acceleratorCount`: 8 for a single TPU or "32 or multiple of 32" for TPU Pods, `replicaCount: 1`
  - v3: `machineType: cloud-tpu`, `acceleratorType: TPU_V3`, `acceleratorCount`: 8 for a single TPU or "32+" for TPU Pods, `replicaCount: 1`
  - v5e: requires JAX 0.4.6+, TensorFlow 2.15+ or PyTorch 2.1+; `machineType` one of `ct5lp-hightpu-1t`, `ct5lp-hightpu-4t`, `ct5lp-hightpu-8t`; `tpuTopology` per table; `replicaCount: 1`
  - v6e: requires Python 3.10+, JAX 0.4.37+, PyTorch 2.1+ using PJRT as default runtime, or TensorFlow using only tf-nightly runtime version 2.18+; `machineType` `ct6e` (as written in the source; the table lists `ct6e-standard-*`); `tpuTopology` per table; `replicaCount: 1`
  - 7x: requires Python 3.12+; recommended stable combination for functionality tests and workload migration: JAX + JAX Lib `jax-0.8.1.dev20251104`, `jaxlib-0.8.1.dev2025104`, stable libtpu `libtpu-0.0.27`; `machineType: tpu7x-standard-4t`; `tpuTopology` per table; `replicaCount: 1`
- Corrected from the official docs: the TPU v5e Python sample reads `from google.cloud.aiplatform import aiplatform`; the other Python samples on the same page import `from google.cloud import aiplatform`, which is used here.
- Source inconsistency: the TPU v6e text says "Set `machineSpec.machineType` to `ct6e`.", while the v6e tables and the machine type list use `ct6e-standard-1t` / `ct6e-standard-4t` / `ct6e-standard-8t`.
- GPU and TPU regional availability: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#accelerators.
- TPU machine specifications are documented under Compute Engine and Cloud TPU (`gcp-compute`).
- Large TPU topologies (TPU Pods, multi-host topologies): try these configurations in a disposable project first.
- Adapted from the official docs: the source's TPU `config.yaml` examples write `workerPoolSpecs:` as a mapping (`workerPoolSpecs:` followed by `  machineSpec:`). In the `aiplatform.v1` Discovery document `GoogleCloudAiplatformV1CustomJobSpec.workerPoolSpecs` is an array of `GoogleCloudAiplatformV1WorkerPoolSpec`, so the examples here use a one-element list. gcloud 593.0.0 also accepts the mapping form (its `--config` help example uses it, and a local conversion with the bundled `aiplatform` v1 messages turned it into a one-element `workerPoolSpecs` list); the list form matches the REST type and is converted the same way.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-compute.md](./configure-compute.md)
- [distributed-training.md](./distributed-training.md)
- [use-reservations.md](./use-reservations.md)
