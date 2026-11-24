---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models
---

# Self-Deployed Models

Model Garden lets you self-deploy open, partner, and custom models on Agent Platform. Unlike serverless MaaS offerings, self-deployed models run within your Google Cloud project and VPC network, giving you full control over the deployment environment. Partner-model inference: shared public endpoint only (Notes).

## Signature / Usage

### Request a self-deployed partner model

1. Open the Model Garden console.
2. Find the partner model.
3. Click **Enable** and complete the form to get the necessary commercial use licenses.

The example below is a general SDK deployment with a fixed model (Meta Llama 3.3) and container image, not a partner model: for the partner model you enabled, follow [deploy-partner-models.md](./deploy-partner-models.md).

Deploy example (borrowed snippet; install `google-cloud-agentplatform` for `agentplatform`; it sends `accept_eula=True`: run only if you accept the Llama 3.3 model card license):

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

## Notes

- Self-deployed partner model considerations: you cannot export the weights of self-deployed partner models (unlike with some open models); only the shared public endpoint type is supported for these deployments. You are billed for both the model usage and the underlying Agent Platform infrastructure consumed. Support for model-specific issues is provided directly by the partner (see the "Support" section of the model card).
- Open weight models release pretrained weights (usable for inference and tuning) but not always the original dataset, architecture, or training code. Open source models typically make the entire codebase, including training scripts and data, public. Models are free to use and you may publish their outputs as long as you adhere to their licensing terms. Open models can also run on other infrastructure such as PyTorch or Jax.
- Partner licenses are purchased and managed through Cloud Marketplace; you can deploy on on-demand hardware or use existing Compute Engine reservations and committed use discounts.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden
- Install clause: `google-cloud-agentplatform` 2.10.0 ships `agentplatform` with this Model Garden client.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-model-garden.md](./deploy-model-garden.md)
- [deploy-partner-models.md](./deploy-partner-models.md)
- [use-hugging-face-models.md](./use-hugging-face-models.md)
- [explore-models.md](./explore-models.md)
