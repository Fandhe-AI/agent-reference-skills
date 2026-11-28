---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training
---

# Distributed training with Reduction Server

Reduction Server is an all-reduce algorithm that can increase throughput and reduce latency for multi-node distributed training on NVIDIA GPUs. It runs as the third worker pool (`workerPoolSpecs[2]`) of a distributed serverless training job. Worker pool layout, `CLUSTER_SPEC` and `TF_CONFIG` are on the companion page.

## Signature / Usage

### Create a job with Reduction Server

Use the Reduction Server container image for the third worker pool (`workerPoolSpecs[2]`):

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=n1-highmem-96,replica-count=1,accelerator-type=NVIDIA_TESLA_V100,accelerator-count=8,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=n1-highmem-96,replica-count=4,accelerator-type=NVIDIA_TESLA_V100,accelerator-count=8,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=n1-highcpu-16,replica-count=16,container-image-uri=us-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest
```

### Custom container support

To add Reduction Server support to a custom container, add this line to the Dockerfile:

```dockerfile
RUN echo "deb https://packages.cloud.google.com/apt google-fast-socket main" | tee /etc/apt/sources.list.d/google-fast-socket.list && \
    curl -s -L https://packages.cloud.google.com/apt/doc/apt-key.gpg | apt-key add - && \
    apt update && apt install -y google-reduction-server
```

## Notes

- Reduction Server prerequisites:
  - Workers: Distributed training with GPU workers
  - Framework: TensorFlow or PyTorch configured for multi-host data-parallel GPU training with NCCL all-reduce (other NCCL frameworks might work)
  - Containers on `workerPoolSpecs[0]` and `workerPoolSpecs[1]`: A prebuilt TensorFlow training container, version 2.3 or later; or a prebuilt PyTorch training container, version 1.4 or later; or a custom container with NCCL 2.7 or later and the `google-reduction-server` package
- Reduction Server image URIs (`containerSpec.imageUri` of `workerPoolSpecs[2]`):
  - US: `us-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`
  - Europe: `europe-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`
  - Asia: `asia-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`
- Reduction Server sizing and tuning:
  - Bandwidth: Total network bandwidth of the third pool must match or exceed the total of the first and second pools. Example: 5 `n1-highmem-96` nodes with 8 `NVIDIA_TESLA_V100` each, 100 Gbps per node = 500 Gbps; 16 `n1-highcpu-16` nodes at 32 Gbps = 512 Gbps
  - Reducer machine type: `n1-highcpu-16` recommended; a general-purpose N1/N2 VM with at least 16 vCPU providing 32 Gbps egress bandwidth (`n1-highcpu-16`, `n2-highcpu-16`) is a good choice
  - Reducer count: Total egress bandwidth of workers and reducers should be the same; for example 8 `a2-megagpu-16g` workers need at least 25 `n1-highcpu-16` reducers (`8 workers * 100 Gbps / 32 Gbps`)
  - Horovod: Set `HOROVOD_FUSION_THRESHOLD` to at least 128 MB, that is `134217728` (`128 * 1024 * 1024`)
  - PyTorch DDP: `bucket_cap_mb` in the `DistributedDataParallel` constructor; default 25 MB, recommended 64 (64 MB)
- Choosing the multi-region closest to the training location might reduce latency.
- Machine types and accelerators: see [configure-compute.md](./configure-compute.md). Compute Engine network bandwidth tables are in `gcp-compute`.
- The example job uses 5 GPU nodes with 8 `NVIDIA_TESLA_V100` each and 16 reducers: try such configurations in a disposable project first.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-training.md](./distributed-training.md)
- [configure-compute.md](./configure-compute.md)
