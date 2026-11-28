---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime
---

# Optimized TensorFlow runtime

The optimized TensorFlow runtime serves TensorFlow models faster and at lower cost than the open source based prebuilt TensorFlow Serving containers, using Google's proprietary and open source technologies. No code changes are needed: you choose a serving container image that uses it. It is backward compatible with the prebuilt TensorFlow Serving containers, but the performance impact varies by model type. Optimization happens when Agent Platform uploads a model, before it runs; after deployment the optimization log is added to the inference log.

## Signature / Usage

### Create a model with an optimized TensorFlow runtime container

Deploying works like other prebuilt TensorFlow Serving containers; only the image and the optional flags differ. For example, `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest` can be replaced by `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-8:latest`.

```python
from google.cloud.aiplatform import gapic as aip
PROJECT_ID = PROJECT_ID
REGION = LOCATION
API_ENDPOINT = f"{REGION}-aiplatform.googleapis.com"
PARENT = f"projects/{PROJECT_ID}/locations/{REGION}"

client_options = {"api_endpoint": API_ENDPOINT}
model_service_client = aip.ModelServiceClient(client_options=client_options)
tf_opt_model_dict = {
    "display_name": "DISPLAY_NAME",
    "metadata_schema_uri": "",
    "artifact_uri": "MODEL_URI",
    "container_spec": {
        "image_uri": "us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest",
        "args": [
            # The optimized TensorFlow runtime includes the following
            # options that can be set here.
            # "--allow_precompilation=true" - enable XLA precompilation
            # "--allow_compression=true" - enable
            #    model compression optimization
        ],
    },
}
tf_opt_model = model_service_client.upload_model(
    parent=PARENT,
    model=tf_opt_model_dict).result(timeout=180).model
```

## Options / Props

### Available container images

| ML framework version | Supported accelerators (and CUDA version, if applicable) | End of patch and support date | End of availability | Supported images |
|---|---|---|---|---|
| nightly | CPU only | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` |
| nightly | GPU (CUDA 12.x) | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` |
| nightly | Cloud TPU | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` |
| 2.17 | CPU only | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` |
| 2.17 | GPU (CUDA 12.x) | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` |
| 2.17 | Cloud TPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` |
| 2.16 | CPU only | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | GPU (CUDA 12.x) | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | Cloud TPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.15 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | Cloud TPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.12 | CPU only | May 15, 2024 | May 15, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 2.11 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

## Notes

- Optimization flags: `allow_precompilation` set to `true` enables model XLA precompilation (optional, disabled by default). It happens when the first request with a new batch size arrives and takes between several seconds and several minutes; it works best for requests with large batch sizes. `allow_compression` set to `true` enables model compression optimization (disabled by default; "a small impact on model precision", test it before production). `disable_optimizer` set to `true` runs models without optimization. Both features can be enabled at the same time.
- TFRT: the TFRT CPU is enabled in all CPU container images except version 2.8; set `use_tfrt` to `false` to disable it. The TFRT GPU is available on nightly GPU images and stable GPU images 2.13 and later; set `use_tfrt` and `allow_precompilation` to `true` to enable it (side effects such as increased latency on the first request).
- XLA precompilation: with a warmup requests file, include batch sizes that represent what the model will receive (a large number of requests slows down model server startup). For requests with different batch sizes, consider server-side batching with a set of fixed values for `allow_batch_sizes`. XLA precompilation adds memory overhead, so some large models might fail with an out of memory error on the GPU; test it before enabling it in production.
- Limits: not compatible with older NVIDIA GPUs such as Tesla P4 and Tesla P100; supports only sampled Shapley explainability at this time.
- Images: the source lists image URIs only for nightly and 2.17; the Supported images cells of 2.16 to 2.8 are empty in the source. The deploy example names `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-8:latest` as the replacement for `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest`.
- Stable images are bound to a specific TensorFlow version and maintained for the same duration as the matching open source build; they are backward compatible, but in rare cases a model trained on an older version might not work with a newer container. Nightly images include the latest optimizations, are primarily experimental and are not covered by the Agent Platform SLA. Nightly names include `nightly`.
- Other optimizations: tabular Keras models and tabular estimator / wide-n-deep models (deprecated) run their expensive parts on GPUs and the rest on CPUs; the TPU images automatically partition and optimize models for Cloud TPU.
- Pricing: "Deploying models using the optimized TensorFlow runtime doesn't incur additional charges"; charges are based on the number of VMs and accelerators used.
- The source suggests private endpoints for latency-sensitive models served with the optimized TensorFlow runtime.
- Vertex Explainable AI is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- Replace the uppercase placeholders with your values (string values need quotes in Python).
- The source's sample is the Python `ModelServiceClient`; a T5x notebook is linked from the source. Related generative-AI serving is in `gcp-agent-platform`; TPU and GPU VM details are in `gcp-compute`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-container-requirements.md](./custom-container-requirements.md)
- [exporting-model-artifacts.md](./exporting-model-artifacts.md)
