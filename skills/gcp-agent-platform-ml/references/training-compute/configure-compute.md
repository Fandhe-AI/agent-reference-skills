---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute
---

# Configure compute resources for serverless training

Serverless training (Vertex AI Serverless Training, now Gemini Enterprise Agent Platform Serverless Training) runs training code on one or more VMs. Machine type, GPUs and boot disk are set per worker pool in a `WorkerPoolSpec`. VMs with more compute resources can speed up training and let you work with larger datasets, but can incur greater training costs; GPUs incur additional costs. This page lists machine types, GPU types and valid accelerator counts, GPUDirect networking and boot disk options; TPUs are on the companion page [configure-compute-tpu.md](./configure-compute-tpu.md).

## Signature / Usage

### Machine type

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

### GPUs (config.yaml)

GPUs are specified through a `config.yaml` file passed with `--config`.

Adapted (not in the official docs): restored the YAML indentation of `acceleratorCount`, which the source places at column 0 so that the file does not parse as YAML; it belongs to `machineSpec`, and wrote `workerPoolSpecs` as a list (`- machineSpec:`): `CustomJobSpec.workerPoolSpecs` is an array of `WorkerPoolSpec` in the `aiplatform.v1` Discovery document.

```yaml
workerPoolSpecs:
  - machineSpec:
      machineType: MACHINE_TYPE
      acceleratorType: ACCELERATOR_TYPE
      acceleratorCount: ACCELERATOR_COUNT
    replicaCount: REPLICA_COUNT
    containerSpec:
      imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

### Boot disk (config.yaml)

Adapted (not in the official docs): restored the YAML indentation of `bootDiskType` and `bootDiskSizeGb`, which the source places at column 0 so that the file does not parse as YAML; they belong to `diskSpec`, and wrote `workerPoolSpecs` as a list (`- machineSpec:`): `CustomJobSpec.workerPoolSpecs` is an array of `WorkerPoolSpec` in the `aiplatform.v1` Discovery document.

```yaml
workerPoolSpecs:
  - machineSpec:
      machineType: MACHINE_TYPE
    diskSpec:
      bootDiskType: DISK_TYPE
      bootDiskSizeGb: DISK_SIZE
    replicaCount: REPLICA_COUNT
    containerSpec:
      imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

## Options / Props

### Valid `acceleratorCount` per machine type

| Machine type | Accelerator type | Valid counts |
|--------------|------------------|--------------|
| `a3-megagpu-8g` | `NVIDIA_H100_MEGA_80GB` | 8 |
| `a3-highgpu-1g` | `NVIDIA_H100_80GB` | 1 |
| `a3-highgpu-2g` | `NVIDIA_H100_80GB` | 2 |
| `a3-highgpu-4g` | `NVIDIA_H100_80GB` | 4 |
| `a3-highgpu-8g` | `NVIDIA_H100_80GB` | 8 |
| `a3-ultragpu-8g` | `NVIDIA_H200_141GB` | 8 |
| `a4-highgpu-8g` | `NVIDIA_B200` | 8 |
| `a4x-highgpu-4g` | `NVIDIA_GB200` | 4 |
| `a2-ultragpu-1g` / `a2-ultragpu-2g` / `a2-ultragpu-4g` / `a2-ultragpu-8g` | `NVIDIA_A100_80GB` | 1 / 2 / 4 / 8 |
| `a2-highgpu-1g` / `a2-highgpu-2g` / `a2-highgpu-4g` / `a2-highgpu-8g` | `NVIDIA_TESLA_A100` | 1 / 2 / 4 / 8 |
| `a2-megagpu-16g` | `NVIDIA_TESLA_A100` | 16 |
| `g2-standard-4`, `g2-standard-8`, `g2-standard-12`, `g2-standard-16`, `g2-standard-32` | `NVIDIA_L4` | 1 |
| `g2-standard-24` | `NVIDIA_L4` | 2 |
| `g2-standard-48` | `NVIDIA_L4` | 4 |
| `g2-standard-96` | `NVIDIA_L4` | 8 |
| `g4-standard-48` / `g4-standard-96` / `g4-standard-192` / `g4-standard-384` | `NVIDIA_RTX_PRO_6000` | 1 / 2 / 4 / 8 |

