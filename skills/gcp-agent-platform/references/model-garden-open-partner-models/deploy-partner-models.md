---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/deploy-partner-models
---

# Deploy Self-Deployable Partner Models

Model Garden lets you self-deploy select partner models (Preview). Self-deployed models aren't serverless; you must deploy them on Gemini Enterprise Agent Platform before use. They deploy within your Google Cloud project and VPC network. Purchase goes through Google Cloud Marketplace, then one-click deployment to an Agent Platform endpoint from the console or the Agent Platform SDK for Python.

## Signature / Usage

### Purchase

1. Go to Model Garden.
2. In **Model collections**, click **Self-deployable partner models**.
3. Open the partner model's card and click **Contact sales**.
4. Complete and submit the form; a Google Cloud sales representative finalizes the purchase.

### Deploy with the Agent Platform SDK for Python

To run this example, install the `google-cloud-agentplatform` package first; it provides `agentplatform`.

Adapted (not in the official docs): added `dedicated_endpoint_disabled=True`, since these models support only the shared public endpoint (Notes).

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.model_garden.deploy_publisher_model(
  # Replace with the actual partner model ID from Model Garden
  model="PARTNER_MODEL_ID",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="MACHINE_TYPE",  # e.g., "a3-ultragpu-8g"
    accelerator_type="ACCELERATOR_TYPE",  # e.g., "NVIDIA_H200_141GB"
    accelerator_count=ACCELERATOR_COUNT,  # e.g., 8
    endpoint_display_name="ENDPOINT_DISPLAY_NAME",
    model_display_name="MODEL_DISPLAY_NAME",
    dedicated_endpoint_disabled=True,
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

To list the verified machine type and accelerator options, call `client.model_garden.list_publisher_model_deploy_options(model="PARTNER_MODEL_ID")`.

## Options / Props

| Field | Description |
|---|---|
| `model` | Partner model ID from Model Garden. |
| `accept_eula` | Set to `True` to accept the EULA. |
| `machine_type` | Machine type from the model's verified deployment options (example `a3-ultragpu-8g`). |
| `accelerator_type` | Accelerator type (example `NVIDIA_H200_141GB`). |
| `accelerator_count` | Number of accelerators (example `8`). Replace the `ACCELERATOR_COUNT` placeholder with an integer. |
| `endpoint_display_name` | Display name of the endpoint. |
| `model_display_name` | Display name of the model. |

## Notes

- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Use a machine type and accelerator from the model's verified deployment options. Partner models use their publisher's serving container, so you can't override the container image.
- The source also shows the console flow.
- Deploying provisions billable accelerator resources and the model must be purchased first; try it in a disposable project; when done, undeploy the model, then delete the endpoint (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model).
- Adapted from the official docs: the source omits the endpoint type, but partner models support only the shared public endpoint (self-deployed-models.md). In `google-cloud-agentplatform` 2.10.0, `DeployPublisherModelConfig.dedicated_endpoint_disabled` picks it over the dedicated default.
- Install clause: `google-cloud-agentplatform` 2.10.0 ships `agentplatform` with this Model Garden client.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/deploy-partner-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [self-deployed-models.md](./self-deployed-models.md)
- [deploy-model-garden.md](./deploy-model-garden.md)
- [use-partner-models.md](./use-partner-models.md)
