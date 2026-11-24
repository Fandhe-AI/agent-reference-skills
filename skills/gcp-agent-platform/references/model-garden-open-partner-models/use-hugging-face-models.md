---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models
---

# Use Hugging Face Models

Model Garden can serve Hugging Face text embeddings, text-to-image, text generation, and image-text-to-text models. You can deploy supported models to Agent Platform or to Google Kubernetes Engine (GKE).

## Signature / Usage

### Deploy in Agent Platform (console)

1. In Model Garden, go to **Open models on Hugging Face** and click **Show more**.
2. Select a model.
3. Optional: set **Deployment environment** to Agent Platform and specify deployment details.
4. Click **Deploy**.

For GKE, select **GKE** as the **Deployment environment** and follow the deployment instructions.

### Tune a deployment (borrowed snippet)

The example below is a general SDK deployment with a fixed model (Meta Llama 3.3) and container image, not a Hugging Face model: to deploy the model you chose, use the console steps above or the Colab notebooks. To run it, install the `google-cloud-agentplatform` package first; it provides `agentplatform`.

The one-click defaults are a baseline; fine-tune with the Colab notebooks (vLLM, TGI, TEI, HF PyTorch inference) or the Python SDK:

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="us-central1")

response = client.model_garden.deploy_publisher_model(
  model="meta/llama3-3@llama-3.3-70b-instruct",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="g4-standard-96",
    accelerator_type="NVIDIA_RTX_PRO_6000",
    accelerator_count=2,
    serving_container_image_uri="us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20251205_0916_RC01",
    endpoint_display_name="llama-3-3-70b-instruct-mg-one-click-deploy",
    model_display_name="llama-3-3-70b-instruct",
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

When done, undeploy the model, then delete the endpoint (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model).

## Options / Props

### Supported Hugging Face tasks

| Task |
|---|
| `text-generation` |
| `text2text-generation` |
| `text-to-image` |
| `feature-extraction` |
| `sentence-similarity` |
| `image-text-to-text` |

### Deployment settings tiers

| Tier | Examples |
|---|---|
| Detailed model card, verified settings | google/gemma-3-27b-it, meta-llama/Llama-4-Scout-17B-16E-Instruct, Qwen/QwQ-32B, BAAI/bge-m3, intfloat/multilingual-e5-large-instruct, black-forest-labs/FLUX.1-dev, HuggingFaceFW/fineweb-edu-classifier |
| Verified settings, no detailed card | NousResearch/Genstruct-7B |
| Settings generated automatically from model metadata | Some latest trending models in text generation, text embeddings, text to image, image text to text |

## Notes

- Choose Agent Platform for end-to-end MLOps, value-added ML features, and a serverless experience (source wording; these steps still deploy the model to an endpoint, and "Self-deployed models aren't serverless" per deploy-model-garden.md); choose GKE if you have Kubernetes investments, in-house MLOps expertise, or need granular control over complex workloads.
- Supported by Agent Platform means the model is tested and deployable, not that it is free of vulnerabilities or malicious code. Google runs the Hugging Face Malware Scanner daily on each repository and removes flagged models from the gallery. "We recommend that you conduct your own security verifications before deploying any model in your production environment."
- A model may be missing because it isn't a top trending model, isn't compatible with a supported serving container (for example the vLLM container for `text-generation` and `image-text-to-text`), or has an unsupported pipeline task. Options: deploy it yourself with the Colab notebooks, submit a feature request through your support engineer, or check back later.
- The source has no code of its own; the Python snippet above is borrowed from the Model Garden deployment page and is not Hugging Face-specific.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden
- Install clause: the `google-cloud-agentplatform` 2.10.0 wheel ships `agentplatform` with this Model Garden client.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-model-garden.md](./deploy-model-garden.md)
- [deploy-custom-vllm.md](./deploy-custom-vllm.md)
- [self-deployed-models.md](./self-deployed-models.md)