N1 machine types (empty = not supported):

| Machine type | `NVIDIA_TESLA_P4` | `NVIDIA_TESLA_P100` | `NVIDIA_TESLA_T4` | `NVIDIA_TESLA_V100` |
|--------------|-------------------|---------------------|-------------------|---------------------|
| `n1-standard-4`, `n1-standard-8`, `n1-highmem-2`, `n1-highmem-4`, `n1-highmem-8` | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |
| `n1-standard-16`, `n1-highmem-16` | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 2, 4, 8 |
| `n1-standard-32`, `n1-highmem-32` | 2, 4 | 2, 4 | 2, 4 | 4, 8 |
| `n1-standard-64`, `n1-standard-96`, `n1-highmem-64`, `n1-highmem-96`, `n1-highcpu-96` | 4 |  | 4 | 8 |
| `n1-highcpu-16` | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 2, 4, 8 |
| `n1-highcpu-32` | 2, 4 | 2, 4 | 2, 4 | 4, 8 |
| `n1-highcpu-64` | 4 | 4 | 4 | 8 |

## Notes

- Where the `WorkerPoolSpec` goes (for distributed training each worker pool can use different settings):
  - `CustomJob`: `CustomJob.jobSpec.workerPoolSpecs` (gcloud: `--worker-pool-spec` or `--config` on `gcloud ai custom-jobs create`)
  - `HyperparameterTuningJob`: `HyperparameterTuningJob.trialJobSpec.workerPoolSpecs` (gcloud: `--config` on `gcloud ai hp-tuning-jobs create`)
  - `TrainingPipeline` without hyperparameter tuning: `TrainingPipeline.trainingTaskInputs.workerPoolSpecs`
  - `TrainingPipeline` with hyperparameter tuning: `TrainingPipeline.trainingTaskInputs.trialJobSpec.workerPoolSpecs`
