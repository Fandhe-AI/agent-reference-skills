---
source: https://docs.grok.com/developers/community/microsoft-foundry
---

# Microsoft Foundry

Access SpaceXSI’s Grok models through Azure AI Foundry with Microsoft Entra ID authentication, Azure-native monitoring and an OpenAI-compatible API.

## Signature / Usage

```bash
pip install -U openai azure-identity
```

```bash
pip install azure-ai-projects
```

```text
https://{resource-name}.services.ai.azure.com/api/projects/{project-name}/openai/v1
```

```python
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

project_endpoint = "https://YOUR-RESOURCE-NAME.services.ai.azure.com/api/projects/YOUR_PROJECT_NAME"
base_url = project_endpoint.rstrip("/") + "/openai/v1"

credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(
    credential,
    "https://ai.azure.com/.default",
)

client = OpenAI(
    base_url=base_url,
    api_key=token_provider,
)

response = client.responses.create(
    model="grok-4.3",  # your deployment name
    input="Explain the significance of Grok's tool-calling capabilities for building reliable agents. Be concise but insightful.",
    max_output_tokens=800,
)

print(response.output_text)
```

API key alternative:

```python
client = OpenAI(
    base_url=base_url,
    api_key="your-foundry-api-key-here",
)
```

Streaming:

Adapted (not in the official docs): the loop reads `response.output_text.delta` events instead of Chat Completions `choices[0].delta`.

```python
stream = client.responses.create(
    model="grok-4.3",
    input="Write a short, helpful onboarding guide for a new engineer joining SpaceXSI.",
    max_output_tokens=600,
    stream=True,
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## Options / Props

### Feature support and capabilities

| Capability | Notes |
| --- | --- |
| Reasoning | Strong first-principles reasoning. “Think mode” style prompting works well. |
| Tool / function calling | Native support for reliable agentic workflows. |
| Structured outputs / JSON mode | Supported. Ask for `response_format`, or instruct JSON explicitly. |
| Streaming | Supported for low-latency user experiences. |
| Long context | Check the specific model card for current context windows. |
| Code generation | Strong performance for code generation and editing tasks. |

### Troubleshooting

| Issue | What to check |
| --- | --- |
| 401 Unauthorized | Missing or incorrect Entra role; wrong token scope; check the `DefaultAzureCredential` chain. |
| 404 Not Found / model not found | Wrong deployment name; it must match exactly what you created in the portal. |
| Deployment stuck in “Running” | Check region quotas, resource health, portal notifications, or try redeploying. |
| Slow responses or high latency | Consider Provisioned Throughput. Check the network path to the Azure region. |
| Tool calls not executing as expected | Verify the tool schema and whether parallel tool calling is enabled/supported for the deployment. |
| Content filtered / blocked | Review Azure Content Safety configuration and your system prompt. Adjust safety thresholds if needed. |

## Notes

- Usage is billed through the Azure Marketplace / your Azure subscription. Grok models are delivered through the SpaceXSI–Microsoft partnership with Azure-managed endpoints and optional Azure AI Content Safety layers. Review the model card in the Foundry catalog for the latest details on data processing, retention, and terms.
- Grok on Foundry works with the official OpenAI Python/TypeScript SDKs, `azure-ai-projects`, LangChain, Semantic Kernel, LlamaIndex, and most OpenAI-compatible frameworks.
- Prerequisites: an active Azure subscription; access to Azure AI Foundry; permissions to create or manage Foundry resources/projects and deploy models (typically Contributor or custom roles with model deployment rights); optional Azure CLI; Python 3.10+.
- Provisioning: create or select a Foundry resource and project; use Microsoft Entra ID with RBAC and assign the Cognitive Services OpenAI User role, or equivalent, to identities that will call models; optionally configure private networking through Azure Virtual Network.
- Deploy a Grok model: in the Foundry portal go to **Models + endpoints**, click **+ Deploy model** → **Deploy base model**, search for “Grok” (for example `grok-4.3`), review the model card, click **Deploy**. The **Deployment name** cannot be changed after creation and is the value you use in the `model` parameter. Deployment type / SKU: Serverless for pay-as-you-go, or Provisioned Throughput Units (PTU) for predictable high-volume performance.
- The recommended authentication is Microsoft Entra ID (keyless) with `DefaultAzureCredential`. API keys from the portal may also be supported depending on your resource configuration. Prefer Entra ID + RBAC in production; never commit keys to source control, and rotate keys regularly. No `api-version` query parameter is needed; the `/openai/v1` path handles compatibility.
- Correlation IDs: Foundry includes standard Azure request identifiers in response headers, such as `request-id`, `apim-request-id`, and `x-ms-request-id`. Include these with your deployment name and approximate timestamp when contacting support.
- Limitations: feature parity with the direct Grok API at `api.x.ai` may differ slightly, especially for the latest experimental features; validate vision/multimodal support and parameter availability for your model/deployment; rate limits and quotas are managed at the Azure resource level.
- The source also gives a tool-calling example and production best practices (model selection, prompting, cost management with Azure Cost Management + Billing, security with Entra ID + RBAC and private endpoints, observability with Azure Monitor / Application Insights / Log Analytics); see the source page.
- Adapted from the official docs: the source's streaming loop reads `chunk.choices[0].delta.content`, which is the Chat Completions chunk shape; a `client.responses.create(..., stream=True)` stream yields Responses API events, so the loop prints `event.delta` for `response.output_text.delta` events (as in the Streaming page).
- This page covers Grok served through Azure; Azure itself is outside the scope of this skill.
- Source: https://docs.grok.com/developers/community/microsoft-foundry (retrieved 2026-12-07)

## Related

- [Community integrations](./community-integrations.md)
- [Google Cloud Vertex AI](./google-cloud-vertex-ai.md)
