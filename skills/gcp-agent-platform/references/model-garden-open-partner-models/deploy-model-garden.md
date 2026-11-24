---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden
---

# Deploy Open Models from Model Garden

Model Garden lets you self-deploy open models. Self-deployed models aren't serverless; you must deploy them on Gemini Enterprise Agent Platform before use. They deploy within your Google Cloud project and VPC network. Use one-click deployment from the console or the Agent Platform SDK for Python.

## Signature / Usage

### List self-deployable open models

In Model Garden, in the **Features** filter, select **Open models** and **One-click deployment**.

### Deploy with the Agent Platform SDK for Python

To run this example, install the `google-cloud-agentplatform` package first; it provides `agentplatform`.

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

The machine type, accelerator, and container image must come from the same verified deployment option. List a model's options with `client.model_garden.list_publisher_model_deploy_options(model="MODEL_ID")`.

The model is served from a dedicated endpoint by default. To serve it from the shared regional DNS instead, set `dedicated_endpoint_disabled=True`.

## Options / Props

| Field | Description |
|---|---|
| `model` | Publisher model, for example `meta/llama3-3@llama-3.3-70b-instruct`. |
| `accept_eula` | Set to `True` to accept the EULA. |
| `machine_type` | Machine type from a verified deployment option. |
| `accelerator_type` / `accelerator_count` | Accelerator from the same verified option. |
| `serving_container_image_uri` | Serving container from the same verified option. |
| `endpoint_display_name` / `model_display_name` | Display names. |
| `dedicated_endpoint_disabled` | `True` serves from the shared regional DNS instead of a dedicated endpoint. |

## Notes

- When both a managed API (MaaS) and a self-deployable offering exist for a model, the managed API's model card has **API Service** in its name; the self-deployable one doesn't.
- Deploy models with custom weights (Preview): subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Supported models can be deployed with custom weights from a Cloud Storage bucket using the console, the Google Cloud CLI, the Agent Platform API, or the Agent Platform SDK for Python.
- The source also shows the console flow and links notebooks.
- Deploying provisions billable GPU resources; try it in a disposable project; when done, undeploy the model, then delete the endpoint (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model).
- Partner models are deployed separately; see deploy-partner-models.md.
- Install clause: the `google-cloud-agentplatform` 2.10.0 wheel ships `agentplatform` with this Model Garden client.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [self-deployed-models.md](./self-deployed-models.md)
- [deploy-partner-models.md](./deploy-partner-models.md)
- [deploy-custom-vllm.md](./deploy-custom-vllm.md)
- [use-hugging-face-models.md](./use-hugging-face-models.md)