- Corrected from the official docs: the source writes `gcloud ai hpt-tuning-jobs create`; the command group in the gcloud reference is `gcloud ai hp-tuning-jobs`.
- GPU requirements: GPUs require an A2, N1 or G2 machine type per the prose (the compatibility table also lists A3, A4, A4X and G4). Smaller machine types such as `n1-highmem-2` with GPUs might cause logging to fail for some workloads because of CPU constraints; if logs stop, choose a larger machine type. The GPU type must be available in the job's location, and the configuration must provide enough vCPUs and memory (for example `n1-standard-32` has 32 vCPUs and 120 GB, each `NVIDIA_TESLA_V100` provides up to 12 vCPUs and 76 GB, so at least 4 V100 are needed). 4 `NVIDIA_TESLA_P100` provide only up to 64 vCPUs and up to 208 GB in all regions and zones.
- Machine types (`machineSpec.machineType`) (Each replica runs on a separate VM of the given type. `*` = must be used with certain GPUs or TPUs. `†` = available only in `us-central1`, `us-east1` and `us-west1`.):
  - A4X (`*`): `a4x-highgpu-4g`
  - A4 (`*`): `a4-highgpu-8g`
  - A3 (`*`): `a3-ultragpu-8g`, `a3-megagpu-8g`, `a3-highgpu-1g`, `a3-highgpu-2g`, `a3-highgpu-4g`, `a3-highgpu-8g`
  - A2 (`*`): `a2-ultragpu-1g`, `a2-ultragpu-2g`, `a2-ultragpu-4g`, `a2-ultragpu-8g`, `a2-highgpu-1g`, `a2-highgpu-2g`, `a2-highgpu-4g`, `a2-highgpu-8g`, `a2-megagpu-16g`
  - G2 (`*`): `g2-standard-4`, `g2-standard-8`, `g2-standard-12`, `g2-standard-16`, `g2-standard-24`, `g2-standard-32`, `g2-standard-48`, `g2-standard-96`
  - G4 (`*`): `g4-standard-48`, `g4-standard-96`, `g4-standard-192`, `g4-standard-384`
  - TPU (`*`): `cloud-tpu`, `ct5lp-hightpu-1t`, `ct5lp-hightpu-4t`, `ct5lp-hightpu-8t`, `ct6e-standard-1t`, `ct6e-standard-4t`, `ct6e-standard-8t`, `tpu7x-standard-4t`
  - E2: `e2-standard-4`, `e2-standard-8`, `e2-standard-16`, `e2-standard-32`, `e2-highmem-2`, `e2-highmem-4`, `e2-highmem-8`, `e2-highmem-16`, `e2-highcpu-16`, `e2-highcpu-32`
  - N4 standard: `n4-standard-2`, `n4-standard-4`, `n4-standard-8`, `n4-standard-16`, `n4-standard-32`, `n4-standard-48`, `n4-standard-64`, `n4-standard-80`
  - N4 highmem: `n4-highmem-2`, `n4-highmem-4`, `n4-highmem-8`, `n4-highmem-16`, `n4-highmem-32`, `n4-highmem-48`, `n4-highmem-64`, `n4-highmem-80`
  - N4 highcpu: `n4-highcpu-2`, `n4-highcpu-4`, `n4-highcpu-8`, `n4-highcpu-16`, `n4-highcpu-32`, `n4-highcpu-48`, `n4-highcpu-64`, `n4-highcpu-80`
  - N4D standard (`†`): `n4d-standard-4`, `n4d-standard-8`, `n4d-standard-16`, `n4d-standard-32`, `n4d-standard-48`, `n4d-standard-64`, `n4d-standard-80`, `n4d-standard-96`
  - N4D highmem (`†`): `n4d-highmem-2`, `n4d-highmem-4`, `n4d-highmem-8`, `n4d-highmem-16`, `n4d-highmem-32`, `n4d-highmem-48`, `n4d-highmem-64`, `n4d-highmem-80`, `n4d-highmem-96`
  - N4D highcpu (`†`): `n4d-highcpu-8`, `n4d-highcpu-16`, `n4d-highcpu-32`, `n4d-highcpu-48`, `n4d-highcpu-64`, `n4d-highcpu-80`, `n4d-highcpu-96`
  - N2 standard: `n2-standard-4`, `n2-standard-8`, `n2-standard-16`, `n2-standard-32`, `n2-standard-48`, `n2-standard-64`, `n2-standard-80`
  - N2 highmem: `n2-highmem-2`, `n2-highmem-4`, `n2-highmem-8`, `n2-highmem-16`, `n2-highmem-32`, `n2-highmem-48`, `n2-highmem-64`, `n2-highmem-80`
  - N2 highcpu: `n2-highcpu-16`, `n2-highcpu-32`, `n2-highcpu-48`, `n2-highcpu-64`, `n2-highcpu-80`
  - N2D standard (`†`): `n2d-standard-4`, `n2d-standard-8`, `n2d-standard-16`, `n2d-standard-32`, `n2d-standard-48`, `n2d-standard-64`, `n2d-standard-80`, `n2d-standard-96`, `n2d-standard-128`, `n2d-standard-224`
  - N2D highmem (`†`): `n2d-highmem-2`, `n2d-highmem-4`, `n2d-highmem-8`, `n2d-highmem-16`, `n2d-highmem-32`, `n2d-highmem-48`, `n2d-highmem-64`, `n2d-highmem-80`, `n2d-highmem-96`
  - N2D highcpu (`†`): `n2d-highcpu-16`, `n2d-highcpu-32`, `n2d-highcpu-48`, `n2d-highcpu-64`, `n2d-highcpu-80`, `n2d-highcpu-96`, `n2d-highcpu-128`, `n2d-highcpu-224`
  - N1 standard: `n1-standard-4`, `n1-standard-8`, `n1-standard-16`, `n1-standard-32`, `n1-standard-64`, `n1-standard-96`
  - N1 highmem: `n1-highmem-2`, `n1-highmem-4`, `n1-highmem-8`, `n1-highmem-16`, `n1-highmem-32`, `n1-highmem-64`, `n1-highmem-96`
  - N1 highcpu: `n1-highcpu-16`, `n1-highcpu-32`, `n1-highcpu-64`, `n1-highcpu-96`
  - C4 standard (`†`): `c4-standard-8`, `c4-standard-16`, `c4-standard-24`, `c4-standard-32`, `c4-standard-48`, `c4-standard-96`, `c4-standard-144`, `c4-standard-192`, `c4-standard-288`
  - C4 highmem (`†`): `c4-highmem-8`, `c4-highmem-16`, `c4-highmem-24`, `c4-highmem-32`, `c4-highmem-48`, `c4-highmem-96`, `c4-highmem-144`, `c4-highmem-192`, `c4-highmem-288`
  - C4 highcpu (`†`): `c4-highcpu-8`, `c4-highcpu-16`, `c4-highcpu-24`, `c4-highcpu-32`, `c4-highcpu-48`, `c4-highcpu-96`, `c4-highcpu-144`, `c4-highcpu-192`, `c4-highcpu-288`
  - C4D standard (`†`): `c4d-standard-8`, `c4d-standard-16`, `c4d-standard-32`, `c4d-standard-48`, `c4d-standard-64`, `c4d-standard-96`, `c4d-standard-192`, `c4d-standard-384`
  - C4D highmem (`†`): `c4d-highmem-8`, `c4d-highmem-16`, `c4d-highmem-32`, `c4d-highmem-48`, `c4d-highmem-64`, `c4d-highmem-96`, `c4d-highmem-192`, `c4d-highmem-384`
  - C4D highcpu (`†`): `c4d-highcpu-16`, `c4d-highcpu-32`, `c4d-highcpu-48`, `c4d-highcpu-64`, `c4d-highcpu-96`, `c4d-highcpu-192`, `c4d-highcpu-384`
  - C3 standard (`†`): `c3-standard-4`, `c3-standard-8`, `c3-standard-22`, `c3-standard-44`, `c3-standard-88`, `c3-standard-176`
  - C3 highmem (`†`): `c3-highmem-4`, `c3-highmem-8`, `c3-highmem-22`, `c3-highmem-44`, `c3-highmem-88`, `c3-highmem-176`
  - C3 highcpu (`†`): `c3-highcpu-8`, `c3-highcpu-22`, `c3-highcpu-44`, `c3-highcpu-88`, `c3-highcpu-176`
  - C2: `c2-standard-4`, `c2-standard-8`, `c2-standard-16`, `c2-standard-30`, `c2-standard-60`
  - M1: `m1-ultramem-40`, `m1-ultramem-80`, `m1-ultramem-160`, `m1-megamem-96`
- GPU types (`machineSpec.acceleratorType`):
  - `NVIDIA_GB200`: Requires obtaining capacity using shared reservations; includes GPUDirect-RDMA
  - `NVIDIA_B200`: Capacity via shared reservations or Spot VMs recommended; includes GPUDirect-RDMA
  - `NVIDIA_H100_MEGA_80GB`: Capacity via shared reservations or Spot VMs recommended; includes GPUDirect-TCPXO
  - `NVIDIA_H100_80GB`
  - `NVIDIA_H200_141GB`: Capacity via shared reservations or Spot VMs recommended; includes GPUDirect-RDMA
  - `NVIDIA_A100_80GB`
  - `NVIDIA_TESLA_A100`: NVIDIA A100 40GB
  - `NVIDIA_TESLA_P4`
  - `NVIDIA_TESLA_P100`: "NVIDIA P100 GPUs reach end of support on September 15, 2026."
  - `NVIDIA_TESLA_T4`
  - `NVIDIA_TESLA_V100`
  - `NVIDIA_L4`
  - `NVIDIA_RTX_PRO_6000`
- GPUDirect networking:
  - `a3-megagpu-8g`: Hardware: 8 NVIDIA H100 GPUs; Networking: GPUDirect-TCPXO; up to 200 Gbps on the primary NIC; 8 secondary NICs, each up to 200 Gbps for GPU data transfer
  - `a4x-highgpu-4g`: Hardware: 4 GB200 GPUs; Networking: GPUDirect-RDMA (RoCE); 2 host NICs at 400 Gbps; 6 NICs up to 2400 Gbps for GPU data transfer
  - `a3-ultragpu-8g`, `a4-highgpu-8g`: Hardware: 8 NVIDIA H200 / B200 GPUs; Networking: GPUDirect-RDMA (RoCE); 2 host NICs at 400 Gbps; 8 NICs up to 3200 Gbps for GPU data transfer
- Boot disk (`diskSpec`); data written to the boot disk is temporary and can't be retrieved after training completes:
  - `diskSpec.bootDiskType`: Values: `pd-standard`, `pd-ssd`, `hyperdisk-balanced`; Default: `pd-ssd`; `hyperdisk-balanced` for `a3-ultragpu-8g`, `a4-highgpu-8g` and the N4D, C4 and C4D machine types
  - `diskSpec.bootDiskSizeGb`: Values: integer from 100 to 64,000 inclusive; Default: `100`
- The source also shows Console steps and Java, Node.js and Python (`aiplatform.gapic.JobServiceClient`) CustomJob samples; they were omitted. The gapic samples use `NVIDIA_TESLA_K80`, which the `aiplatform` v1 Discovery document describes as "Deprecated: Nvidia Tesla K80 GPU has reached end of support, see https://cloud.google.com/compute/docs/eol/k80-eol."
- Corrected from the official docs: the source's GPU `config.yaml` has `acceleratorCount: ACCELERATOR_COUNT` and the boot disk `config.yaml` has `bootDiskType: DISK_TYPE` / `bootDiskSizeGb: DISK_SIZE` at column 0, followed by `  replicaCount: REPLICA_COUNT`; as written neither file parses as YAML (PyYAML: "mapping values are not allowed here" at the `replicaCount` line). The keys are indented under `machineSpec` / `diskSpec`, the `MachineSpec` / `DiskSpec` fields they belong to in the `aiplatform` v1 Discovery document.
- Source inconsistency: the GPU text says "you must use an A2, N1, or G2 machine type", while the compatibility table also lists A3, A4, A4X and G4 machine types.
- For jobs that use Dynamic Workload Scheduler or Spot VMs, set the `scheduling.strategy` field of the `CustomJob`.
- Reservations, Spot VMs and Dynamic Workload Scheduler help with cost and availability; see the reservations page here, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms and https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.
- Deprecated: "NVIDIA P100 GPUs reach end of support on September 15, 2026." (https://docs.cloud.google.com/compute/docs/eol/p100-eos, as quoted in the source). That date has passed: the end-of-support page (retrieved 2026-12-24) says that after it you cannot create or access any Google Cloud resources that run P100 GPUs, including Agent Platform jobs, although the source's tables still list `NVIDIA_TESLA_P100`.
- GPU and TPU regional availability: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#accelerators. For `NCCL_DEBUG=INFO` troubleshooting set it in `containerSpec.env` of all GPU nodes; with RDMA add `source /usr/local/gib/scripts/set_nccl_env.sh` at the beginning of the training command.
- Machine type specifications are documented under Compute Engine (`gcp-compute`); the generative-AI side of Agent Platform is in `gcp-agent-platform`. The REST reference for `CustomJob` is at https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest and the gcloud reference at https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create.
- Large GPU counts (for example the 8- and 16-GPU machine types above): try these configurations in a disposable project first.
- Adapted from the official docs: the source's `config.yaml` examples write `workerPoolSpecs:` as a mapping (`workerPoolSpecs:` followed by `  machineSpec:`). In the `aiplatform.v1` Discovery document `GoogleCloudAiplatformV1CustomJobSpec.workerPoolSpecs` is an array of `GoogleCloudAiplatformV1WorkerPoolSpec`, so the examples here use a one-element list. gcloud 593.0.0 also accepts the mapping form (its `--config` help example uses it, and a local conversion with the bundled `aiplatform` v1 messages turned it into a one-element `workerPoolSpecs` list); the list form matches the REST type and is converted the same way.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-compute-tpu.md](./configure-compute-tpu.md)
- [distributed-training.md](./distributed-training.md)
- [use-reservations.md](./use-reservations.md)
